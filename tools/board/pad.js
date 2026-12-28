"use strict";
const $ = id => document.getElementById(id);
const canvas = document.querySelector("canvas");
const ctx = canvas.getContext("2d");
const tools = [...document.querySelectorAll("[data-tool]")];
const palette = {"سرمه‌ای":"#212443","آبی":"#234ed0","قرمز":"#ce2748","سبز":"#038368","بنفش":"#8340bc","طلایی":"#eda70b"};
const key = "uni-notes-pad-v1";
let ink = palette["سرمه‌ای"], tool = "pen", strokes = [], future = [], active, pointer, timer;
const layer = document.createElement("canvas");
layer.width = canvas.width;
layer.height = canvas.height;
function fit() {
  const box = canvas.parentElement;
  const pad = parseFloat(getComputedStyle(box).paddingTop)*2;
  const w = Math.min(box.clientWidth-pad,(box.clientHeight-pad)*1.6);
  canvas.style.width = w+"px";
  canvas.style.height = w/1.6+"px";
}
new ResizeObserver(fit).observe(canvas.parentElement);
function select(name) {
  tool = name;
  tools.forEach(b => b.setAttribute("aria-pressed",b.dataset.tool===name));
  for (const b of $("colors").children) b.setAttribute("aria-pressed",b.title===Object.keys(palette).find(k=>palette[k]===ink));
}
for (const [label,color] of Object.entries(palette)) {
  const b = document.createElement("button");
  b.title = label;
  b.setAttribute("aria-label",label);
  b.className = "swatch";
  b.style.setProperty("--ink",color);
  b.onclick = () => {ink=color;select(tool==="eraser"?"pen":tool)};
  $("colors").append(b);
}
tools.forEach(b => b.onclick = () => select(b.dataset.tool));
select("pen");

