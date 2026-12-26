// Convert TeX to self-contained SVG; dependency recorded in apps/manuscript-export-support.
const fs=require('fs');const path=require('path');const {createRequire}=require('module');
const local=createRequire(path.resolve('apps/manuscript-export-support/package.json'));
const load=(name)=>{try{return require(name);}catch(error){return local(name);}};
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
