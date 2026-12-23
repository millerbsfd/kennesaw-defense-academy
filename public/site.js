{const s=document.getElementById("strip"),go=d=>s.scrollBy({left:d*s.firstElementChild.offsetWidth*2,behavior:matchMedia("(prefers-reduced-motion:reduce)").matches?"auto":"smooth"});document.getElementById("pv").onclick=()=>go(-1);document.getElementById("nx").onclick=()=>go(1);s.onkeydown=e=>{const d={ArrowLeft:-1,ArrowRight:1}[e.key];if(d){e.preventDefault();go(d)}}}
{const $=i=>document.getElementById(i);
document.addEventListener("click",e=>{const a=e.target.closest("[data-c]");if(a){$("course").value=a.dataset.c;$("course").dispatchEvent(new Event("input",{bubbles:true}))}});
const want=new URLSearchParams(location.search).get("course");if(want&&[...$("course").options].some(o=>o.value===want))$("course").value=want;
$("f").onsubmit=async e=>{e.preventDefault();const f=e.target,m=$("sent"),b=f.querySelector("button");
b.disabled=true;m.className="wide";m.textContent="Sending your request.";
try{const r=await fetch("/",{method:"POST",headers:{"Content-Type":"application/x-www-form-urlencoded"},body:new URLSearchParams(new FormData(f))});
if(!r.ok)throw 0;f.reset();m.textContent="Thank you. We have your request and will reply by email."}
catch{m.className="wide bad";m.textContent="Your request did not send. Please try again, or call 619-796-8847."}
b.disabled=false};}