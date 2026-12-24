// Cuts the logo into its parts at high resolution: node logo.js <logo.svg> <out folder>
const {chromium}=require('playwright'),fs=require('fs');(async()=>{const [,,src,out]=process.argv;const svg=fs.readFileSync(src,'utf8');const br=await chromium.launch();const pg=await br.newPage({viewport:{width:2850,height:945}});
const show={red:'g>g:nth-child(1)',navy:'g>g:nth-child(2)',word:'.lb,.lr,.lk'};
for(const k of Object.keys(show)){await pg.setContent(`<style>html,body{margin:0;background:transparent}svg{display:block;width:2850px;height:945px}svg path,svg circle{visibility:hidden}${show[k].split(',').map(s=>k=='word'?`svg ${s}`:`svg>${s} *`).join(',')}{visibility:visible}</style>${svg}`);await pg.screenshot({path:`${out}/logo_${k}.png`,omitBackground:true});}
await br.close()})()
