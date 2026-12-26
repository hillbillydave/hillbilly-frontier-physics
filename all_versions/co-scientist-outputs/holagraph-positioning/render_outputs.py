from pathlib import Path
import json
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from matplotlib.patches import Rectangle,Patch
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment
from openpyxl.comments import Comment
D=json.loads(Path('/tmp/holagraph/matrix.json').read_text());R=D['rows'];cols=D['cols'];O=Path('co-scientist-outputs/holagraph-positioning');C=299792458
readme=[
('Scope','22 experimental comparator setups from20 distinct peer-reviewed publications, plus2 unvalidated Holagraph targets. Fairy LightsA/B and Williams2013fiber/CO2 are different physical configurations, not independent studies.'),
('Evidence','Primary full texts, author manuscripts, abstracts and extended captions. Exact coverage in Sources. CiteRight report1887910 seeded5 studies. External search, not the researcher’s curated library. Accessed2026-11-17.'),
('Missing','Blank numeric cells mean not verified in accessed source (NR), never zero. May reflect access limitations rather than unreported information. No imputation.'),
('Feature','feature_mm retains feature_kind. Particle/cavity diameters, sheet separation, pixel pitch and focal width are not interchangeable resolution measurements.'),
('Span','span_mm retains span_kind. Actual draw extent, array gap, mirror diameter, chip aperture and SLM diagonal are not equivalent display sizes. Proposed100mm tile side assumes a square0.01m2 tile.'),
('Power','optical_W is optical power only. electrical_W separate. Source maxima, incident exposures and proposal estimates labelled. No W/cm2 or cross-family efficiency inferred.'),
('Timing','carrier_Hz, repetition_Hz, frame_Hz, update_Hz and voxel_rate_s stay separate. update_kind specifies whether update_Hz means phase commands, pattern rates or vibration bandwidth; not directly rankable.'),
('Capabilities','0=not established/not applicable in accessed setup;1=demonstrated;2=unvalidated proposal claim. These are analyst-coded capabilities, not statistical scores.'),
('Programmable','Includes programmable wavefront or trap control, not necessarily phase-only SLM. Static Sun4096-emitter row is not coded as fully dynamic; separate64-emitter demo noted.'),
('No diffuser','No material diffuser at the viewed image location; does not mean absence of particles/plasma or source optics. S22 observer visibility not established by accessed abstract.'),
('Tactile','Noncontact human tactile output excludes physical FlexiVol strip contact. Plasma feedback not photon pressure; SystemA tests not transferred toB.'),
('Photon force','Direct optical momentum metrology/trapping excludes photophoresis and acoustic forces. >=1N static noncontact optical load not demonstrated by comparators.'),
('Forces','Only extracted force_N values are Hoshi16mN focal output and OptiTrap42uN vertical particle force inferred from speed tests. They do not measure the same target coupling.'),
('Formulas','Matrix length/power/pulse-average columns link to editable Raw values using formulas. CSV is a fixed snapshot. Other extraction annotations remain manual.'),
('Audit','c=299792458m/s exact. Normal ideal single reflection:F=2P/c;p=2I/c. No resonant multipass enhancement assumed.1N is an analyst reference, not a paper-specified hand load.'),
('Limits','Representative mechanism-based sample, not systematic review or exhaustive priority search. Empty cells cannot establish superiority or global first claims.'),
('Safety','No exposure or build recommendation. High-power reinforced target not suitable for a human validation test. Plasma touching does not establish eye safety.')]
wb=Workbook();ws=wb.active;ws.title='Matrix';raw=wb.create_sheet('Raw');rawcols=['id','feature_value','feature_unit','span_value','span_unit','optical_value','optical_unit','pulse_uJ','repetition_Hz'];raw.append(rawcols)
for d in R:raw.append([d[k] for k in rawcols])
ws.append(cols)
for i,d in enumerate(R,2):
 vals=[]
 for k in cols:
  v=d[k]
  if k=='feature_mm':v=f'=IF(Raw!B{i}="","",Raw!B{i}*IF(Raw!C{i}="nm",0.000001,IF(Raw!C{i}="um",0.001,IF(Raw!C{i}="inch",25.4,1))))'
  elif k=='span_mm':v=f'=IF(Raw!D{i}="","",Raw!D{i}*IF(Raw!E{i}="nm",0.000001,IF(Raw!E{i}="um",0.001,IF(Raw!E{i}="inch",25.4,1))))'
  elif k=='optical_W':v=f'=IF(Raw!F{i}="","",Raw!F{i}*IF(Raw!G{i}="mW",0.001,IF(Raw!G{i}="kW",1000,1)))'
  elif k=='pulse_spec_average_W':v=f'=IF(OR(Raw!H{i}="",Raw!I{i}=""),"",Raw!H{i}*0.000001*Raw!I{i})'
  vals.append(v)
 ws.append(vals)
 for j,k in enumerate(cols,1):
  if d[k] is not None:ws.cell(i,j).comment=Comment(f"Source: {d['source_locator']}\n{d['url']}\n{d['source_access']}; accessed2026-11-17",'Source')
