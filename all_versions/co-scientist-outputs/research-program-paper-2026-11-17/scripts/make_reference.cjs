const fs = require('fs');
const {Document,Packer,Paragraph,TextRun,Header,Footer,PageNumber,AlignmentType}=require('docx');
const doc = new Document({
 creator:'David E. Blackwell; draft prepared with Academia Co-scientist',
 title:'Observer-Dependent Information Geometry: Mathematical Repairs, Reproducible Computation, and Preparation for Predictive Testing',
 description:'Working manuscript; no confirmatory predictive or physical validation claim.',
 styles:{
  default:{document:{run:{font:'Arial',size:22,color:'111111'},paragraph:{spacing:{after:110,line:276}}}},
  paragraphStyles:[
   {id:'Normal',name:'Normal',run:{font:'Arial',size:22},paragraph:{spacing:{after:110,line:276},widowControl:true}},
   {id:'BodyText',name:'Body Text',basedOn:'Normal',run:{font:'Arial',size:22},paragraph:{spacing:{after:110,line:276},widowControl:true}},
   {id:'Title',name:'Title',basedOn:'Normal',run:{font:'Arial',size:34,bold:true,color:'000000'},paragraph:{spacing:{before:120,after:200},keepNext:true}},
   {id:'Author',name:'Author',basedOn:'Normal',run:{font:'Arial',size:24,bold:true},paragraph:{spacing:{after:100},keepNext:true}},
   {id:'Heading1',name:'Heading 1',basedOn:'Normal',next:'BodyText',quickFormat:true,run:{font:'Arial',size:28,bold:true,color:'000000'},paragraph:{outlineLevel:0,spacing:{before:260,after:140},keepNext:true}},
   {id:'Heading2',name:'Heading 2',basedOn:'Normal',next:'BodyText',quickFormat:true,run:{font:'Arial',size:24,bold:true,color:'000000'},paragraph:{outlineLevel:1,spacing:{before:180,after:100},keepNext:true}},
   {id:'Heading3',name:'Heading 3',basedOn:'Normal',next:'BodyText',quickFormat:true,run:{font:'Arial',size:22,bold:true,color:'000000'},paragraph:{outlineLevel:2,spacing:{before:140,after:80},keepNext:true}},
   {id:'VerbatimChar',name:'Verbatim Char',type:'character',run:{font:'Consolas',size:18}},
   {id:'SourceCode',name:'Source Code',basedOn:'Normal',run:{font:'Consolas',size:17},paragraph:{spacing:{after:80,line:220}}}
  ]
 },
 sections:[{properties:{page:{size:{width:12240,height:15840},margin:{top:1152,bottom:1152,left:1296,right:1296}}},
  headers:{default:new Header({children:[new Paragraph({children:[new TextRun({text:'OBSERVER-DEPENDENT INFORMATION GEOMETRY | WORKING DRAFT',size:16,color:'555555'})]})]})},
  footers:{default:new Footer({children:[new Paragraph({alignment:AlignmentType.RIGHT,children:[new TextRun({text:'17 November 2026 | ',size:17}),new TextRun({children:[PageNumber.CURRENT],size:17})]})]})},
  children:[new Paragraph('Reference style document for the research-program manuscript.')]
 }]
});
Packer.toBuffer(doc).then(b=>fs.writeFileSync(process.argv[2] || '/tmp/research_program_reference.docx',b));
