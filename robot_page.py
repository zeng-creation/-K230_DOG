"""UTF-8 robot dashboard and per-action PWM workshop."""
HTML = """<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>电子狗控制与调试</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#101a25;color:#edf4f8;font:16px system-ui,sans-serif}
main{max-width:1040px;margin:auto;padding:20px}h1{font-size:26px;margin:0 0 5px}h2{font-size:20px;margin:0 0 12px}
.muted{color:#a8b7c4;font-size:14px;line-height:1.6}section{background:#1b2a39;padding:18px;border-radius:12px;margin:16px 0}
#video{display:block;width:100%;aspect-ratio:16/9;object-fit:contain;background:#080e15;border-radius:8px}
.row{display:flex;flex-wrap:wrap;align-items:center;gap:9px;margin-top:12px}
button,select,input{font:inherit}button{border:0;border-radius:8px;padding:11px 15px;background:#33495b;color:white;cursor:pointer}
button:hover{background:#496a81}button:disabled{opacity:.45;cursor:wait}.on{background:#237a6b}.stop{background:#ae4141}
select,input[type=number]{background:#101a25;color:#edf4f8;border:1px solid #65798a;border-radius:6px;padding:8px}
select{min-width:180px}input[type=number]{width:100px}input[type=range]{width:100%;accent-color:#5bcead}
.tag{display:inline-block;border-radius:6px;background:#2b4453;padding:3px 8px;margin:2px;font-size:14px}
#message,#tuneMessage{min-height:24px;color:#9bdfcb;white-space:pre-line}#facts{line-height:1.8}
.legs{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;margin-top:16px}
.leg{border:1px solid #435767;border-radius:10px;padding:14px;min-width:0}.leg h3{font-size:17px;margin:0 0 10px}
.pulse{display:grid;grid-template-columns:60px 1fr 100px;align-items:center;gap:8px;margin:9px 0}.pulse label{font-size:14px}
.leg .row button{font-size:13px;padding:8px 10px}.actual{color:#9bdfcb;float:right;font-size:14px}
.statusline{margin-top:12px}.statusline span{margin-right:12px}.tip{border-left:3px solid #5bcead;padding-left:12px}
@media(max-width:620px){main{padding:12px}section{padding:14px}.legs{grid-template-columns:1fr}.pulse{grid-template-columns:55px 1fr 90px}input[type=number]{width:90px}button{padding:11px 12px}}
</style></head><body><main>
<h1>电子狗控制与调试</h1><div class="muted">实时画面 · 人体跟踪 · 四腿动作</div>
<section><img id="video" alt="K230摄像头实时画面"><div id="facts">正在连接设备…</div></section>
<section><h2>云台与运动</h2><div class="row">
<button class="on" onclick="cmd('TRACK_ON')">开启云台跟踪</button><button onclick="cmd('TRACK_OFF')">暂停云台跟踪</button>
<button onclick="cmd('PAN_CENTER')">云台回中</button><button onclick="cmd('PAN_REVERSE')">反转跟踪方向</button>
<button class="stop" onclick="cmd('STOP')">停止动作</button><button class="stop" onclick="cmd('DISARM')">关闭四腿输出</button></div>
<div class="row"><button class="on" onclick="cmd('FOLLOW')">自动跟随人</button><button onclick="cmd('STAND')">立正</button>
<button onclick="cmd('GO')">前进</button><button onclick="cmd('BACK')">后退</button><button onclick="cmd('LEFT')">左转</button><button onclick="cmd('RIGHT')">右转</button></div>
<div class="row"><button onclick="cmd('SIT')">坐下</button><button onclick="cmd('GETDOWN')">趴下</button><button onclick="cmd('SLEEP')">睡觉</button>
<button onclick="cmd('SWING')">摇摆</button><button onclick="cmd('FAST')">快走</button><button onclick="cmd('SCRATCH')">挠痒</button></div>
<p class="muted">手动动作退出四腿自动跟随，最长9秒后站住。云台跟踪独立开关；云台回中前请暂停跟踪。</p>
<p id="message" role="status">等待指令</p></section>
<section id="workshop"><h2>动作脉宽调试</h2>
<p class="muted tip">先架空机身。选择动作，调整各腿脉宽，再试位或试运行动作。单腿试位只接通所选腿，3秒后自动关闭；动作试运行会暂停四腿自动跟随。</p>
<div class="row"><label for="action">调试动作</label><select id="action"></select><button onclick="loadTuning()">重新读取</button></div>
<p id="modeHint" class="muted"></p><div class="statusline muted"><span id="saveState"></span><span id="syncState"></span></div>
<div class="legs" id="legs"></div>
<div class="row"><button class="tune on" onclick="tune('apply')">应用参数</button><button class="tune" onclick="tune('run')">试运行动作</button>
<button class="tune on" onclick="tune('save')">保存，断电后保留</button><button class="tune" onclick="restoreDefaults()">恢复此动作默认值</button>
<button class="stop" onclick="stopTuning()">退出调试并停止</button></div>
<p id="tuneMessage" role="status">正在读取动作参数…</p>
<p class="muted">范围500–2500 µs，中位通常为1500 µs。每条腿的安装方向可能不同，增大脉宽不一定都向后。若顶住、抖动或异响，立即关闭四腿输出并缩小范围。</p>
</section></main><script>
const token='__TOKEN__',msg=document.getElementById('message'),tm=document.getElementById('tuneMessage');
const names={STAND:'立正',GO:'前进',BACK:'后退',LEFT:'左转',RIGHT:'右转',FAST:'快走',SWING:'摇摆',SIT:'坐下',GETDOWN:'趴下',SLEEP:'睡觉',SCRATCH:'挠痒'};
const legs=['MOT1 · 前右腿','MOT2 · 后右腿','MOT3 · 前左腿','MOT4 · 后左腿'];
let config=null,draft=null,dirty=false,busy=false,live=null;
function action(){return document.getElementById('action').value}
function info(){return config.actions.find(a=>a.name===action())}
async function request(path,data){const options={cache:'no-store'};if(data!==undefined){options.method='POST';options.headers={'X-Robot-Key':token,'Content-Type':'application/json'};options.body=JSON.stringify(data)}
const r=await fetch(path,options),d=await r.json();if(!r.ok||d.ok===false)throw Error(d.error||('HTTP '+r.status));return d}
async function cmd(name){try{await request('/cmd/'+name,{});msg.textContent='指令已提交：'+(names[name]||name)}catch(e){msg.textContent='发送失败：'+e.message}}
function stateLabel(){if(!config)return;const saved=config.saved[action()];document.getElementById('saveState').textContent=dirty?'已修改，尚未应用':saved&&JSON.stringify(saved)===JSON.stringify(draft)?'已保存，断电后保留':config.profiles[action()]?'临时参数，尚未保存':'使用默认参数'}
function selectAction(){draft=(config.profiles[action()]||config.defaults[action()]).map(r=>r.slice());dirty=false;render()}
function render(){const fixed=info().fixed;document.getElementById('modeHint').textContent=fixed?'固定姿态：分别设置每条腿的目标脉宽。':'连续动作：按小端 / 中位 / 大端映射每条腿的运动范围，保留原步态顺序和节奏。幅度较小的动作不会触及两端。';
document.getElementById('legs').innerHTML=legs.map((name,i)=>'<div class="leg"><h3>'+name+'<span class="actual" id="actual'+i+'">-- µs</span></h3>'+[0,1,2].filter(j=>!fixed||j===1).map(j=>'<div class="pulse"><label for="n'+i+j+'">'+(fixed?'目标':['小端','中位','大端'][j])+'</label><input aria-label="'+name+' '+j+' 滑块" type="range" min="500" max="2500" step="1" id="r'+i+j+'" value="'+draft[i][j]+'" oninput="edit('+i+','+j+',this.value)"><input aria-label="'+name+' '+j+' 脉宽" type="number" min="500" max="2500" step="1" id="n'+i+j+'" value="'+draft[i][j]+'" oninput="edit('+i+','+j+',this.value)"></div>').join('')+'<div class="row">'+(fixed?'<button class="tune" onclick="preview('+i+',1)">单腿试位</button>':[0,1,2].map(j=>'<button class="tune" onclick="preview('+i+','+j+')">试'+['小端','中位','大端'][j]+'</button>').join(''))+'<button onclick="adjust('+i+',-10)">−10 µs</button><button onclick="adjust('+i+',10)">+10 µs</button></div></div>').join('');stateLabel();showLive()}
function edit(i,j,value){if(busy)return;const n=Number(value);if(value===''||!Number.isInteger(n))return;draft[i][j]=n;if(info().fixed)draft[i]=[n,n,n];for(const prefix of ['r','n']){const e=document.getElementById(prefix+i+j);if(e&&e!==document.activeElement)e.value=n}dirty=true;stateLabel()}
function adjust(i,step){edit(i,1,Math.max(500,Math.min(2500,draft[i][1]+step)));render()}
function validate(){for(const row of draft){if(row.some(n=>!Number.isInteger(n)||n<500||n>2500))throw Error('脉宽必须为500–2500 µs的整数');if(row[0]>row[1]||row[1]>row[2])throw Error('每条腿需要满足：小端 ≤ 中位 ≤ 大端')}}
function lock(value){busy=value;document.querySelectorAll('#workshop .tune,#workshop input,#workshop select').forEach(e=>e.disabled=value)}
async function loadTuning(){if(busy)return;try{config=await request('/tuning');const selected=action()||'STAND';document.getElementById('action').innerHTML=config.actions.map(a=>'<option value="'+a.name+'">'+names[a.name]+'</option>').join('');document.getElementById('action').value=selected;selectAction();tm.textContent=config.load_error||'参数已读取。拖动或输入数值后，点击应用或试运行。'}catch(e){tm.textContent='读取失败：'+e.message}}
async function tune(operation){if(!config||busy)return;try{validate();lock(true);tm.textContent='正在核对主板参数…';config=await request('/tuning/'+operation,{action:action(),values:draft});dirty=false;stateLabel();tm.textContent=({apply:'参数已应用并通过主板校验，尚未保存。',save:'已保存；重新上电后自动恢复。',run:'参数已校验，动作已提交，最长9秒。'})[operation]}catch(e){tm.textContent='操作失败：'+e.message}finally{lock(false)}}
async function preview(i,j){if(!config||busy)return;try{const pulse=draft[i][j];if(!Number.isInteger(pulse)||pulse<500||pulse>2500)throw Error('脉宽范围500–2500 µs');lock(true);await request('/tuning/preview',{leg:i+1,pulse});tm.textContent=legs[i]+'试位：'+pulse+' µs，3秒后自动关闭。'}catch(e){tm.textContent='试位失败：'+e.message}finally{lock(false)}}
async function restoreDefaults(){if(!config||busy)return;try{lock(true);config=await request('/tuning/reset',{action:action()});selectAction();tm.textContent='此动作已恢复默认，保存的自定义参数已移除。'}catch(e){tm.textContent='恢复失败：'+e.message}finally{lock(false)}}
async function stopTuning(){try{await request('/tuning/exit',{});tm.textContent='已退出调试，停止四腿动作。'}catch(e){tm.textContent='停止失败：'+e.message;await cmd('DISARM')}}
function showLive(){if(!live)return;for(let i=0;i<4;i++){const e=document.getElementById('actual'+i);if(e)e.textContent=(live.msp_status_ok&&live.leg_us?live.leg_us[i]:'--')+' µs'}document.getElementById('syncState').textContent=live.tuning_ok?'主板参数已校验':'主板参数未确认'}
document.getElementById('action').onchange=selectAction;loadTuning();
const v=document.getElementById('video');function frame(){if(!document.hidden)v.src='/frame.jpg?t='+Date.now();else setTimeout(frame,500)}v.onload=()=>setTimeout(frame,220);v.onerror=()=>setTimeout(frame,1000);frame();
async function refresh(){try{live=await request('/status');const d=live;const fields=[d.found?'发现人':'寻找人','位置 '+d.x+'%','云台 '+(d.pan_us??'--')+' µs','人体跟踪 '+(d.tracking?'开启':'暂停'),'四腿跟随 '+(d.following?'开启':'关闭'),'MSP '+(d.msp_status_ok?'在线':'未确认'),d.environment_valid?d.temperature+' °C · '+d.humidity+' %':'温湿度未就绪','语音次数 '+(d.voice_commands??'--')];document.getElementById('facts').innerHTML=fields.map(t=>'<span class="tag">'+t+'</span>').join('');showLive()}catch(e){document.getElementById('facts').textContent='设备连接中断，正在重试…'}setTimeout(refresh,1000)}refresh();
</script></body></html>"""
