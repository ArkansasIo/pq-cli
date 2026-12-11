/* Auto Battle interactive RPG workspace v2 — local-first, data-driven, accessible panels. */
(()=>{"use strict";
const $=id=>document.getElementById(id),esc=v=>String(v??"").replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const KEY="auto-battle-interactive-v2";
const seed={
 profile:{name:"New Adventurer",race:"Aelorian",className:"Warrior",subclass:"Vanguard",level:1,title:"Wayfarer",realm:"Local Realm",playtime:0},
 stats:{strength:10,dexterity:10,constitution:10,intelligence:10,wisdom:10,charisma:10,vitality:10,spirit:10,luck:10,willpower:10,points:0},
 inventory:[
  {id:"starter-blade",name:"Wayfarer's Blade",type:"Weapon",rarity:"Common",quantity:1,level:1,slot:"main hand",description:"A dependable starting sword."},
  {id:"field-tonic",name:"Field Tonic",type:"Consumable",rarity:"Common",quantity:3,level:1,slot:"",description:"A small restorative draught."},
  {id:"iron-shard",name:"Iron Shard",type:"Material",rarity:"Common",quantity:8,level:1,slot:"",description:"Useful for basic smithing."}
 ],
 gear:[{id:"gear-blade",name:"Wayfarer's Blade",slot:"main hand",rarity:"Common",level:1,power:4},{id:"gear-cloak",name:"Worn Trail Cloak",slot:"back",rarity:"Common",level:1,power:1}],
 abilities:[{id:"ability-strike",name:"Measured Strike",type:"Weapon Art",cost:"10 stamina",cooldown:"3s",status:"Equipped"},{id:"ability-guard",name:"Guard Stance",type:"Defensive",cost:"8 stamina",cooldown:"8s",status:"Equipped"}],
 quests:[{id:"quest-first-road",name:"The First Road",status:"Active",progress:"0/3",reward:"100 XP · 25 gold"}],
 records:{},history:[]

};
const dungeonRegions=[
["frostmere","Frostmere Reach","glacial",["Rimewatch Keep","Blueglass Vault","Wintervein Hollow","Frostbound Crypt","Snowblind Bastion","Aurora Sanctum"]],
["sunscar","Sunscar Expanse","desert",["Suncleft Temple","Mirage Cistern","Dunegrave Tomb","Scorpion Crown","Glasswind Prison","Oasis of Ash"]],
["redwaste","The Redwaste","badlands",["Rustfang Quarry","Bloodstone Hold","Cindertrail Caverns","Dustlord Sepulcher","Ironroot Warren","Red Banner Fortress"]],
["moonfen","Moonfen Marches","haunted wetlands",["Wispwater Chapel","Drowned Bellworks","Mirewatch Refuge","Moonlit Barrows","Bogmother's Den","Sable Reed Monastery"]],
["stormcoast","Stormcoast","tempest coast",["Galehook Lighthouse","Saltspire Garrison","Thunderhead Vault","Shipbreaker Warrens","Tempest Reliquary","Tidecaller Arena"]],
["deepdelve","The Deepdelve","underground",["Obsidian Mine","Echoing Geode","Underking's Court","Crystal Maw","Buried Foundry","The Blind Labyrinth"]],
["verdant","Verdant Expanse","jungle",["Vinecrown Ziggurat","Emerald Canopy","Basilisk Garden","Serpent King's Nest","Sunroot Temple","The Roothollow"]],
["highrealm","The Highrealm","skyborne",["Cloudpiercer Tower","Skyglass Basilica","Zephyr Bastion","Fallen Star Dock","Windcarved Archive","The Aerie Below"]],
["duskfall","Duskfall Province","gloaming",["Duskwatch Manor","Gloamspire Prison","Ravenfall Abbey","Twilight Arsenal","Black Lantern Vault","The Last Procession"]],
["soulreach","Soulreach","spirit realm",["Ancestor's Gate","Whispering Ossuary","Pale River Shrine","Soulbinder's Court","Lanternless Catacomb","The Mourning Hall"]],
["dragonspine","Dragonspine March","draconic highlands",["Wyrmrest Crag","Scaleheart Cavern","Ashwing Aerie","Drakefall Citadel","The Molten Roost","Elderfang Crucible"]],
["starfall","Starfall Frontier","astral",["Cometfall Observatory","Astral Bastion","Meteoric Vault","The Shardway","Starlit Reliquary","Nova Engine"]],
["voidreach","Voidreach","outer void",["Nullgate Citadel","Unmaking Vault","Blackstar Monastery","The Fractured Choir","Abyssglass Labyrinth","Endless Meridian"]]
];
const coreDungeons=[
["drowned-archive","The Drowned Archive","Flooded library",20,80],
["embervault-foundry","Embervault Foundry","Molten industrial forge",60,140],
["thornwake-hollow","Thornwake Hollow","Overgrown catacombs",100,180],
["glass-moon-observatory","Glass Moon Observatory","Arcane observatory",150,240],
["blacktide-bastion","Blacktide Bastion","Coastal fortress",200,300],
["hollow-crown-necropolis","Hollow Crown Necropolis","Royal crypt",260,360],
["skybreak-monastery","Skybreak Monastery","Floating martial temple",320,420],
["ashen-gate-prison","Ashen Gate Prison","Planar prison",380,480],
["eclipse-spire","Eclipse Spire","Lightless tower",460,560],
["worldroot-sanctum","Worldroot Sanctum","Primordial grove",540,640],
["aetherion-descent","Aetherion Descent","Celestial warship",600,700],
["abyssal-engine","Abyssal Engine","Reality forge",660,720]
];
const dungeons=coreDungeons.map(x=>({id:x[0],name:x[1],theme:x[2],level:x[3],levelMax:x[4],party:5,bosses:3,tier:x[0]==="abyssal-engine"?9:1,status:"Available"}));
dungeonRegions.forEach((region,ri)=>region[3].forEach((name,si)=>{const ordinal=ri*6+si,level=Math.min(1+ordinal*9,694);dungeons.push({id:region[0]+"-"+String(si+1).padStart(2,"0"),name,theme:region[2]+" · "+region[1],level,levelMax:Math.min(720,level+79),party:5,bosses:3,tier:Math.min(9,1+Math.floor(ordinal/9)),status:"Available"})}));
const raidNames=[["citadel-of-the-first-flame","Citadel of the First Flame","180–300",2],["tempest-crown","Tempest Crown","300–420",3],["shattered-worldroot","The Shattered Worldroot","420–560",5],["eclipse-of-axioms","Eclipse of Axioms","560–720",7]];
const weaponNames=["Greatsword","Longsword","Shortsword","Rapier","Katana","Scimitar","Axe","Greataxe","Mace","Warhammer","Spear","Polearm","Dagger","Fist","Scythe","Bow","Crossbow","Gun","Throwing","Staff","Wand","Tome","Catalyst"];
seed.records={
 dungeons,
 raids:raidNames.map(x=>({id:x[0],name:x[1],level:x[2],difficulty:"Normal",bosses:12,status:"Available",tier:x[3]})),
 bosses:dungeons.flatMap(d=>[1,2,3].map(n=>({id:d.id+"-boss-"+n,name:d.name+" Guardian "+n,region:d.theme,rank:n===3?"Boss":"Elite",level:d.level,status:"Discovered"}))),
 worldtiers:["Adventurer","Veteran","Champion","Nightmare","Torment","Mythic","Ascendant","Eternal","Abyssal"].map((name,i)=>({id:"world-tier-"+(i+1),name,level:(i*80+1)+"–"+((i+1)*80),tier:i+1,status:i===0?"Available":"Locked"})),
 tower:Array.from({length:100},(_,i)=>({id:"tower-floor-"+(i+1),name:"Floor "+(i+1)+( (i+1)%10===0?" · Guardian":"") ,level:i+1,chapter:Math.ceil((i+1)/10),status:i===0?"Available":"Locked",category:(i+1)%10===0?"Guardian":"Floor"})),
 fortress:Array.from({length:100},(_,i)=>({id:"fortress-floor-"+(i+1),name:"Fortress Floor "+(i+1),level:i+1,chapter:Math.ceil((i+1)/10),status:i===0?"Available":"Locked",category:(i+1)%10===0?"Guardian Gate":"Expedition"})),
 weaponarts:weaponNames.map((name,i)=>({id:"weapon-mastery-"+(i+1),name:name+" Mastery",category:name,level:1,rank:"Novice",status:"Available"})),
 progression:Array.from({length:12},(_,i)=>({id:"level-band-"+(i+1),name:"Band "+(i+1),level:(i*60+1)+"–"+((i+1)*60),milestone:(i+1)*60,status:i===0?"Active":"Locked"})),
 professions:["Alchemy","Blacksmithing","Enchanting","Engineering","Herbalism","Inscription","Jewelcrafting","Leatherworking","Mining","Skinning","Tailoring","Cooking","Fishing","Archaeology"].map(name=>({id:"profession-"+name.toLowerCase(),name,category:["Cooking","Fishing","Archaeology"].includes(name)?"Secondary":["Herbalism","Mining","Skinning"].includes(name)?"Gathering":"Crafting",skill:1,status:"Novice"})),
 trials:Array.from({length:10},(_,i)=>({id:"trial-"+(i+1),name:"Ascendant Trial "+(i+1),level:(i+1)*60,status:"Available"}))
};
let data;
try{data=JSON.parse(localStorage.getItem(KEY)||"null")||structuredClone(seed)}catch{data=JSON.parse(JSON.stringify(seed))}
data.records={...seed.records,...(data.records||{})};
const persist=()=>{try{localStorage.setItem(KEY,JSON.stringify(data))}catch(e){notify("Storage unavailable: "+e.message)}};
const notify=msg=>{let n=$("guiToast");if(n){n.textContent=msg;n.hidden=false;clearTimeout(notify.timer);notify.timer=setTimeout(()=>n.hidden=true,2400)}};
const groups=()=>window.PQGUI?.modules||[];
let currentTab="overview",filterText="",selectedId=null;
const labels={overview:"Overview",manage:"Management",records:"Records & Collection",history:"Activity & History"};
const configs={
 profile:{title:"Character profile",fields:[["name","Character name","text"],["race","Race","text"],["className","Class","text"],["subclass","Subclass","text"],["title","Title","text"],["realm","Realm","text"]],summary:"Identity, class, subclass, current level, title and character history."},
 attributes:{title:"Attribute allocation",fields:["strength","dexterity","constitution","intelligence","wisdom","charisma","vitality","spirit","luck","willpower"].map(x=>[x,x[0].toUpperCase()+x.slice(1),"number"]),summary:"Allocate attribute points and inspect your primary stat profile."},
 inventory:{title:"Inventory",collection:"inventory",fields:[["name","Item name","text"],["type","Category","select","Weapon,Armor,Consumable,Material,Quest,Talisman"],["rarity","Rarity","select","Common,Uncommon,Rare,Epic,Legendary,Mythic"],["quantity","Quantity","number"],["level","Item level","number"],["slot","Equipment slot","text"],["description","Description","text"]]},
 equipment:{title:"Equipment & loadouts",collection:"gear",fields:[["name","Item name","text"],["slot","Gear slot","text"],["rarity","Rarity","select","Common,Uncommon,Rare,Epic,Legendary,Mythic"],["level","Item level","number"],["power","Power","number"]]},
 skills:{title:"Skills & abilities",collection:"abilities",fields:[["name","Ability name","text"],["type","Ability type","text"],["cost","Resource cost","text"],["cooldown","Cooldown","text"],["status","Loadout status","select","Known,Equipped,Locked"]]},
 spellbook:{title:"Spellbook & magic",collection:"spells",fields:[["name","Spell name","text"],["school","Spell school","select","Abjuration,Conjuration,Divination,Enchantment,Evocation,Illusion,Necromancy,Transmutation,Chronomancy,Blood,Nature,Runic,Celestial,Infernal,Void,Storm"],["form","Spell form","select","Damage,Healing,Shield,Control,Summon,Mobility,Utility,Hybrid"],["resource","Resource","select","Mana,Faith,Soul,Essence,Nature,Chi,Focus"],["cost","Resource cost","number"],["cooldown","Cooldown seconds","number"]]},
 quests:{title:"Quest journal",collection:"quests",fields:[["name","Quest name","text"],["status","Quest status","select","Available,Active,Completed,Failed"],["progress","Objective progress","text"],["reward","Reward preview","text"]]},
 dungeons:{title:"Dungeon finder",collection:"dungeons",fields:[["name","Dungeon name","text"],["tier","Difficulty","select","Story,Normal,Heroic,Mythic,Mythic+"],["level","Recommended level","number"],["party","Party size","number"],["status","Queue state","select","Available,Queued,In progress,Completed"]]},
 raids:{title:"Raid browser",collection:"raids",fields:[["name","Raid / wing","text"],["difficulty","Difficulty","select","Normal,Heroic,Mythic"],["bosses","Boss count","number"],["status","Progress","select","Locked,Available,In progress,Completed"]]},
 map:{title:"World map & exploration",collection:"locations",fields:[["name","Location","text"],["region","Region","text"],["biome","Biome","text"],["level","Recommended level","number"],["status","Discovery","select","Unknown,Discovered,Unlocked,Visited"]]},
 professions:{title:"Profession journal",collection:"professions",fields:[["name","Profession","text"],["category","Type","select","Gathering,Crafting,Secondary"],["skill","Skill level","number"],["specialization","Specialization","text"]]},
 party:{title:"Party management",collection:"party",fields:[["name","Member name","text"],["role","Role","select","Tank,Healer,DPS,Support"],["level","Level","number"],["status","Status","select","Invited,Ready,Offline,In encounter"]]},
 guild:{title:"Guild hall",collection:"guild",fields:[["name","Guild / member","text"],["rank","Guild rank","text"],["level","Guild level","number"],["status","Membership","select","Invited,Member,Officer,Leader"]]},
 chat:{title:"Chat channels",collection:"chat",fields:[["name","Channel / message","text"],["type","Channel","select","Say,Party,Guild,World,Trade,Whisper,System"],["message","Message","text"],["status","Delivery","select","Local draft,Sent,Muted"]]},
 bosses:{title:"Boss journal",collection:"bosses",fields:[["name","Boss name","text"],["region","Location","text"],["rank","Encounter rank","select","Elite,Boss,Archboss,Guardian"],["level","Level","number"],["status","Encounter status","select","Unknown,Discovered,Defeated"]]},
};
Object.assign(configs,{
 bags:configs.inventory,
 book:configs.professions,
 ranks:{title:"Ranks & titles",collection:"ranks",fields:[["name","Rank / title","text"],["track","Track","select","Adventurer,Arena,Guild,Profession"],["points","Rank points","number"],["status","Unlock state","select","Locked,Available,Unlocked,Equipped"]]},
 fortress:{title:"Floating fortress campaign",collection:"fortress",fields:[["name","Floor / chamber","text"],["level","Floor number","number"],["chapter","Region / chapter","number"],["status","Progress","select","Locked,Available,In progress,Cleared"],["category","Floor type","select","Expedition,Guardian Gate,Secret"]]},
 progression:{title:"Level progression",collection:"progression",fields:[["name","Progression band","text"],["level","Level range","text"],["milestone","Milestone level","number"],["status","Unlock state","select","Locked,Active,Completed"]]},
 weaponarts:{title:"Weapon arts & mastery",collection:"weaponarts",fields:[["name","Weapon technique","text"],["category","Weapon family","text"],["level","Mastery level","number"],["rank","Mastery rank","text"],["status","Loadout state","select","Locked,Available,Equipped"]]},
 worldtiers:{title:"World tier ladder",collection:"worldtiers",fields:[["name","World tier","text"],["tier","Tier number","number"],["level","Level range","text"],["status","Unlock state","select","Locked,Available,Unlocked"]]},
 tower:{title:"100-floor tower",collection:"tower",fields:[["name","Floor / guardian","text"],["level","Floor number","number"],["chapter","Chapter","number"],["category","Floor type","select","Floor,Guardian"],["status","Progress","select","Locked,Available,In progress,Cleared"]]},
 fortressraids:{title:"Fortress guardian raids",collection:"fortressraids",fields:[["name","Guardian encounter","text"],["level","Recommended level","number"],["party","Party size","number"],["status","Encounter state","select","Locked,Available,Ready,Completed"]]},
 fortressevents:{title:"Fortress floor events",collection:"fortressevents",fields:[["name","Event / objective","text"],["category","Event type","text"],["level","Floor band","number"],["status","Progress","select","Locked,Available,Active,Completed"]]},
 trials:{title:"Trials & challenge modes",collection:"trials",fields:[["name","Trial name","text"],["level","Recommended level","number"],["party","Party size","number"],["status","Progress","select","Locked,Available,In progress,Completed"]]},
 groups:{title:"Group finder",collection:"groups",fields:[["name","Group listing","text"],["role","Role needed","select","Tank,Healer,DPS,Support,Any"],["level","Level requirement","number"],["status","Listing state","select","Open,Full,In progress,Closed"]]},
 crafting:{title:"Crafting workbench",collection:"recipes",fields:[["name","Recipe name","text"],["profession","Profession","text"],["skillRequired","Skill required","number"],["materials","Required materials","text"],["output","Crafted item","text"],["status","Recipe state","select","Known,Available,Queued,Completed"]]},
 armory:{title:"Armory & appearance",collection:"armory",fields:[["name","Appearance / set","text"],["slot","Equipment slot","text"],["rarity","Collection rarity","text"],["status","Collection state","select","Locked,Owned,Favorited,Equipped"]]},
 enhance:{title:"Enhancement & tempering",collection:"enhancements",fields:[["name","Upgrade operation","text"],["category","Operation","select","Enhancement,Tempering,Masterworking,Enchanting"],["level","Upgrade rank","number"],["status","Operation state","select","Available,In progress,Completed"]]},
 gems:{title:"Runes, gems & sockets",collection:"gems",fields:[["name","Rune / gem","text"],["category","Type","select","Rune,Gem,Socket"],["rarity","Grade","text"],["status","State","select","Owned,Socketed,Available,Locked"]]},
 talents:{title:"Talent trees",collection:"talents",fields:[["name","Talent node","text"],["category","Tree / branch","text"],["level","Rank","number"],["status","Unlock state","select","Locked,Available,Learned"]]},
 reputation:{title:"Faction reputation",collection:"reputation",fields:[["name","Faction","text"],["standing","Reputation points","number"],["category","Region","text"],["status","Standing","select","Hostile,Neutral,Friendly,Honored,Exalted"]]},
 companions:{title:"Companion roster",collection:"companions",fields:[["name","Companion","text"],["category","Role","select","Tank,DPS,Healer,Support,Mount"],["level","Bond level","number"],["status","Roster state","select","Owned,Active,Favorite,Locked"]]},
 biomes:{title:"Zones & biomes",collection:"biomes",fields:[["name","Zone / biome","text"],["category","Biome type","text"],["level","Recommended level","number"],["status","Discovery","select","Unknown,Discovered,Unlocked,Visited"]]},
 events:{title:"World events",collection:"events",fields:[["name","World event","text"],["category","Event type","text"],["level","World tier","number"],["status","Event state","select","Scheduled,Available,Active,Completed"]]},
 fortresses:{title:"Fortresses & strongholds",collection:"strongholds",fields:[["name","Stronghold","text"],["region","Region","text"],["level","Recommended level","number"],["status","Control state","select","Contested,Enemy held,Allied,Secured"]]},
 gathering:{title:"Gathering routes",collection:"gathering",fields:[["name","Gathering route","text"],["category","Resource type","text"],["level","Skill requirement","number"],["status","Route state","select","Unknown,Discovered,Tracked,Completed"]]},
 friends:{title:"Friends & contacts",collection:"friends",fields:[["name","Player / contact","text"],["status","Presence","select","Online,Away,Offline,Blocked"],["category","Relationship","text"]]},
 mounts:{title:"Mount collection",collection:"mounts",fields:[["name","Mount","text"],["category","Movement type","select","Ground,Flying,Water,Special"],["level","Bond level","number"],["status","Collection state","select","Locked,Owned,Favorited,Active"]]},
 pets:{title:"Pet collection",collection:"pets",fields:[["name","Pet","text"],["category","Family","text"],["level","Bond level","number"],["status","Collection state","select","Locked,Owned,Favorited,Active"]]},
 wardrobe:{title:"Appearance wardrobe",collection:"wardrobe",fields:[["name","Appearance","text"],["category","Slot","text"],["rarity","Style tier","text"],["status","Collection state","select","Locked,Owned,Favorited,Equipped"]]},
 lore:{title:"Lore & bestiary codex",collection:"lore",fields:[["name","Codex entry","text"],["category","Entry type","text"],["region","Region","text"],["status","Discovery","select","Unknown,Discovered,Complete"]]}
});
const genericFields=(id)=>configs[id]?.fields||[["name","Name / record title","text"],["category","Category / type","text"],["status","Status","select","Planned,Available,Active,Completed,Locked"],["level","Level / rank","number"],["notes","Notes / description","text"]];
function collection(id){const key=configs[id]?.collection||id;if(!data.records[key])data.records[key]=[];return data.records[key]}
function isCore(id){return ["profile","attributes"].includes(id)}
function recordList(id){if(id==="bags")return data.inventory;if(id==="book")return collection("professions");if(id==="profile")return [data.profile];if(id==="attributes")return Object.entries(data.stats).filter(([k])=>k!=="points").map(([name,value])=>({id:name,name,value}));if(id==="inventory")return data.inventory;if(id==="equipment")return data.gear;if(id==="skills")return data.abilities;if(id==="quests")return data.quests;return collection(id)}
function fieldHtml(f,val){const [key,label,type,opts]=f;let v=val??"";if(type==="select")return '<label class="ab-field"><span>'+esc(label)+'</span><select name="'+esc(key)+'">'+opts.split(",").map(o=>'<option '+(String(v)===o?'selected':'')+'>'+esc(o)+'</option>').join("")+'</select></label>';return '<label class="ab-field"><span>'+esc(label)+'</span><input name="'+esc(key)+'" type="'+(type==="number"?"number":"text")+'" '+(type==="number"?'min="0" step="1"':'')+' value="'+esc(v)+'" required></label>'}
function pageTitle(id){for(const m of groups())for(const p of m.pages)if(p.id===id)return p.title;return id}
function active(){const s=window.PQGUI?.getState?.();return {s,m:groups().find(x=>x.id===s?.module),p:groups().find(x=>x.id===s?.module)?.pages.find(x=>x.id===s?.page)}}
function categoryLabel(id){return ({character:"Character",inventory:"Inventory & Gear",combat:"Combat Systems",world:"World & Exploration",activities:"Dungeons, Trials & Raids",quests:"Quests & Story",professions:"Professions & Crafting",social:"Social & Community",competitive:"PvP & Competitive",collections:"Collections & Codex",system:"System & Interface",guide:"Guide & Design"})[id]||id}
function metrics(id){const rows=recordList(id);if(id==="profile")return [["Character",data.profile.name],["Level",data.profile.level],["Class",data.profile.className],...(data.runtime?[["Health",data.runtime.hp+" / "+data.runtime.maxHp],["XP",data.runtime.xp],["Gold",data.runtime.gold]]:[])];if(id==="attributes")return [["Available points",data.stats.points],["Attributes",10],["Total rating",Object.entries(data.stats).filter(([k])=>k!=="points").reduce((a,[,v])=>a+Number(v||0),0)]];if(id==="inventory"||id==="bags")return [["Unique items",rows.length],["Item stacks",rows.reduce((n,x)=>n+Number(x.quantity||1),0)],["Capacity","—"]];if(id==="equipment")return [["Equipped slots",rows.length],["Gear power",rows.reduce((n,x)=>n+Number(x.power||0),0)],["Loadouts",1]];if(id==="skills"||id==="spellbook")return [["Known",rows.length],["Equipped",rows.filter(x=>x.status==="Equipped").length],["Loadout slots",8]];return [["Records",rows.length],["Active",rows.filter(x=>/active|progress|ready|available|visited/i.test(x.status||"")).length],["Completed",rows.filter(x=>/completed|defeated/i.test(x.status||"")).length]]}
function render(){
 const c=active(),root=$("page-gui-workspace");if(!c.p||!root)return;
 root.hidden=false;document.querySelectorAll(".page").forEach(x=>{if(x.id!=="page-gui-workspace")x.hidden=true});
 $("guiModuleTitle").textContent=categoryLabel(c.m.id);$("guiPageTitle").textContent=pageTitle(c.p.id);$("guiBreadcrumb").textContent=categoryLabel(c.m.id)+" / "+pageTitle(c.p.id);
 const cfg=configs[c.p.id],d=window.PQGUI.getSystemDossier?.(c.p.id);
 $("guiPageDesc").textContent=d?.purpose||cfg?.summary||c.p.desc||"Interactive game system workspace.";
 $("guiPageLead").textContent=d?.lead||cfg?.summary||("Manage "+pageTitle(c.p.id).toLowerCase()+" records, inspect details and save changes to this browser profile.");
 $("guiPagePurpose").textContent="Local-first interactive workspace · changes are saved in this browser. Shared online play requires server services.";
 $("guiPageDetails").innerHTML="";
 $("guiSubnav").innerHTML=c.m.pages.map(p=>'<button type="button" data-gui-page="'+c.m.id+':'+p.id+'" '+(p.id===c.p.id?'aria-current="page"':'')+'>'+esc(p.title)+'</button>').join("");
 const ms=metrics(c.p.id);
 $("guiPanelGrid").innerHTML='<div class="ab-toolbar"><div class="ab-tabs">'+Object.entries(labels).map(([k,v])=>'<button type="button" data-ab-tab="'+k+'" class="'+(currentTab===k?'active':'')+'">'+v+'</button>').join("")+'</div><div class="ab-actions"><button type="button" data-ab-action="add">＋ Add / Create</button><button type="button" data-ab-action="refresh">Refresh</button></div></div>'+
 '<div class="ab-metrics">'+ms.map(x=>'<div><span>'+esc(x[0])+'</span><strong>'+esc(x[1])+'</strong></div>').join("")+'</div>'+
 (currentTab==="overview"?overviewHtml(c.p.id,d):currentTab==="manage"?manageHtml(c.p.id):currentTab==="records"?recordsHtml(c.p.id):historyHtml());
 bindForms(c.p.id);
}
function overviewHtml(id,d){const rows=recordList(id),desc=d?.sections||[];return '<div class="ab-grid"><section class="ab-card ab-wide"><div class="ab-card-head"><div><small>ACTIVE SYSTEM</small><h3>'+esc(pageTitle(id))+'</h3></div><span class="ab-status">LOCAL PROFILE</span></div><p>'+esc(d?.purpose||configs[id]?.summary||"Manage and inspect this game system.")+'</p><div class="ab-kpis">'+metrics(id).map(x=>'<div><span>'+esc(x[0])+'</span><b>'+esc(x[1])+'</b></div>').join("")+'</div></section><section class="ab-card"><h3>Quick actions</h3><div class="ab-quick">'+quickActions(id).map(x=>'<button data-ab-action="'+x[0]+'">'+esc(x[1])+'</button>').join("")+'</div></section><section class="ab-card"><h3>System rules & information</h3><ul class="ab-list">'+(desc.length?desc.slice(0,5).map(x=>'<li><b>'+esc(x[0])+'</b><span>'+esc(x[1])+'</span></li>').join(""):'<li><b>Workflow</b><span>Create records, review details, and save validated changes.</span></li>')+'</ul></section><section class="ab-card ab-wide"><h3>Recent records</h3>'+listHtml(id,rows.slice(0,5))+'</section></div>'}
function quickActions(id){if(id==="inventory"||id==="bags")return [["add","Add item"],["sort","Sort by rarity"],["records","View all items"]];if(id==="equipment")return [["add","Add gear"],["equip-best","Equip highest power"],["records","View loadout"]];if(id==="attributes")return [["allocate","Allocate +1 point"],["reset-stats","Reset to base"]];if(id==="profile")return [["edit-profile","Edit profile"],["save","Save character"]];if(["dungeons","raids","tower","trials","fortressraids"].includes(id))return [["queue","Join / start activity"],["records","View encounters"]];if(["map","biomes","worldtiers","events"].includes(id))return [["discover","Discover location"],["records","View world records"]];return [["add","Create record"],["records","Browse records"],["history","View history"]]}
function listHtml(id,rows){if(!rows.length)return '<div class="ab-empty">No records yet. Use <b>Add / Create</b> to populate this system.</div>';return '<div class="ab-record-list">'+rows.map(r=>'<article class="ab-record"><div class="ab-record-main"><b>'+esc(r.name||r.id||"Unnamed record")+'</b><small>'+esc([r.type||r.category||r.slot||"",r.rarity||r.status||"",r.level?"Level "+r.level:""].filter(Boolean).join(" · "))+'</small></div><div class="ab-record-actions"><button data-ab-select="'+esc(r.id)+'">Details</button></div></article>').join("")+'</div>'}
function manageHtml(id){const fields=cfgFields(id);return '<div class="ab-grid"><section class="ab-card ab-wide"><h3>Create or update</h3><form id="abRecordForm" class="ab-form">'+fields.map(f=>fieldHtml(f,"")).join("")+'<div class="ab-actions"><button type="submit">Save record</button><button type="reset" class="secondary">Clear form</button></div></form></section><section class="ab-card"><h3>Selected record</h3><div id="abSelectedDetail" class="ab-empty">Choose a record from Records & Collection to inspect and edit it.</div></section><section class="ab-card"><h3>Rules & validation</h3><p>Required fields are checked before saving. Quantity, level, cost and skill values cannot be negative. Changes are recorded in the local activity history.</p></section></div>'}
function cfgFields(id){if(configs[id]?.fields)return configs[id].fields;if(id==="character")return configs.profile.fields;return genericFields(id)}
function recordsHtml(id){const rows=recordList(id).filter(r=>JSON.stringify(r).toLowerCase().includes(filterText.toLowerCase()));return '<div class="ab-record-toolbar"><input id="abSearch" type="search" placeholder="Search records..." value="'+esc(filterText)+'"><span>'+rows.length+' records</span><button data-ab-action="add">＋ New record</button></div><div class="ab-grid"><section class="ab-card ab-wide"><h3>Records & collection</h3>'+listHtml(id,rows)+'</section><section class="ab-card"><h3>Record details</h3><div id="abSelectedDetail" class="ab-empty">Select a record to view its complete data and available actions.</div></section></div>'}
function historyHtml(){const rows=data.history.slice(-40).reverse();return '<section class="ab-card"><div class="ab-card-head"><h3>Character activity log</h3><button data-ab-action="clear-history">Clear history</button></div>'+(rows.length?'<ol class="ab-history">'+rows.map(x=>'<li><time>'+esc(new Date(x.at).toLocaleString())+'</time><span>'+esc(x.text)+'</span></li>').join("")+'</ol>':'<div class="ab-empty">No activity has been recorded yet.</div>')+'</section>'}
function addHistory(text){data.history.push({at:new Date().toISOString(),text});data.history=data.history.slice(-100);persist()}
function selected(id){return recordList(id).find(x=>x.id===selectedId)}
function showSelected(id){const r=selected(id),el=$("abSelectedDetail");if(!el)return;if(!r){el.innerHTML='<div class="ab-empty">Select a record to inspect its details.</div>';return}el.innerHTML='<div class="ab-selected"><h4>'+esc(r.name||r.id)+'</h4><dl>'+Object.entries(r).filter(([k])=>k!=="id").map(([k,v])=>'<dt>'+esc(k)+'</dt><dd>'+esc(v)+'</dd>').join("")+'</dl><div class="ab-actions"><button data-ab-action="toggle-status" data-id="'+esc(r.id)+'">Advance status</button><button data-ab-action="equip" data-id="'+esc(r.id)+'">Equip / activate</button><button class="danger" data-ab-action="delete" data-id="'+esc(r.id)+'">Delete</button></div></div>'}
function recordById(id,key){return recordList(id).find(x=>x.id===key)}
function setStatus(r){const states=["Available","Active","In progress","Completed","Claimed"];let i=states.indexOf(r.status);r.status=states[(i+1+states.length)%states.length]}
function runAction(action,id){const c=active(),pid=c.p.id,rows=recordList(pid);
 if(action==="add"){currentTab="manage";render();$("abRecordForm")?.querySelector("input")?.focus();return}
 if(action==="records"){currentTab="records";render();return}
 if(action==="history"){currentTab="history";render();return}
 if(action==="refresh"){render();notify("Workspace refreshed.");return}
 if(action==="clear-history"){data.history=[];persist();render();notify("Activity history cleared.");return}
 if(action==="save"){persist();notify("Character workspace saved.");return}
 if(action==="edit-profile"){currentTab="manage";render();return}
 if(action==="allocate"){if(data.stats.points>0){data.stats.strength++;data.stats.points--;addHistory("Allocated one attribute point to Strength.");render();notify("Attribute point allocated.")}else notify("No unspent attribute points.");return}
 if(action==="reset-stats"){data.stats=JSON.parse(JSON.stringify(seed.stats));addHistory("Reset attributes to starting values.");render();return}
 if(action==="sort"){data.inventory.sort((a,b)=>String(a.rarity).localeCompare(String(b.rarity)));addHistory("Sorted inventory by rarity.");render();return}
 if(action==="equip-best"){const best=[...data.gear].sort((a,b)=>Number(b.power||0)-Number(a.power||0))[0];if(best){data.profile.activeWeapon=best.name;addHistory("Equipped highest-power gear: "+best.name);persist();render();notify(best.name+" selected.")}else notify("No gear available.");return}
 if(action==="queue"||action==="discover"){let target=rows[0];if(target){setStatus(target);addHistory((action==="queue"?"Activity":"Discovery")+" updated: "+(target.name||target.id));persist();render();notify("Local activity state updated.")}else notify("Create a record first.");return}
 const r=recordById(pid,id);if(!r)return;
 if(action==="delete"){const key=configs[pid]?.collection||pid;let arr=(pid==="inventory"||pid==="bags")?data.inventory:pid==="equipment"?data.gear:pid==="skills"?data.abilities:pid==="quests"?data.quests:data.records[key]||[];const ix=arr.findIndex(x=>x.id===id);if(ix>=0)arr.splice(ix,1);selectedId=null;addHistory("Deleted record "+(r.name||id));persist();render();notify("Record deleted.");return}
 if(action==="toggle-status"){setStatus(r);addHistory("Updated "+(r.name||id)+" status to "+r.status);persist();render();notify("Status updated.");return}
 if(action==="equip"){if(pid==="inventory"||pid==="bags"||pid==="equipment"){if(pid==="inventory"||pid==="bags"){data.gear.push({...r,id:"gear-"+Date.now(),slot:r.slot||"accessory",power:Number(r.power||r.level||1)});if(window.AutoBattleBridge)window.AutoBattleBridge.equipItem(r.id)}else data.profile.activeWeapon=r.name;addHistory("Equipped / activated "+r.name);persist();render();notify("Equipment updated.")}else{r.status="Equipped";addHistory("Activated "+r.name);persist();render();notify("Loadout updated.")}}
}
function saveRecord(id,form){const fields=cfgFields(id),fd=new FormData(form),obj={id:"rec-"+Date.now().toString(36)+"-"+Math.random().toString(36).slice(2,6)};for(const [key] of fields){let v=fd.get(key);if(v===null||String(v).trim()==="")continue;obj[key]=key==="quantity"||key==="level"||key==="power"||key==="cost"||key==="skill"||key==="party"||key==="bosses"?Number(v):String(v).trim();if(typeof obj[key]==="number"&&obj[key]<0){notify("Numeric values cannot be negative.");return}}
 if(!obj.name&&id!=="attributes"){notify("Enter a name before saving.");return}
 if(id==="profile"){Object.assign(data.profile,obj);delete data.profile.id;if(window.AutoBattleBridge)window.AutoBattleBridge.updateProfile(obj);addHistory("Updated character profile.");}
 else if(id==="attributes"){for(const [k,v] of Object.entries(obj))if(k!=="id")data.stats[k]=v;if(window.AutoBattleBridge)window.AutoBattleBridge.updateStats(obj);addHistory("Updated character attributes.");}
 else{let key=configs[id]?.collection||id,arr=(id==="inventory"||id==="bags")?data.inventory:id==="equipment"?data.gear:id==="skills"?data.abilities:id==="quests"?data.quests:collection(id);arr.push(obj);if((id==="inventory"||id==="bags")&&window.AutoBattleBridge)window.AutoBattleBridge.addItem(obj);addHistory("Created "+(obj.name||"record")+" in "+pageTitle(id)+".")}
 persist();selectedId=obj.id;currentTab="records";render();showSelected(id);notify("Changes saved to this browser.");
}
function bindForms(id){const form=$("abRecordForm");form?.addEventListener("submit",e=>{e.preventDefault();saveRecord(id,form)});$("abSearch")?.addEventListener("input",e=>{filterText=e.target.value;const pos=e.target.selectionStart;render();const input=$("abSearch");input?.focus();input?.setSelectionRange(pos,pos)});if(selectedId)showSelected(id)}
document.addEventListener("click",e=>{
 const tab=e.target.closest("[data-ab-tab]");if(tab){currentTab=tab.dataset.abTab;render();return}
 const select=e.target.closest("[data-ab-select]");if(select){selectedId=select.dataset.abSelect;currentTab="records";render();showSelected(active().p.id);return}
 const action=e.target.closest("[data-ab-action]");if(action){runAction(action.dataset.abAction,action.dataset.id);return}
});
const baseNavigate=window.PQGUI?.navigate;
if(window.PQGUI&&baseNavigate){window.PQGUI.navigate=function(m,p){baseNavigate.call(this,m,p);currentTab="overview";filterText="";selectedId=null;requestAnimationFrame(render)};window.PQGUI.on("page:render",()=>requestAnimationFrame(render));window.PQGUI.on("navigate",()=>requestAnimationFrame(render));}
document.addEventListener("DOMContentLoaded",()=>{const layout=document.querySelector(".layout");if(layout)layout.classList.add("ab-left-nav");const nav=document.querySelector(".layout>.menu");if(nav){nav.querySelectorAll(".navgroup:not([data-gui-group])").forEach(g=>{if(!g.querySelector('[data-page="overview"]'))g.remove()});nav.setAttribute("aria-label","Game navigation");nav.insertAdjacentHTML("afterbegin",'<div class="ab-nav-brand"><span>AUTO BATTLE</span><small>ADVENTURER CONSOLE</small></div><div class="ab-nav-tools"><input id="abNavSearch" type="search" placeholder="Find a page..." aria-label="Find a menu page"><button type="button" id="abExpandNav">Expand all</button></div>');nav.addEventListener("input",e=>{if(e.target.id!=="abNavSearch")return;const q=e.target.value.toLowerCase();nav.querySelectorAll(".navgroup").forEach(g=>{let visible=0;g.querySelectorAll("button[data-gui-page]").forEach(b=>{const show=b.textContent.toLowerCase().includes(q);b.hidden=!show;if(show)visible++});g.hidden=visible===0;if(q)g.open=true})});$("abExpandNav")?.addEventListener("click",()=>nav.querySelectorAll(".navgroup").forEach(g=>g.open=!g.open));}requestAnimationFrame(render)});
window.addEventListener("autobattle:state",e=>{const g=e.detail;if(!g||typeof g!=="object")return;data.profile={...data.profile,name:g.name||data.profile.name,race:g.race||data.profile.race,className:g.klass||data.profile.className,subclass:g.subclass||data.profile.subclass,level:Number(g.level||data.profile.level)};data.stats={...data.stats,...(g.stats||{})};data.runtime={hp:g.hp,maxHp:g.maxHp||g.hp,xp:g.xp||0,gold:g.gold||0,kills:g.kills||0};if(Array.isArray(g.items))data.inventory=g.items.map((x,i)=>({...x,id:x.id||"runtime-item-"+i,type:x.type||"Gear",rarity:x.rarity||"Common",quantity:Number(x.quantity||1),level:Number(x.level||g.level||1),slot:x.slot||"",power:Number(x.power||x.defense||0)}));if(g.equipmentSlots&&typeof g.equipmentSlots==="object"){data.gear=Object.entries(g.equipmentSlots).map(([slot,itemId])=>{const item=(g.items||[]).find(x=>x.id===itemId);return item?{...item,slot,power:Number(item.power||item.defense||0)}:{id:String(itemId),name:String(itemId),slot,rarity:"Unknown",level:g.level||1,power:0}})}persist();const p=active().p?.id;if(["profile","attributes","inventory","equipment"].includes(p))requestAnimationFrame(render)});
window.AutoBattleUI={version:"2.0",get data(){return JSON.parse(JSON.stringify(data))},save:()=>{persist();return true},navigate:(moduleId,pageId)=>window.PQGUI.navigate(moduleId,pageId),addRecord:(pageId,record)=>{const arr=collection(pageId);arr.push({id:"api-"+Date.now(),...record});persist();addHistory("API added record to "+pageId);return true},getRecords:pageId=>JSON.parse(JSON.stringify(recordList(pageId)))};
persist();
})();