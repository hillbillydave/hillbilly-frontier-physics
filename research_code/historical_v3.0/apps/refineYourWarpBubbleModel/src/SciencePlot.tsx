import React, {useRef,useState,useEffect,useMemo} from 'react';
import Plot from 'react-plotly.js';
import {THEME} from '@reusable';
export default React.memo(function SciencePlot({data,kind='line',xTitle='',yTitle='',log=false}:{data:any[];kind?:string;xTitle?:string;yTitle?:string;log?:boolean}){
 const ref=useRef<HTMLDivElement>(null);const [revision,setRevision]=useState(0);
 useEffect(()=>{if(!ref.current)return;const ro=new ResizeObserver(()=>setRevision(v=>v+1));ro.observe(ref.current);return()=>ro.disconnect()},[]);
 const traces=useMemo(()=>data,[data]);
 const layout=useMemo(()=>({autosize:true,margin:{l:62,r:kind==='field'?64:22,t:20,b:76},paper_bgcolor:'transparent',plot_bgcolor:THEME.bg,font:{family:'system-ui, sans-serif',color:THEME.text,size:11},xaxis:{title:{text:xTitle},type:log?'log':'linear',automargin:true,gridcolor:THEME.border,zeroline:false},yaxis:{title:{text:yTitle},type:log?'log':'linear',automargin:true,gridcolor:THEME.border,zeroline:false, ...(kind==='field'?{scaleanchor:'x',scaleratio:1}:{})},legend:{orientation:'h',y:-.23,x:0,font:{size:10}},hovermode:kind==='field'?'closest':'x unified'}),[revision,kind,xTitle,yTitle,log]);
 const config=useMemo(()=>({displayModeBar:false,displaylogo:false,responsive:true}),[]);
 return <div ref={ref} style={{width:'100%',height:385,minWidth:0}}><Plot data={traces} layout={layout as any} config={config} style={{width:'100%',height:'100%'}} useResizeHandler /></div>
});