src=wb.create_sheet('Sources');sc=['id','title','authors','year','doi','source_locator','source_access','url'];src.append(sc)
for d in R:src.append([d[k] for k in sc])
rme=wb.create_sheet('Read me');rme.append(['Topic','Interpretation'])
for r in readme:rme.append(r)
au=wb.create_sheet('Force audit');au.append(['Parameter','Value','Units / assumption'])
for r in [['Speed of light',C,'m/s exact'],['Tile area',.01,'m2;paper nominal tile'],['Media optical power',10,'W;paper§4'],['Reinforced optical power',20000,'W;paper§5'],['Reference force',1,'N;analyst reference'],['Media ideal force','=2*B4/B2','N;ideal normal reflection'],['Reinforced ideal force','=2*B5/B2','N;ideal normal reflection'],['Reinforced ideal pressure','=B8/B3','Pa;uniform tile assumption'],['Power for1N','=B6*B2/2','W;single ideal reflection'],['Multiplier over20kW','=B10/B5','ratio'],['Hoshi focal force',.016,'N;acoustic comparison'],['Photon power equivalent','=B12*B2/2','W;NOT Hoshi input power']]:au.append(r)
for s in wb:
 s.freeze_panes='C2' if s.title=='Matrix' else 'A2';s.auto_filter.ref=s.dimensions;s.row_dimensions[1].height=38
 for c in s[1]:c.font=Font(name='Arial',bold=True,color='FFFFFF',size=10);c.fill=PatternFill('solid',fgColor='17354D');c.alignment=Alignment(wrap_text=True)
 for rr in s.iter_rows(min_row=2):
  for c in rr:
   c.font=Font(name='Arial',size=10);c.alignment=Alignment(vertical='top',wrap_text=True)
   if c.row%2==0:c.fill=PatternFill('solid',fgColor='F1F5F7')
   if isinstance(c.value,(int,float)):c.number_format='0.#########' if abs(c.value)>=.0001 else '0.000E+00'
  s.row_dimensions[rr[0].row].height=66 if s.title in ['Matrix','Sources'] else 48
 for cl in s.columns:
  k=str(cl[0].value);w=17
  if k in ['setup','feature_kind','span_kind','power_basis','force_basis','family','update_kind']:w=33
  if k in ['title','original_parameters','notes','gap_or_limit','source_locator','Interpretation']:w=65
  if k in ['url','source_access']:w=45
  s.column_dimensions[cl[0].column_letter].width=w
 if s.title=='Read me':s.column_dimensions['B'].width=110
 if s.title=='Matrix':
  for row in s.iter_rows(min_row=24,max_row=25):
   for c in row:c.fill=PatternFill('solid',fgColor='FFF0D9')
wb.save(O/'comparison_matrix.xlsx')
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'svg.fonttype':'none'})
fig=plt.figure(figsize=(16,12),facecolor='white');gs=fig.add_gridspec(1,2,width_ratios=[1.4,1],left=.235,right=.97,top=.84,bottom=.255,wspace=.32)
ax=fig.add_subplot(gs[0,0]);data=np.array([d['caps'] for d in R]);ax.imshow(data,cmap=ListedColormap(['#edf1f4','#227c91','#efa841']),vmin=0,vmax=2,aspect='auto');ax.set_yticks(range(len(R)),[d['id']+'  '+d['setup'] for d in R],fontsize=8.5)
ax.set_xticks(range(6),['Programmable\nfield / traps','3D visual\ncontent','No diffuser at\nimage location','Noncontact\nhuman tactile','Direct photon\nforce demo','Static optical\nload >=1 N'],rotation=38,ha='right',fontsize=8.4);ax.xaxis.tick_bottom();ax.tick_params(length=0)
for i,d in enumerate(R):
 for j,v in enumerate(d['caps']):
  if v:ax.text(j,i,'?' if v==2 else '•',ha='center',va='center',color='#49360e' if v==2 else 'white',fontsize=12)
