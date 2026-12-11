const { chromium } = require('playwright');
(async()=>{
 const fmt=process.argv[2]||'vertical'; const ts=process.argv.slice(3).map(Number);
 const V=fmt!=='landscape'; const b=await chromium.launch();
 const p=await b.newPage({viewport:{width:V?1080:1920,height:V?1920:1080}});
 p.on('pageerror',e=>console.log('ERR',e.message));
 await p.goto(`http://localhost:8833/index.html?fmt=${fmt}`); await p.evaluate(()=>window.READY);
 for(const t of ts){ await p.evaluate(t=>renderAt(t),t); await p.screenshot({path:`/tmp/st_${fmt}_${t}.png`}); }
 await b.close();
})();
