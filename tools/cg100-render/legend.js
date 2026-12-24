// node legend.js outdir: saves the printed labels as faces.png (on the keys) and labels.png (on the case)
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:417,height:920},deviceScaleFactor:6});
await p.goto('file://'+require('path').resolve(__dirname,'../../cg100-new/index.html')+'#plain');await p.addStyleTag({content:`html,body{background:none!important}body{overflow:visible!important}#case,#bezel,#glass,#keys button{background:none!important;box-shadow:none!important}#bezel::after,#bezel{background:none!important}#glass,.cross,#practice{visibility:hidden!important}#keys button svg path[stroke="#cbcbca"]{stroke:#d6d6d4}
#fit{position:absolute!important;left:0;top:0;width:417px!important;height:888px!important}#case{transform:none!important}body{display:block!important}.lab.off{color:#16352f}`});
await p.waitForTimeout(400);const shot=(n)=>p.screenshot({path:process.argv[2]+'/'+n,omitBackground:true,clip:{x:0,y:0,width:417,height:888}});
const only=async(css,n)=>{const h=await p.addStyleTag({content:css});await shot(n);await h.evaluate((e)=>e.remove())};
await only('.lab,#brand,#model,#wiz{visibility:hidden}','faces.png');await only('#keys button{visibility:hidden}','labels.png');await b.close()})()
