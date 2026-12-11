(function(){
"use strict";
const $=id=>document.getElementById(id);
const endpoints=[
{group:"System",id:"health",method:"GET",path:"/health",name:"Health check",desc:"Check whether the API process is responding.",auth:false,body:null},
{group:"Authentication",id:"register",method:"POST",path:"/v1/auth/register",name:"Register account",desc:"Create an account using a username and password. Passwords are processed by the server authentication service.",auth:false,body:{username:"adventurer",password:"change-me"}},
{group:"Authentication",id:"login",method:"POST",path:"/v1/auth/login",name:"Login",desc:"Authenticate and receive a bearer token for protected routes.",auth:false,body:{username:"adventurer",password:"change-me"}},
{group:"Authentication",id:"logout",method:"POST",path:"/v1/auth/logout",name:"Logout",desc:"Revoke the supplied session token.",auth:false,body:{token:""}},
{group:"Characters",id:"characters",method:"GET",path:"/v1/characters",name:"List characters",desc:"List characters available to the authenticated account. Current server implementation is an in-memory development adapter.",auth:true,body:null},
{group:"Characters",id:"create-character",method:"POST",path:"/v1/characters",name:"Create character",desc:"Create a new character with a supported race and class identifier.",auth:true,body:{name:"Aelwyn",race:"human",class_id:"warrior"}},
{group:"Characters",id:"get-character",method:"GET",path:"/v1/characters/{character_id}",name:"Get character",desc:"Fetch character attributes and derived combat statistics.",auth:true,body:null,params:["character_id"]},
{group:"Characters",id:"grant-xp",method:"POST",path:"/v1/characters/{character_id}/grant-xp",name:"Grant experience",desc:"Apply an experience amount and return resulting level progression.",auth:true,body:{amount:250},params:["character_id"]},
{group:"Combat",id:"combat",method:"POST",path:"/v1/characters/{character_id}/combat",name:"Run combat",desc:"Resolve a server-side combat encounter for the selected character.",auth:true,body:{enemy_name:"Ashen Sentinel",enemy_tier:"trash",enemy_rank:"normal"},params:["character_id"]},
{group:"Combat",id:"enemies",method:"GET",path:"/v1/enemies",name:"Enemy tiers & ranks",desc:"Return configured enemy tier baselines and rank multipliers.",auth:false,body:null},
{group:"Catalog",id:"catalog",method:"GET",path:"/v1/catalog",name:"Item catalog",desc:"List the item definitions currently registered in the game catalog.",auth:false,body:null},
{group:"Catalog",id:"catalog-item",method:"GET",path:"/v1/catalog/{item_id}",name:"Get catalog item",desc:"Inspect an item definition, stats, procs and PvE/PvP power.",auth:false,body:null,params:["item_id"]}
];
let selected=endpoints[0],responseData=null;
const savedBase=localStorage.getItem("ab-api-base")||"http://127.0.0.1:8420";
$("baseUrl").value=savedBase;
$("baseUrl").addEventListener("change",()=>localStorage.setItem("ab-api-base",$("baseUrl").value.trim().replace(/\/$/,"")));
function renderList(filter=""){
 const host=$("endpointList");host.innerHTML="";
 let last="";
 endpoints.filter(e=>(e.name+" "+e.path+" "+e.group).toLowerCase().includes(filter.toLowerCase())).forEach(e=>{
  if(e.group!==last){const h=document.createElement("div");h.className="group-title";h.textContent=e.group;host.append(h);last=e.group;}
  const b=document.createElement("button");b.className="endpoint"+(e.id===selected.id?" active":"");b.innerHTML='<span class="method '+e.method.toLowerCase()+'">'+e.method+'</span><span class="endpoint-name"></span>';
  b.querySelector(".endpoint-name").append(document.createTextNode(e.name));const small=document.createElement("small");small.textContent=e.path;b.querySelector(".endpoint-name").append(small);
  b.addEventListener("click",()=>{selected=e;renderList($("endpointSearch").value);renderDetail();});host.append(b);
 });
}
function renderDetail(){
 $("detailTitle").textContent=selected.name;$("detailDesc").textContent=selected.desc;
 $("methodTag").textContent=selected.method;$("methodTag").className="method "+selected.method.toLowerCase();
 $("pathText").textContent=selected.path;$("authText").textContent=selected.auth?"Bearer token required":"Public endpoint";
 $("authText").style.color=selected.auth?"#e7c783":"#8dd9bf";
 const pathInputs=$("pathInputs");pathInputs.innerHTML="";
 (selected.params||[]).forEach(p=>{const wrap=document.createElement("div");wrap.className="field";const label=document.createElement("label");label.textContent=p.replaceAll("_"," ");const input=document.createElement("input");input.id="param-"+p;input.placeholder="Enter "+p;input.value="";wrap.append(label,input);pathInputs.append(wrap);});
 $("bodyField").classList.toggle("hidden",!selected.body);
 $("bodyJson").value=selected.body?JSON.stringify(selected.body,null,2):"";
 $("authField").classList.toggle("hidden",!selected.auth);
 $("sendBtn").textContent="Send request";$("responseBox").innerHTML='<div class="response-empty">No response yet. Configure the API address and send a request.</div>';
}
function finalPath(){
 let path=selected.path;
 (selected.params||[]).forEach(p=>{const val=$("param-"+p)?.value.trim();if(!val)throw new Error("Enter "+p.replaceAll("_"," ")+" before sending.");path=path.replace("{"+p+"}",encodeURIComponent(val));});
 return path;
}
function pretty(data){return JSON.stringify(data,null,2);}
async function send(){
 const btn=$("sendBtn");btn.disabled=true;btn.textContent="Sending…";
 try{
  const base=$("baseUrl").value.trim().replace(/\/$/,"");if(!base)throw new Error("Set the API base URL first.");
  const path=finalPath();let body;
  if(selected.body){try{body=JSON.parse($("bodyJson").value);}catch(e){throw new Error("Request body is not valid JSON: "+e.message);}}
  const headers={"Accept":"application/json"};
  if(body!==undefined)headers["Content-Type"]="application/json";
  const token=$("bearerToken").value.trim();if(selected.auth&&token)headers.Authorization="Bearer "+token;
  const started=performance.now();
  const res=await fetch(base+path,{method:selected.method,headers,body:body===undefined?undefined:JSON.stringify(body)});
  const raw=await res.text();let data;try{data=raw?JSON.parse(raw):{};}catch(_){data={raw};}
  const elapsed=Math.round(performance.now()-started);responseData=data;
  $("responseBox").innerHTML="";
  const head=document.createElement("div");head.className="response-head";
  const status=document.createElement("strong");status.textContent=res.status+" "+res.statusText;status.style.color=res.ok?"#8ed6b5":"#ef9b91";
  const timing=document.createElement("span");timing.textContent=elapsed+" ms · "+raw.length+" bytes";
  head.append(status,timing);
  const pre=document.createElement("pre");pre.textContent=pretty(data);$("responseBox").append(head,pre);
  $("lastStatus").textContent=res.status;$("lastLatency").textContent=elapsed+" ms";
  $("connectionDot").className="dot "+(res.ok?"ok":"bad");$("connectionText").textContent=res.ok?"Request succeeded":"API returned "+res.status;
  if(selected.id==="login"&&data.token)$("bearerToken").value=data.token;
 }catch(err){
  $("responseBox").innerHTML="";const pre=document.createElement("pre");pre.textContent=err.message;$("responseBox").append(pre);
  $("connectionDot").className="dot bad";$("connectionText").textContent="Request failed";
  $("lastStatus").textContent="—";$("lastLatency").textContent="—";
 }finally{btn.disabled=false;btn.textContent="Send request";}
}
function curl(){
 let path;try{path=finalPath();}catch(e){path=selected.path;}
 const base=$("baseUrl").value.trim().replace(/\/$/,"");
 let cmd="curl -i -X "+selected.method+" '"+base+path+"'";
 if(selected.auth&&$("bearerToken").value.trim())cmd+=" -H 'Authorization: Bearer "+$("bearerToken").value.trim()+"'";
 if(selected.body){cmd+=" -H 'Content-Type: application/json' --data '"+$("bodyJson").value.replaceAll("'","'\\''")+"'";}
 navigator.clipboard?.writeText(cmd).then(()=>{$("copyCurl").textContent="Copied";setTimeout(()=>$("copyCurl").textContent="Copy cURL",1300);}).catch(()=>alert(cmd));
}
$("endpointSearch").addEventListener("input",e=>renderList(e.target.value));
$("sendBtn").addEventListener("click",send);$("copyCurl").addEventListener("click",curl);
$("clearToken").addEventListener("click",()=>{$("bearerToken").value="";});
$("baseUrl").addEventListener("change",()=>{$("baseUrl").value=$("baseUrl").value.trim().replace(/\/$/,"");});
$("docsLink").addEventListener("click",()=>window.open("https://github.com/ArkansasIo/pq-cli/tree/main/pqcli/rpg/api","_blank","noopener"));
$("homeLink").addEventListener("click",()=>location.href="game.html");
renderList();renderDetail();
})();