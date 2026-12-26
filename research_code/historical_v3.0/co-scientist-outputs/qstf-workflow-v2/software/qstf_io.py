"""Strict supported-format readers. No timing-model evaluation or import I/O.

Narrowband .res: four exact NG15yr README schemas, units us/MHz/MJD.
.tim: FORMAT 1 metadata only. Unsupported directives FAIL; never execute INCLUDE.
.par: selected metadata only, not a timing-engine model parser.
"""
from pathlib import Path
from decimal import Decimal,InvalidOperation
from dataclasses import dataclass
import hashlib,re,math
import numpy as np

SCHEMAS={
 ('avg',False):'avg_MJD avg_frequency(MHz) avg_residual(us) avg_uncertainty(us)',
 ('avg',True):'avg_MJD avg_frequency(MHz) avg_residual(us) avg_white_residual(us) avg_uncertainty(us)',
 ('full',False):'MJD frequency(MHz) residual(us) uncertainty(us) chi2 flag',
 ('full',True):'MJD frequency(MHz) residual(us) white_residual(us) uncertainty(us) chi2 flag'}
class ParseError(ValueError):pass

def fail(path,line,message):raise ParseError(f'{path}:{line}: {message}')
def load(path):
    p=Path(path);raw=p.read_bytes()
    try:text=raw.decode('utf-8')
    except UnicodeDecodeError:fail(p,1,'UTF-8 text required')
    return p,text,hashlib.sha256(raw).hexdigest()

def number(token,path,line,name,positive=False):
    try:v=float(token)
    except (ValueError,OverflowError):fail(path,line,'invalid '+name)
    if not math.isfinite(v) or (positive and v<=0):fail(path,line,'nonfinite or out-of-range '+name)
    return v

@dataclass
class Residuals:
    path:Path
    pulsar:str
    product:str
    white:bool
    values:np.ndarray
    flags:list
    source_lines:list
    sha256:str

def read_residuals(path):
    p,text,sha=load(path)
    m=re.fullmatch(r'(.+)_NG15yr_nb\.(avg|full)\.res',p.name)
    if not m:fail(p,1,'expected <source>_NG15yr_nb.(avg|full).res')
    pulsar,product=m.groups();schema=None;rows=[];flags=[];lines=[]
    for n,line in enumerate(text.splitlines(),1):
        line=line.strip()
        if not line:continue
        if line.startswith('#'):
            header=' '.join(line[1:].strip().split())
            match=[key for key,value in SCHEMAS.items() if value==header]
            if match:
                if schema is not None:fail(p,n,'duplicate schema header')
                schema=match[0]
                if schema[0]!=product:fail(p,n,'header/product mismatch')
            continue
        if schema is None:fail(p,n,'recognized column/unit header required before data')
        white=schema[1];tokens=line.split();expected=(5 if white else 4)+(2 if product=='full' else 0)
        if len(tokens)!=expected:fail(p,n,'wrong number of columns')
        numeric=tokens if product=='avg' else tokens[:-1]
        vals=[number(tok,p,n,'numeric column') for tok in numeric]
        if vals[1]<=0:fail(p,n,'frequency must be positive')
        erridx=4 if white else 3
        if vals[erridx]<=0:fail(p,n,'uncertainty must be positive')
        if product=='full' and vals[-1]<0:fail(p,n,'chi2 must be nonnegative')
        rows.append(vals);flags.append(tokens[-1] if product=='full' else '');lines.append(n)
    if not rows:fail(p,1,'no residual rows')
    return Residuals(p,pulsar,product,schema[1],np.asarray(rows),flags,lines,sha)

FLAG=re.compile(r'^-[A-Za-z]')

def read_tim(path):
    p,text,sha=load(path);formatted=False;rows=[];comment_count=0
    for n,line in enumerate(text.splitlines(),1):
        tok=line.strip().split()
        if not tok or tok[0].startswith('#'):continue
        commented=tok[0]=='C'
        if commented:
            tok=tok[1:];comment_count+=1
            if len(tok)<5:continue
            try:float(tok[1])
            except ValueError:continue
        else:
            if tok[0]=='FORMAT':
                if formatted or rows or tok!=['FORMAT','1']:fail(p,n,'only one leading FORMAT 1 supported')
                formatted=True;continue
            if tok[0].upper() in {'INCLUDE','SKIP','NOSKIP','TIME','JUMP','EFAC','EQUAD','END','MODE','INFO'}:
                fail(p,n,'unsupported timing directive: '+tok[0])
        if not formatted:fail(p,n,'FORMAT 1 required before TOAs')
        if len(tok)<5:fail(p,n,'malformed active TOA or unsupported directive')
        freq=number(tok[1],p,n,'frequency',True)
        try:mjd=Decimal(tok[2])
        except InvalidOperation:fail(p,n,'invalid MJD')
        if not mjd.is_finite():fail(p,n,'nonfinite MJD')
        err=number(tok[3],p,n,'TOA uncertainty',True)
        if len(tok[5:])%2:fail(p,n,'flags require key/value pairs')
        flags={}
        for key,value in zip(tok[5::2],tok[6::2]):
            if not FLAG.match(key) or FLAG.match(value):fail(p,n,'missing flag value or invalid flag key')
            if key in flags:fail(p,n,'duplicate flag '+key)
            flags[key]=value
        for key in ('-pp_dm','-pp_dme','-to'):
            if key in flags:number(flags[key],p,n,key,key=='-pp_dme')
        if ('-pp_dm' in flags)!=('-pp_dme' in flags):fail(p,n,'DM and DM-error flags must be paired')
        rows.append({'source_line':n,'status':'commented' if commented else 'active','identifier':tok[0],
          'mjd':str(mjd),'frequency_mhz':freq,'toa_uncertainty_us':err,'observatory':tok[4],
          'backend':flags.get('-be',''),'receiver':flags.get('-fe',''),'backend_receiver':flags.get('-f',''),
          'pp_dm':flags.get('-pp_dm',''),'pp_dme':flags.get('-pp_dme',''),'cut_reason':flags.get('-cut',''),
          'flags_json':__import__('json').dumps(flags,sort_keys=True)})
    if not formatted:fail(p,1,'missing FORMAT 1')
    if not any(r['status']=='active' for r in rows):fail(p,1,'no active TOAs')
    return {'path':p,'sha256':sha,'rows':rows,'comment_lines':comment_count}

def read_par_metadata(path):
    p,text,sha=load(path);out={}
    for n,line in enumerate(text.splitlines(),1):
        tok=line.strip().split()
        if not tok or tok[0].startswith('#') or tok[0]=='C':continue
        key=tok[0]
        if key not in {'PSR','PSRJ','PSRB','NTOA','EPHEM','CLOCK','UNITS'}:continue
        if len(tok)<2 or key in out:fail(p,n,'missing or duplicate model metadata '+key)
        value=tok[1]
        if key=='NTOA':
            try:value=int(value)
            except ValueError:fail(p,n,'NTOA must be an integer')
            if value<1:fail(p,n,'NTOA must be positive')
        out[key]=value
    if not any(k in out for k in ('PSR','PSRJ','PSRB')):fail(p,1,'missing source identifier')
    return {'path':p,'sha256':sha,'metadata':out}
