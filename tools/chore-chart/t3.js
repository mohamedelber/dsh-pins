const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const html='<html><head><meta name=viewport content="width=device-width,initial-scale=1"></head><body style="margin:0;padding:8px;font-family:sans-serif">'+require('fs').readFileSync('tool.html','utf8')+'</body></html>';
const errs=[];
const p=await b.newPage({viewport:{width:1000,height:900}});p.on('pageerror',e=>errs.push(e.message));await p.setContent(html);
const themes=['space','dino','flowers','ocean','rainbow'];
for(let i=0;i<themes.length;i++){await p.locator('#dsh-cc .tb').nth(i+1).click();await p.locator('#dsh-cc .sw').nth(i+3).click();await p.locator('#dsh-cc .sheet').screenshot({path:'th-'+themes[i]+'.png'});}
await p.locator('#dsh-cc .tb').nth(8).click();await p.locator('#dsh-cc .bx').nth(0).click();await p.locator('#dsh-cc .bx').nth(2).click();
await p.locator('#dsh-cc .sheet').screenshot({path:'th-heart.png'});
const m=await b.newPage({viewport:{width:390,height:900},deviceScaleFactor:2});m.on('pageerror',e=>errs.push(e.message));await m.setContent(html);await m.locator('#dsh-cc .tb').nth(2).click();await m.screenshot({path:'th-mobile.png',fullPage:true});
await p.emulateMedia({media:'print'});await p.pdf({path:'print2.pdf',landscape:true,format:'Letter'});
console.log(errs);await b.close()})();
