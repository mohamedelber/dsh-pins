const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();
const html='<html><body style="font-family:sans-serif;padding:8px">'+require('fs').readFileSync('tool.html','utf8')+'</body></html>';
const combos=[[0,'Space','Corners',5,'Mia','check0'],[1,'Dinosaurs','Ribbon',7,'Leo',''],[2,'Rainbow','Double',2,'Ava',''],[3,'Plain','Simple',3,'Noah',''],[4,'Ocean','Dots',6,'The Smiths',''],[0,'Flowers','Ribbon',4,'Emma','heart']];
for(let i=0;i<combos.length;i++){const [d,th,fr,col,name,mk]=combos[i];const p=await b.newPage({viewport:{width:1000,height:900}});await p.setContent(html);
await p.locator('#dsh-cc-d button').nth(d).click();await p.locator('#dsh-cc .tb',{hasText:th}).first().click();await p.locator('#dsh-cc .tb',{hasText:fr}).first().click();await p.locator('#dsh-cc .sw').nth(col).click();
if(mk=='heart')await p.locator('#dsh-cc .tb',{hasText:'♥'}).first().click();
await p.fill('#dsh-cc-n',name);
const n=await p.locator('#dsh-cc .bx').count();for(const k of [0,1,2,7,8,14,15,21]){if(k<n)await p.locator('#dsh-cc .bx').nth(k).click();}
if(d==4){const ce=p.locator('#dsh-cc .ce');const ch=['Empty the dishwasher','Feed the dog','Vacuum the living room','Take out the trash','Water the plants','Fold laundry'];for(let j=0;j<ch.length;j++){await ce.nth(j).click();await p.keyboard.type(ch[j]);}
 const w=p.locator('#dsh-cc td.who input');const ws=['Mom','Leo','Dad','Ava','Leo','Mom'];for(let j=0;j<ws.length;j++)await w.nth(j).fill(ws[j]);}
await p.click('#dsh-cc-print');await p.waitForTimeout(600);const fr2=p.frames().find(f=>f!==p.mainFrame());const h=await fr2.content();
const pg=await b.newPage();await pg.setContent(h);await pg.emulateMedia({media:'print'});await pg.pdf({path:'pin'+i+'.pdf',format:'Letter',preferCSSPageSize:true});}
await b.close()})();
