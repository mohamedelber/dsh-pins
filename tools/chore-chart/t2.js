const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:390,height:800}});const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.setContent('<html><body>'+require('fs').readFileSync('content.html','utf8')+'</body></html>');
await p.click('a[data-cc="teens"] >> nth=0');await p.waitForTimeout(600);
console.log(await p.$eval('#dsh-cc-t',e=>e.textContent), await p.evaluate(()=>Math.round(document.getElementById('dsh-cc').getBoundingClientRect().top)));
await p.click('a[data-cc="ages-9-12"] >> nth=1');await p.waitForTimeout(600);console.log(await p.$eval('#dsh-cc-t',e=>e.textContent));
await p.screenshot({path:'g.png'});console.log(errs);await b.close()})();
