const {spawn}=require('child_process'),W=ms=>new Promise(r=>setTimeout(r,ms));
const P=9377,ch=spawn('C:/Program Files/Google/Chrome/Application/chrome.exe',['--headless=new','--disable-gpu','--allow-file-access-from-files','--remote-debugging-port='+P,'--user-data-dir=anims/giao/tmp/chrk','--window-size=1440,900','file:///anims/giao/web/index.html'],{stdio:'ignore'});
(async()=>{try{let t;for(let i=0;i<40&&!t;i++){await W(250);try{t=(await(await fetch(`http://127.0.0.1:${P}/json`)).json()).find(z=>z.type==='page')}catch{}}
const ws=new WebSocket(t.webSocketDebuggerUrl);await new Promise(r=>ws.onopen=r);let n=0;const cho={},loi=[];ws.onmessage=e=>{const m=JSON.parse(e.data);if(m.id)cho[m.id](m.result);else if(m.method==='Runtime.exceptionThrown')loi.push(m.params.exceptionDetails.exception?.description||m.params.exceptionDetails.text)};
const S=(method,params={})=>new Promise(r=>{cho[++n]=r;ws.send(JSON.stringify({id:n,method,params}))}),E=async x=>(await S('Runtime.evaluate',{expression:x,returnByValue:true})).result.value;
await S('Runtime.enable');await W(2000);
await E(`window.LOG=[];(function f(){const i=[...document.querySelectorAll('.nh u')].findIndex(z=>z.style.display==='block')+1;if(LOG.at(-1)?.[0]!==i)LOG.push([i,Math.round(performance.now())]);requestAnimationFrame(f)})()`);
const J=async()=>{await S('Input.dispatchKeyEvent',{type:'keyDown',key:'j',code:'KeyJ',text:'j',windowsVirtualKeyCode:74});await S('Input.dispatchKeyEvent',{type:'keyUp',key:'j',code:'KeyJ',windowsVirtualKeyCode:74})};
const lay=async(ten,mong)=>{const L=await E('LOG');const s=L.map(z=>z[0]).join('');console.log(s===mong?'DAT ':'HONG',ten,s,'| ms moi doan',L.slice(1,-1).map((z,i)=>L[i+2][1]-z[1]).join(','));await E('LOG=[[0,performance.now()]]')};
await J();await W(1700);await lay('J mot lan','010');
await J();await W(400);await J();await W(700);await J();await W(2600);await lay('J ba lan','01230');
await J();await W(1050);await J();await W(1200);await lay('J qua tre','010');
await E(`document.getElementById('ca').click()`);await W(3600);await lay('nut tu danh','01230');
const r=await E(`(()=>{const e=document.getElementById('da');e.scrollIntoView({block:'center'});const b=e.getBoundingClientRect();return[b.x+20,b.y+20]})()`);for(const type of['mousePressed','mouseReleased'])await S('Input.dispatchMouseEvent',{type,x:r[0],y:r[1],button:'left',clickCount:1});await W(1700);await lay('bam chuot nut Danh','010');
console.log('loi trang:',loi.length?loi:'khong');await S('Browser.close')}catch(e){console.log('LOI',e)}finally{ch.kill();process.exit()}})();
