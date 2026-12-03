const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1340,height:720}});
await p.goto('file:///tmp/claude-0/-home-user/13c048d6-2000-51f7-bb69-43ef4ff22dfc/scratchpad/brand/brand3.html');await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:'brand3.png',fullPage:true});await b.close()})();