ax.set_xticks(np.arange(-.5,6,1),minor=True);ax.set_yticks(np.arange(-.5,len(R),1),minor=True);ax.grid(which='minor',color='white',lw=1.5);ax.tick_params(which='minor',length=0);ax.add_patch(Rectangle((-.5,21.5),6,2,fill=False,ec='#bf7917',lw=2));ax.set_title('A  Capability evidence map',loc='left',fontsize=12,fontweight='bold',pad=14)
bx=fig.add_subplot(gs[0,1]);p=np.logspace(-1,9,400);bx.loglog(p,2*p/C,color='#227c91',lw=2,label='Ideal reflection: F = 2P/c');bx.loglog(p,2*p/C/np.sqrt(2),color='#778894',ls=':',label='Perfect mirror at 45° incidence')
for pw,label,off in [(10,'Media target\n10 W → 67 nN',(10,15)),(20000,'Reinforced target\n20 kW → 0.133 mN',(-142,-37)),(C/2,'1 N reference\nrequires 150 MW',(-125,-34))]:
 bx.scatter([pw],[2*pw/C],s=65,marker='D',facecolor='#efa841',edgecolor='#855b18',zorder=4);bx.annotate(label,(pw,2*pw/C),xytext=off,textcoords='offset points',fontsize=9,arrowprops=dict(arrowstyle='-',color='#a16f26'))
bx.axhline(.016,color='#a44869',ls='--',lw=1.3);bx.text(.17,.023,'S11: 16 mN acoustic focal output\nReference only; NOT optical input power',color='#903b58',fontsize=8.6);bx.axhline(1,color='#555',ls='--',lw=1);bx.set(xlabel='Incident optical power (W)',ylabel='Single-pass force on reflecting target (N)',xlim=(.1,1e9),ylim=(3e-10,20));bx.grid(True,which='major',color='#e4e9ec');bx.legend(loc='lower right',fontsize=8,frameon=False);bx.set_title('B  Photon momentum budget',loc='left',fontweight='bold',fontsize=12,pad=14)
fig.suptitle('Holagraph Slabs | positioning against 22 published setups',x=.05,ha='left',y=.97,fontsize=21,fontweight='bold',color='#17354D');fig.text(.05,.925,'Geometry has precedents; useful visibility and human-scale optical force need separate evidence.',fontsize=12,color='#475c6b');fig.legend(handles=[Patch(fc='#227c91',label='Demonstrated in accessed source'),Patch(fc='#edf1f4',label='Not established / not applicable in this setup'),Patch(fc='#efa841',label='? Proposed only; not measured')],loc='lower left',bbox_to_anchor=(.05,.065),ncol=2,frameon=False,fontsize=9);fig.text(.05,.045,'No-diffuser ≠ matter-free: particle, plasma and holographic systems have different viewing mechanisms.\nPanel B is calculated, not measured Holagraph performance. Normal single reflection is an optimistic benchmark; no multipass cavity assumed.',fontsize=9,color='#52636e');fig.savefig(O/'positioning_figure.png',dpi=210);fig.savefig(O/'positioning_figure.svg');plt.close(fig)
# Compact, source-linked companion tables for the report.
t='| ID | Setup | Selected normalized parameters (meaning retained) |\n|---|---|---|\n'
for d in R[:-2]:
 b=[]
 if d['feature_mm'] is not None:b.append(f"{d['feature_mm']:g} mm {d['feature_kind'].lower()}")
 if d['span_mm'] is not None:b.append(f"{d['span_mm']:g} mm {d['span_kind'].lower()}")
 if d['optical_W'] is not None:b.append(f"{d['optical_W']:g} W optical ({d['power_basis'].lower()})")
 if d['frame_Hz'] is not None:b.append(f"{d['frame_Hz']:g} Hz frame value; see qualifier in workbook")
 if d['force_N'] is not None:b.append(f"{d['force_N']:g} N ({d['force_basis'].lower()})")
 if d['carrier_Hz'] is not None:b.append(f"{d['carrier_Hz']:g} Hz acoustic carrier")
 t+=f"| {d['id']} | {d['setup']} ({d['year']}) | {'; '.join(b)} |\n"
refs='';seen=set()
for d in R:
 if d['doi'] in seen:continue
 seen.add(d['doi']);ids=', '.join(x['id'] for x in R if x['doi']==d['doi'])
 refs+=f"\n- **{ids} — {d['authors']} ({d['year']}).** {d['title']}. [{d['doi']}]({d['url']}). *External source: {d['source_access']}.* Checked: {d['source_locator']}.\n"
Path('/tmp/holagraph/report_tables.md').write_text(t+'\n## Source register\n'+refs)
print('Created workbook and PNG/SVG figure')
