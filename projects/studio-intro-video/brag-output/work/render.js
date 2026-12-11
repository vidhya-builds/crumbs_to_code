const { chromium } = require('playwright');
const fs=require('fs');
(async()=>{
 const fmt=process.argv[2]; const dir=process.argv[3]; const from=+(process.argv[4]||0), to=+(process.argv[5]||660);
 const V=fmt!=='landscape'; fs.mkdirSync(dir,{recursive:true});
 const b=await chromium.launch();
 const p=await b.newPage({viewport:{width:V?1080:1920,height:V?1920:1080}});
 p.on('pageerror',e=>console.log('ERR',e.message));
 await p.goto(`http://localhost:8833/index.html?fmt=${fmt}`); await p.evaluate(()=>window.READY);
 for(let f=from;f<to;f++){ await p.evaluate(t=>renderAt(t),f/30); await p.screenshot({path:`${dir}/f${String(f).padStart(4,'0')}.jpg`,type:'jpeg',quality:93}); }
 await b.close();
})();
