const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const errs=[];
const html='<html><head><meta name=viewport content="width=device-width,initial-scale=1"></head><body style="font-family:sans-serif;padding:8px">'+require('fs').readFileSync('tool.html','utf8')+'</body></html>';
async function run(design,theme,frame,out){const p=await b.newPage({viewport:{width:1000,height:900}});p.on('pageerror',e=>errs.push(e.message));await p.setContent(html);
await p.locator('#dsh-cc-d button').nth(design).click();
await p.locator('#dsh-cc .tb',{hasText:theme}).first().click();await p.locator('#dsh-cc .tb',{hasText:frame}).first().click();
await p.fill('#dsh-cc-n','Sara');await p.locator('#dsh-cc .sheet').screenshot({path:out+'-screen.png'});
await p.click('#dsh-cc-print');await p.waitForTimeout(700);const fr=p.frames().find(f=>f!==p.mainFrame());const h=await fr.content();
const pg=await b.newPage();await pg.setContent(h);await pg.emulateMedia({media:'print'});await pg.pdf({path:out+'.pdf',format:'Letter',preferCSSPageSize:true});}
await run(0,'Space','Corners','f1');await run(3,'Flowers','Ribbon','f2');await run(1,'Plain','Double','f3');await run(4,'Ocean','Dots','f4');
const m=await b.newPage({viewport:{width:390,height:900},deviceScaleFactor:2});await m.setContent(html);await m.locator('#dsh-cc .tb',{hasText:'Corners'}).first().click();await m.screenshot({path:'f-mobile.png',fullPage:true});
console.log(errs);await b.close()})();
