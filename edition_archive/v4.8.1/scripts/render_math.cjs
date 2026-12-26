// Convert TeX to self-contained SVG; dependency recorded in apps/manuscript-export-support.
const fs=require('fs');const path=require('path');const {createRequire}=require('module');
// Prefer ordinary local dependencies in a portable build kit. The workspace
// fallback supports the already-installed sandbox dependency, not a sibling manuscript.
const local=createRequire(path.resolve(process.env.COS_MATHJAX_PACKAGE || 'apps/manuscript-export-support/package.json'));
const load=(name)=>{try{return require(name);}catch(error){try{return local(name);}catch(fallback){throw new Error('Missing Node dependency '+name+'. Provide the declared package or COS_MATHJAX_PACKAGE.');}}};
const {mathjax}=load('mathjax-full/js/mathjax.js');
const {TeX}=load('mathjax-full/js/input/tex.js');
const {SVG}=load('mathjax-full/js/output/svg.js');
const {liteAdaptor}=load('mathjax-full/js/adaptors/liteAdaptor.js');
const {RegisterHTMLHandler}=load('mathjax-full/js/handlers/html.js');
const {AllPackages}=load('mathjax-full/js/input/tex/AllPackages.js');
const adaptor=liteAdaptor();RegisterHTMLHandler(adaptor);
const doc=mathjax.document('',{InputJax:new TeX({packages:AllPackages}),OutputJax:new SVG({fontCache:'none'})});
const items=JSON.parse(fs.readFileSync(0,'utf8'));
const result=items.map((item,i)=>{const node=doc.convert(item.tex,{display:item.display,em:16,ex:8,containerWidth:680});const svg=adaptor.outerHTML(adaptor.firstChild(node));if(svg.includes('data-mml-node="merror"'))throw new Error('Math rendering failed at '+i+': '+item.tex);return svg;});
process.stdout.write(JSON.stringify(result));