function paint(s) {
  if(s.tool==="clear") {ctx.clearRect(0,0,canvas.width,canvas.height);return}
  ctx.save();
  ctx.strokeStyle=s.ink;
  ctx.lineWidth=s.width;
  ctx.lineCap=ctx.lineJoin="round";
  if(s.tool==="marker") ctx.globalAlpha=.32;
  if(s.tool==="eraser") ctx.globalCompositeOperation="destination-out";
  const p=s.points;
  ctx.beginPath();
  ctx.moveTo(p[0],p[1]);
  if(p.length===2) ctx.lineTo(p[0]+.01,p[1]);
  for(let i=2;i<p.length;i+=2) ctx.lineTo(p[i],p[i+1]);
  ctx.stroke();
  ctx.restore();
}
function persist() {
  clearTimeout(timer);
  timer=null;
  try {
    localStorage.setItem(key,JSON.stringify({strokes,paper:$("paper").value}));
    $("draft").textContent="پیش‌نویس در این مرورگر ذخیره شد";
  } catch {
    $("draft").textContent="ذخیرهٔ پیش‌نویس ممکن نیست. تصویر را دانلود کن.";
  }
}
function controls() {
  $("undo").disabled=!strokes.length;
  $("redo").disabled=!future.length;
  $("clear").disabled=!strokes.length||strokes.at(-1).tool==="clear";
}
function changed() {
  queueFrame();
  $("result").hidden=true;
  controls();
  clearTimeout(timer);
  timer=setTimeout(persist,350);
}
function redraw() {
  ctx.clearRect(0,0,canvas.width,canvas.height);
  strokes.forEach(paint);
  controls();
}
try {
  const saved=JSON.parse(localStorage.getItem(key));
  if(saved) {
    strokes=saved.strokes;
    canvas.dataset.paper=$("paper").value=saved.paper;
    $("draft").textContent="پیش‌نویس قبلی بازیابی شد";
  }
} catch { $("draft").textContent="پیش‌نویس در دسترس نیست" }
redraw();
window.addEventListener("pagehide",()=>{if(timer) persist()});
$("paper").onchange=()=>{canvas.dataset.paper=$("paper").value;changed()};
function point(e) {
  const rect=canvas.getBoundingClientRect();
  return [Math.round((e.clientX-rect.left)*canvas.width/rect.width),
          Math.round((e.clientY-rect.top)*canvas.height/rect.height)];
}
canvas.onpointerdown=e=>{
  if(active || (e.button!==0 && e.button!==5)) return;
  pointer=e.pointerId;
  canvas.setPointerCapture(pointer);
  const name=e.button===5?"eraser":tool;
  const base=layer.getContext("2d");
  base.clearRect(0,0,layer.width,layer.height);
  base.drawImage(canvas,0,0);
  active={ink,tool:name,width:+$("width").value*({marker:7,eraser:10}[name]||1),points:point(e)};
  paint(active);
  queueFrame();
};
function move(e) {
  if(!active || e.pointerId!==pointer) return;
  const p=active.points;
  const samples=e.getCoalescedEvents?.();
  for(const sample of samples?.length?samples:[e]) {
    const [x,y]=point(sample);
    if(p.at(-2)===x && p.at(-1)===y) continue;
    if(active.tool==="line") p.length=2;
    p.push(x,y);
  }
  ctx.clearRect(0,0,canvas.width,canvas.height);
  ctx.drawImage(layer,0,0);
  paint(active);
  queueFrame();
}
canvas.onpointermove=move;
canvas.onpointerup=canvas.onpointercancel=canvas.onlostpointercapture=e=>{
  if(!active||pointer!==e.pointerId) return;
  if(e.type==="pointerup") move(e);
  strokes.push(active);
  active=null;
  future=[];
  changed();
};
function historyStep(from,to){
  if(active||!from.length) return;
  to.push(from.pop());
  redraw();
  changed();
}
$("undo").onclick=()=>historyStep(strokes,future);
$("redo").onclick=()=>historyStep(future,strokes);
$("clear").onclick=()=>{
  if(!active && confirm("تخته پاک شود؟ با واگرد می‌توانی نوشته‌ها را برگردانی.")){
    strokes.push({tool:"clear"});
    future=[];
    redraw();
    changed();
  }
};
document.addEventListener("keydown",e=>{
  if(!(e.ctrlKey||e.metaKey)||e.target===$("uri"))return;
  if(["KeyZ","KeyY"].includes(e.code)){
    e.preventDefault();
    $(e.code==="KeyY"||e.shiftKey?"redo":"undo").click();
  }
});
function snapshot(){
  const out=document.createElement("canvas");
  out.width=canvas.width;out.height=canvas.height;
  const c=out.getContext("2d");
  c.fillStyle="white";c.fillRect(0,0,out.width,out.height);
  c.drawImage(canvas,0,0);
  return new Promise((ok,fail)=>out.toBlob(b=>b?ok(b):fail(new Error()),"image/png"));
}
// One in-flight frame and one pending refresh, even during long pen strokes.
let session=null;
function postLive(s,path,body){
  return fetch(path,{method:"POST",body,headers:{"X-Board":"UniNotes-Board-v1","X-Live":s.id},
    keepalive:path==="/stop",signal:AbortSignal.timeout(8000)});
}
async function stopLive(message){
  const s=session;
  if(!s)return;
  session=null;
  clearInterval(s.ping);
  clearTimeout(s.timer);
  $("live").setAttribute("aria-pressed","false");
  $("live").textContent="حالت زنده";
  $("sync").textContent=message;
  try{
    const response=await postLive(s,"/stop");
    if(!response.ok && response.status!==409)throw new Error();
  }catch{
    if(!session)$("sync").textContent="ارسال متوقف شد. تأیید حذف تصویر موقت ممکن نشد.";
  }
}
function disconnected(s){
  if(s===session)stopLive("ارتباط قطع شد. تخته را دوباره اجرا کن.");
}
function queueFrame(){
  const s=session;
  if(!s||!s.ready)return;
  s.dirty=true;
  $("sync").textContent="در حال به‌روزرسانی تصویر…";
  if(s.timer||s.busy)return;
  s.timer=setTimeout(async()=>{
    s.timer=null;
    if(session!==s)return;
    s.busy=true;
    s.dirty=false;
    try{
      const image=await snapshot();
      if(session!==s)return;
      const response=await postLive(s,"/live",image);
      if(!response.ok)throw new Error();
      if(session===s&&!s.dirty)$("sync").textContent="تصویر به‌روز شد. در چت بگو «تخته رو ببین».";
    }catch{disconnected(s)}
    finally{
      s.busy=false;
      if(session===s && s.dirty)queueFrame();
    }
  },250);
}
$("live").onclick=async()=>{
  if(session)return stopLive("حالت زنده خاموش شد.");
  const s={id:crypto.randomUUID().replaceAll("-","")};
  session=s;
  $("sync").textContent="در حال اتصال به تختهٔ محلی…";
  try{
    const response=await postLive(s,"/start");
    if(session!==s){
      if(response.ok)postLive(s,"/stop").catch(()=>{});
      return;
    }
    if(response.status===409){
      session=null;
      $("sync").textContent="حالت زنده در تب دیگری روشن است. اول آن را خاموش کن.";
      return;
    }
    if(!response.ok)throw new Error();
    s.ready=true;
    $("live").setAttribute("aria-pressed","true");
    $("live").textContent="قطع حالت زنده";
    s.ping=setInterval(async()=>{
      try{if(!(await postLive(s,"/ping")).ok)disconnected(s)}
      catch{disconnected(s)}
    },20000);
    queueFrame();
  }catch{disconnected(s)}
};
window.addEventListener("pagehide",()=>stopLive("حالت زنده خاموش شد."));
document.addEventListener("visibilitychange",()=>{
  if(document.hidden===false)queueFrame();
});
$("download").onclick=async()=>{
  const link=document.createElement("a");
  link.download="Uni-Notes-"+Date.now()+".png";
  link.href=URL.createObjectURL(await snapshot());
  link.click();
  setTimeout(()=>URL.revokeObjectURL(link.href),30000);
};
$("close").onclick=()=>$("result").hidden=true;
$("uri").onclick=()=>$("uri").select();
async function copyLink(){
  try{
    await navigator.clipboard.writeText($("uri").value);
    $("msg").textContent="لینک تصویر کپی شد. در چت بچسبان.";
  }catch{
    $("uri").select();
    $("msg").textContent="تصویر ذخیره شد. لینک را دستی کپی کن.";
  }
}
$("copy").onclick=copyLink;
$("save").onclick=async()=>{
  if(active)return;
  $("save").disabled=true;
  $("result").hidden=true;
  persist();
  $("draft").textContent="در حال ذخیرهٔ تصویر…";
  try{
    const response=await fetch("/snapshot",{method:"POST",headers:{"X-Board":"UniNotes-Board-v1","Content-Type":"image/png"},body:await snapshot()});
    if(!response.ok)throw new Error();
    $("uri").value=(await response.json()).link;
    $("result").hidden=false;
    $("draft").textContent="تصویر در پوشهٔ Boards ذخیره شد";
    await copyLink();
  }catch{
    $("draft").textContent="ذخیره نشد. Board.cmd را باز کن و دوباره بزن یا تصویر را دانلود کن.";
  }finally{$("save").disabled=false}
};
