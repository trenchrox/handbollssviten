const {chromium}=require('playwright');
const D='/tmp/claude-0/-home-user/13c048d6-2000-51f7-bb69-43ef4ff22dfc/scratchpad/mock/';
(async()=>{const b=await chromium.launch();
for(const k of ['D']){
 let p=await b.newPage({viewport:{width:900,height:1150}});
 await p.goto('file://'+D+`hub_${k}.html`);await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:D+`hub_${k}.png`,fullPage:true});
 for(const s of ['pp','trk']){
  p=await b.newPage({viewport:{width:1180,height:760}});
  await p.goto('file://'+D+`${s}_${k}.html`);await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:D+`${s}_${k}.png`});
 }}
await b.close()})();
