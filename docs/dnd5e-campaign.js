/* Original 5E-compatible rules and campaign layer for Auto Battle.
 * Rules content is implemented from SRD 5.1 concepts; setting, story and bosses are original.
 */
(function () {
  "use strict";
  const esc = v => String(v == null ? "" : v).replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
  const abilityKeys = ["strength","dexterity","constitution","intelligence","wisdom","charisma"];
  const abilityLabels = {strength:"Strength",dexterity:"Dexterity",constitution:"Constitution",intelligence:"Intelligence",wisdom:"Wisdom",charisma:"Charisma"};
  const abilityMod = score => Math.floor(((Number(score) || 10) - 10) / 2);
  const proficiencyBonus = level => Math.min(6, 2 + Math.floor((Math.max(1, Math.min(20, Number(level) || 1)) - 1) / 4));
  const rollDie = sides => 1 + Math.floor(Math.random() * sides);
  function rollDice(expression) {
    const match = /^(\d+)d(\d+)([+-]\d+)?$/i.exec(String(expression).replace(/\s/g, ""));
    if (!match) throw new Error("Use dice notation such as 1d8 or 2d6+2.");
    const count = Math.min(20, Number(match[1])), sides = Math.min(100, Number(match[2])), modifier = Number(match[3] || 0);
    const rolls = Array.from({length:count}, () => rollDie(sides));
    return {expression, rolls, modifier, total:rolls.reduce((a,b)=>a+b,0)+modifier};
  }
  function d20(options) {
    options = options || {};
    const first = rollDie(20), second = options.advantage || options.disadvantage ? rollDie(20) : null;
    const natural = second == null ? first : options.advantage ? Math.max(first,second) : Math.min(first,second);
    const modifier = Number(options.modifier || 0);
    return {rolls:second == null ? [first] : [first,second], natural, modifier, total:natural+modifier, dc:options.dc == null ? null : Number(options.dc), success:options.dc == null ? null : natural+modifier>=Number(options.dc), critical:natural===20, fumble:natural===1};
  }
  function resolveAttack(character, target) {
    const level = Math.max(1, Number(character.level) || 1);
    const stats = character.stats || {};
    const classId = String(character.klass || character.classId || "");
    const meta = window.PQMMO && window.PQMMO.CLASSES ? window.PQMMO.CLASSES[classId] : null;
    const ability = meta && meta.primary ? meta.primary : "strength";
    const modifier = abilityMod(stats[ability] || 10) + proficiencyBonus(level);
    const roll = d20({modifier});
    const ac = Number(target && target.ac || 10);
    return {...roll, ability, abilityModifier:abilityMod(stats[ability] || 10), proficiency:proficiencyBonus(level), targetAC:ac, hit:roll.total>=ac || roll.critical};
  }
  const classes = {
    "Warcraft · Warrior":["strength",["Arms","Fury","Protection"]],
    "Warcraft · Paladin":["strength",["Holy","Protection","Retribution"]],
    "Warcraft · Hunter":["dexterity",["Beast Mastery","Marksmanship","Survival"]],
    "Warcraft · Rogue":["dexterity",["Assassination","Outlaw","Subtlety"]],
    "Warcraft · Priest":["wisdom",["Discipline","Holy","Shadow"]],
    "Warcraft · Death Knight":["constitution",["Blood","Frost","Unholy"]],
    "Warcraft · Shaman":["wisdom",["Elemental","Enhancement","Restoration"]],
    "Warcraft · Mage":["intelligence",["Arcane","Fire","Frost"]],
    "Warcraft · Warlock":["intelligence",["Affliction","Demonology","Destruction"]],
    "Warcraft · Monk":["dexterity",["Brewmaster","Mistweaver","Windwalker"]],
    "Warcraft · Druid":["wisdom",["Balance","Feral","Guardian","Restoration"]],
    "Warcraft · Demon Hunter":["dexterity",["Havoc","Vengeance"]],
    "Warcraft · Evoker":["intelligence",["Devastation","Preservation","Augmentation"]],
    "Diablo IV · Barbarian":["strength",["Arsenal","Berserker","Warlord"]],
    "Diablo IV · Druid":["wisdom",["Shapeshifter","Stormcaller","Earthwarden"]],
    "Diablo IV · Necromancer":["intelligence",["Bone","Blood","Shadow"]],
    "Diablo IV · Rogue":["dexterity",["Marksman","Cutthroat","Trapper"]],
    "Diablo IV · Sorcerer":["intelligence",["Pyromancer","Frostweaver","Stormweaver"]],
    "Diablo IV · Spiritborn":["dexterity",["Centipede","Eagle","Gorilla","Jaguar"]],
    "Diablo IV · Paladin":["strength",["Arbiter","Zealot","Judicator"]],
    "Diablo IV · Warlock":["intelligence",["Demonology","Chaos","Soulbinder"]],
    "D&D 5E · Barbarian":["strength",["Berserker","Totem Warrior"]],
    "D&D 5E · Bard":["charisma",["Lore","Valor"]],
    "D&D 5E · Cleric":["wisdom",["Life","Light","War"]],
    "D&D 5E · Druid":["wisdom",["Land","Moon"]],
    "D&D 5E · Fighter":["strength",["Champion","Battle Master","Eldritch Knight"]],
    "D&D 5E · Monk":["dexterity",["Open Hand","Shadow","Four Elements"]],
    "D&D 5E · Paladin":["strength",["Devotion","Ancients","Vengeance"]],
    "D&D 5E · Ranger":["dexterity",["Hunter","Beast Master"]],
    "D&D 5E · Rogue":["dexterity",["Thief","Assassin","Arcane Trickster"]],
    "D&D 5E · Sorcerer":["charisma",["Draconic Bloodline","Wild Magic"]],
    "D&D 5E · Warlock":["charisma",["Fiend","Archfey","Great Old One"]],
    "D&D 5E · Wizard":["intelligence",["Abjuration","Evocation","Illusion"]]
  };
  const growthFor = ability => ({[ability]:2,constitution:ability==="constitution"?1:1});
  const races = {
    "D&D 5E · Dragonborn":{strength:2,charisma:1},
    "D&D 5E · Dwarf":{constitution:2},
    "D&D 5E · Elf":{dexterity:2},
    "D&D 5E · Gnome":{intelligence:2},
    "D&D 5E · Half-Elf":{charisma:2,constitution:1,dexterity:1},
    "D&D 5E · Halfling":{dexterity:2},
    "D&D 5E · Half-Orc":{strength:2,constitution:1},
    "D&D 5E · Human":{strength:1,dexterity:1,constitution:1,intelligence:1,wisdom:1,charisma:1},
    "D&D 5E · Tiefling":{charisma:2,intelligence:1},
    "Warcraft · Draenei":{strength:1,wisdom:1,charisma:1},
    "Warcraft · Dwarf":{constitution:2,strength:1},
    "Warcraft · Gnome":{intelligence:2,dexterity:1},
    "Warcraft · Human":{charisma:2,wisdom:1},
    "Warcraft · Night Elf":{dexterity:2,wisdom:1},
    "Warcraft · Orc":{strength:2,constitution:1},
    "Warcraft · Tauren":{constitution:2,strength:1},
    "Warcraft · Troll":{dexterity:2,constitution:1},
    "Warcraft · Undead":{willpower:2,intelligence:1},
    "Warcraft · Blood Elf":{intelligence:2,dexterity:1},
    "Warcraft · Goblin":{dexterity:2,charisma:1},
    "Warcraft · Worgen":{strength:1,dexterity:2},
    "Warcraft · Pandaren":{wisdom:2,constitution:1},
    "Warcraft · Dracthyr":{charisma:2,dexterity:1},
    "Warcraft · Void Elf":{intelligence:2,willpower:1},
    "Warcraft · Lightforged Draenei":{wisdom:2,strength:1},
    "Warcraft · Highmountain Tauren":{constitution:2,wisdom:1},
    "Warcraft · Nightborne":{intelligence:2,charisma:1},
    "Warcraft · Mag'har Orc":{strength:2,constitution:1},
    "Warcraft · Zandalari Troll":{wisdom:2,dexterity:1},
    "Warcraft · Kul Tiran":{constitution:2,charisma:1},
    "Warcraft · Dark Iron Dwarf":{constitution:2,intelligence:1},
    "Warcraft · Vulpera":{dexterity:2,wisdom:1},
    "Warcraft · Mechagnome":{intelligence:2,dexterity:1},
    "Warcraft · Earthen":{constitution:2,strength:1},
    "Warcraft · Haranir":{wisdom:2,dexterity:1}
  };
  if (window.PQMMO) {
    Object.entries(classes).forEach(([name, spec]) => {
      window.PQMMO.CLASSES[name] = {primary:spec[0],resource:["intelligence","wisdom","charisma"].includes(spec[0])?"mp":"stamina",growth:growthFor(spec[0])};
      window.PQMMO.SUBCLASSES[name] = spec[1];
    });
    Object.assign(window.PQMMO.RACES, races);
  }
  const skills = [
    ["Acrobatics","dexterity"],["Animal Handling","wisdom"],["Arcana","intelligence"],["Athletics","strength"],
    ["Deception","charisma"],["History","intelligence"],["Insight","wisdom"],["Intimidation","charisma"],
    ["Investigation","intelligence"],["Medicine","wisdom"],["Nature","intelligence"],["Perception","wisdom"],
    ["Performance","charisma"],["Persuasion","charisma"],["Religion","intelligence"],["Sleight of Hand","dexterity"],
    ["Stealth","dexterity"],["Survival","wisdom"]
  ];
  const conditions = ["Blinded","Charmed","Deafened","Exhaustion","Frightened","Grappled","Incapacitated","Invisible","Paralyzed","Petrified","Poisoned","Prone","Restrained","Stunned","Unconscious"];
  const spells = [
    {name:"Fire Bolt",level:0,school:"Evocation",effect:"Ranged fire attack; 1d10 fire damage."},
    {name:"Guidance",level:0,school:"Divination",effect:"Add 1d4 to one ability check."},
    {name:"Light",level:0,school:"Evocation",effect:"Make an object shed bright light."},
    {name:"Mage Hand",level:0,school:"Conjuration",effect:"Create a spectral hand for simple manipulation."},
    {name:"Sacred Flame",level:0,school:"Evocation",effect:"Target makes a Dexterity save or takes radiant damage."},
    {name:"Cure Wounds",level:1,school:"Evocation",effect:"Restore 1d8 plus spellcasting modifier hit points."},
    {name:"Magic Missile",level:1,school:"Evocation",effect:"Create three force darts that automatically strike."},
    {name:"Shield",level:1,school:"Abjuration",effect:"A reaction grants a temporary defensive bonus."},
    {name:"Thunderwave",level:1,school:"Evocation",effect:"A close-range thunder burst pushes nearby creatures."},
    {name:"Lesser Restoration",level:2,school:"Abjuration",effect:"End one eligible disease or condition."}
  ];
  const monsters = [
    {name:"Goblin Skirmisher",family:"Goblinoid",cr:"1/4",xp:50,ac:15,hp:7,speed:30,stats:{strength:8,dexterity:14,constitution:10,intelligence:10,wisdom:8,charisma:8},attack:"Scimitar",damage:"1d6+2",save:"Dexterity",lore:"A quick raider who uses cover and ambushes."},
    {name:"Skeleton Guard",family:"Undead",cr:"1/4",xp:50,ac:13,hp:13,speed:30,stats:{strength:10,dexterity:14,constitution:15,intelligence:6,wisdom:8,charisma:5},attack:"Rusting blade",damage:"1d6+2",save:"Wisdom",lore:"An animated sentinel bound to a forgotten oath."},
    {name:"Wolf",family:"Beast",cr:"1/4",xp:50,ac:13,hp:11,speed:40,stats:{strength:12,dexterity:15,constitution:12,intelligence:3,wisdom:12,charisma:6},attack:"Bite",damage:"2d4+2",save:"Strength",lore:"A pack hunter that pressures isolated prey."},
    {name:"Zombie",family:"Undead",cr:"1/4",xp:50,ac:8,hp:22,speed:20,stats:{strength:13,dexterity:6,constitution:16,intelligence:3,wisdom:6,charisma:5},attack:"Slam",damage:"1d6+1",save:"Constitution",lore:"A tireless corpse animated by grave magic."},
    {name:"Orc Reaver",family:"Orc",cr:"1/2",xp:100,ac:13,hp:15,speed:30,stats:{strength:16,dexterity:12,constitution:16,intelligence:7,wisdom:11,charisma:10},attack:"Greataxe",damage:"1d12+3",save:"Strength",lore:"A relentless frontline fighter who favors decisive charges."},
    {name:"Giant Spider",family:"Monstrosity",cr:"1",xp:200,ac:14,hp:26,speed:30,stats:{strength:14,dexterity:16,constitution:12,intelligence:2,wisdom:11,charisma:4},attack:"Bite",damage:"1d8+3",save:"Constitution",lore:"A cavern predator whose venom weakens careless explorers."},
    {name:"Owlbear",family:"Monstrosity",cr:"3",xp:700,ac:13,hp:59,speed:40,stats:{strength:20,dexterity:12,constitution:17,intelligence:3,wisdom:12,charisma:7},attack:"Multiattack",damage:"1d10+5",save:"Strength",lore:"A territorial brute with a devastating charge."},
    {name:"Ghoul",family:"Undead",cr:"1",xp:200,ac:12,hp:22,speed:30,stats:{strength:13,dexterity:15,constitution:10,intelligence:7,wisdom:10,charisma:6},attack:"Claws",damage:"2d4+2",save:"Constitution",lore:"A grave-feeder whose claws can paralyze the unwary."},
    {name:"Ogre",family:"Giant",cr:"2",xp:450,ac:11,hp:59,speed:40,stats:{strength:19,dexterity:8,constitution:16,intelligence:5,wisdom:7,charisma:7},attack:"Greatclub",damage:"2d8+4",save:"Strength",lore:"A hulking giant who breaks barricades and battle lines."},
    {name:"Basilisk",family:"Monstrosity",cr:"3",xp:700,ac:15,hp:52,speed:20,stats:{strength:16,dexterity:8,constitution:15,intelligence:2,wisdom:8,charisma:7},attack:"Bite",damage:"2d6+3",save:"Constitution",lore:"Its gaze can turn a careless adventurer to stone."},
    {name:"Wight",family:"Undead",cr:"3",xp:700,ac:14,hp:45,speed:30,stats:{strength:15,dexterity:14,constitution:16,intelligence:10,wisdom:13,charisma:15},attack:"Life-draining blade",damage:"1d8+2",save:"Constitution",lore:"A fallen commander who feeds on the living."},
    {name:"Troll",family:"Giant",cr:"5",xp:1800,ac:15,hp:84,speed:30,stats:{strength:18,dexterity:13,constitution:20,intelligence:7,wisdom:9,charisma:7},attack:"Claw and bite",damage:"1d6+4",save:"Constitution",lore:"A regenerating horror vulnerable to fire and acid."},
    {name:"Young Red Dragon",family:"Dragon",cr:"10",xp:5900,ac:18,hp:178,speed:40,stats:{strength:23,dexterity:10,constitution:21,intelligence:14,wisdom:11,charisma:19},attack:"Bite and fire breath",damage:"2d10+6",save:"Dexterity",lore:"A proud tyrant whose furnace breath scars the land."},
    {name:"Lich",family:"Undead",cr:"21",xp:33000,ac:17,hp:135,speed:30,stats:{strength:11,dexterity:16,constitution:16,intelligence:20,wisdom:14,charisma:16},attack:"Arcane spell",damage:"Varies",save:"Constitution",lore:"An immortal spellcaster who binds its soul to a phylactery."}
  ];
  const acts = [
    {id:1,name:"Ashfall at Briarwatch",levels:"1–2",min:1,region:"Briarwatch March",story:"A falling star cracks the old watchtower. Refugees report ash that whispers names, and the village ward-stones begin to fail.",quests:["Defend the west palisade","Find the missing bell-keeper","Recover the first accord shard"],boss:"The Cinder-Captain",monsters:["Goblin Skirmisher","Wolf"],reward:"Wayfarer signet and the first Accord Shard"},
    {id:2,name:"The Hollow Crown",levels:"2–3",min:2,region:"Barrowfen",story:"A crown buried with the first kings is calling the dead from their cairns. The party must learn why the royal line was erased from every map.",quests:["Map the sunken barrows","Lay the oathbound dead to rest","Break the Hollow Crown"],boss:"Mourn-King Veyr",monsters:["Skeleton Guard","Zombie","Ghoul"],reward:"Barrow key and a relic of the first dynasty"},
    {id:3,name:"Lanterns Below",levels:"4–5",min:4,region:"The Gloamroot",story:"Blue lanterns appear beneath the oldest forest. Their light reveals a buried road leading to a city grown around a living root.",quests:["Follow the lantern trail","Rescue the root-tenders","Silence the brood-mother"],boss:"The Brood-Mother",monsters:["Giant Spider","Owlbear"],reward:"Gloamroot passage and a nature-bound charm"},
    {id:4,name:"Salt and Bone",levels:"6–7",min:6,region:"The Salt Reach",story:"The sea withdraws from the coast, exposing a bone-white road. A drowned order has returned to claim a treaty no living kingdom remembers.",quests:["Secure the tide shrines","Retrieve the drowned treaty","Defeat the Saltbound Marshal"],boss:"Marshal Thalass",monsters:["Ghoul","Wight"],reward:"Tideglass relic and a ship passage"},
    {id:5,name:"The Green Rot",levels:"8–9",min:8,region:"Verdant Scar",story:"A blight spreads from a shattered druidic circle. The party discovers that the forest is not dying; it is trying to contain something beneath it.",quests:["Cleanse three blighted groves","Find the missing circle stones","Seal the root-heart"],boss:"The Rotbound Hart",monsters:["Giant Spider","Basilisk"],reward:"Verdant seal and a new companion pact"},
    {id:6,name:"The Iron Choir",levels:"10–11",min:10,region:"Black Anvil Range",story:"An underground foundry sings in the voices of its workers. Its war-engine is forging armor for an army that has not yet been born.",quests:["Cross the slag bridges","Free the forgebound workers","Shatter the choir engine"],boss:"The Anvil Saint",monsters:["Orc Reaver","Ogre"],reward:"Black Anvil plans and masterwork access"},
    {id:7,name:"A Sky of Broken Wings",levels:"12–13",min:12,region:"Stormglass Peaks",story:"The sky-routes collapse as ancient roosts awaken. A wounded dragon offers a bargain: stop the hunters or watch the mountain kingdoms fall.",quests:["Restore the storm beacons","Win the roost alliance","Confront the Ashwing"],boss:"Ashwing the Tyrant",monsters:["Troll","Young Red Dragon"],reward:"Stormglass flight token and dragon-forged gear"},
    {id:8,name:"The Glass Labyrinth",levels:"14–15",min:14,region:"Mirrorglass Expanse",story:"A mirrored desert rearranges itself around every lie. The Accord's missing clauses are hidden in reflections of choices the heroes have not made.",quests:["Align the seven mirrors","Defeat the false selves","Claim the unbroken clause"],boss:"The Prism Regent",monsters:["Basilisk","Wight"],reward:"Prism focus and a permanent resistance choice"},
    {id:9,name:"The Drowned Star",levels:"16–17",min:16,region:"Nhal Deep",story:"An ancient intelligence stirs beneath the inland sea, bending memories and turning allies against one another. The heroes descend to sever its dream-roots.",quests:["Gather the three anchor seals","Resist the shared nightmare","Break the star-heart"],boss:"Nhal, the Dream Below",monsters:["Troll","Lich"],reward:"Starheart fragment and an epic boon"},
    {id:10,name:"The Ember Throne",levels:"18",min:18,region:"Caldera of Kings",story:"The Cinder-Captain's master reveals the true design: every shard has been used to rebuild a throne capable of rewriting the laws of death.",quests:["Breach the caldera gates","Defeat the shardbound champions","Take the Ember Throne"],boss:"Empress Pyraxis",monsters:["Young Red Dragon","Ogre"],reward:"Ember crown and legendary crafting recipe"},
    {id:11,name:"The Last Eclipse",levels:"19",min:19,region:"The Umbral Meridian",story:"The sun dims as the old Accord unravels. The party must choose which kingdoms, spirits, and forgotten peoples will stand together for the final defense.",quests:["Unite four rival banners","Restore the Meridian beacons","Defeat the Eclipse Herald"],boss:"The Eclipse Herald",monsters:["Lich","Wight"],reward:"Alliance standard and the final oath"},
    {id:12,name:"The Shattered Accord",levels:"20",min:20,region:"The First Threshold",story:"At the place where the world was first divided, the heroes confront the architect of the broken pact. Victory will not restore the old order; it will let the world choose a better one.",quests:["Enter the First Threshold","Resolve the three founding trials","Decide the fate of the Accord"],boss:"Asterion, the First Wyrm",monsters:["Lich","Young Red Dragon"],reward:"Ascendant title, mythic relic, and a new world state"}
  ];
  const storageKey = "pqcli-5e-campaign-v1";
  let campaign = {active:1,completed:[],notes:[]};
  try { campaign = {...campaign,...JSON.parse(localStorage.getItem(storageKey)||"{}")}; } catch (_) {}
  function persistCampaign(){localStorage.setItem(storageKey,JSON.stringify(campaign));}
  function currentCharacter(){return window.AutoBattleBridge && window.AutoBattleBridge.getState ? window.AutoBattleBridge.getState() : null;}
  function populateCreation() {
    const race = document.getElementById("race"), klass = document.getElementById("klass");
    if (race) {
      const old = race.value || "Human"; race.innerHTML = "";
      [["D&D 5E SRD Races",Object.keys(races).filter(x=>x.startsWith("D&D 5E · "))],["Warcraft Races",Object.keys(races).filter(x=>x.startsWith("Warcraft · "))]].forEach(([label,values])=>{
        const group=document.createElement("optgroup");group.label=label;
        values.forEach(value=>{const option=document.createElement("option");option.value=value;option.textContent=value.split(" · ")[1];group.append(option);});
        race.append(group);
      });
      race.value = races[old] ? old : "D&D 5E · Human";
    }
    if (klass) {
      const old=klass.value || "D&D 5E · Fighter";klass.innerHTML="";
      [["Warcraft Classes",Object.keys(classes).filter(x=>x.startsWith("Warcraft · "))],["Diablo IV Classes",Object.keys(classes).filter(x=>x.startsWith("Diablo IV · "))],["D&D 5E SRD Classes",Object.keys(classes).filter(x=>x.startsWith("D&D 5E · "))]].forEach(([label,values])=>{
        const group=document.createElement("optgroup");group.label=label;
        values.forEach(value=>{const option=document.createElement("option");option.value=value;option.textContent=value.split(" · ")[1];group.append(option);});
        klass.append(group);
      });
      klass.value = classes[old] ? old : "D&D 5E · Fighter";
    }
    const create = document.getElementById("create");
    if (create) create.querySelectorAll("*").forEach(el=>{if(el.children.length===0 && /guide\s*(?:&|and)\s*design/i.test(el.textContent||""))el.remove();});
  }
  function addPageAndNavigation() {
    const nav=document.getElementById("nav"), main=document.querySelector(".maincol");
    if(!nav||!main||document.getElementById("page-rules5e"))return;
    const group=document.createElement("details");group.className="navgroup";group.open=true;
    group.innerHTML='<summary>13. Rules & Campaign</summary><div class="nav"><button data-page="rules5e">5E Rules & Bestiary</button><button data-page="story">12-Act Campaign</button></div>';
    nav.append(group);
    const page=document.createElement("section");page.className="box page";page.id="page-rules5e";page.hidden=true;
    page.innerHTML='<h2>D&D 5E-Compatible Rules Engine</h2><p class="small">A local d20 rules layer: ability checks, saving throws, skill checks, attack rolls, proficiency, conditions, spell references and encounter stat blocks.</p><div class="dnd-grid"><article class="dnd-card"><h3>Dice & Checks</h3><div class="dnd-controls"><label>Roll type<select id="dnd-roll-type"><option value="check">Ability check</option><option value="save">Saving throw</option><option value="attack">Attack roll</option><option value="initiative">Initiative</option></select></label><label>Ability<select id="dnd-ability"></select></label><label>Difficulty Class<input id="dnd-dc" type="number" min="1" max="40" value="12"></label><label>Advantage<select id="dnd-edge"><option value="normal">Normal</option><option value="advantage">Advantage</option><option value="disadvantage">Disadvantage</option></select></label></div><button id="dnd-roll">Roll d20</button><div id="dnd-roll-result" class="dnd-result" aria-live="polite">Create or load a character to roll against its stats.</div></article><article class="dnd-card"><h3>Core 5E Rules</h3><div id="dnd-rule-summary" class="dnd-rule-list"></div></article></div><article class="dnd-card"><h3>Bestiary · SRD-inspired encounter data</h3><input id="dnd-monster-search" type="search" placeholder="Search monster, family or CR"><div id="dnd-bestiary" class="dnd-bestiary"></div></article><article class="dnd-card"><h3>Conditions & Spell Reference</h3><div class="dnd-grid"><div><h4>Conditions</h4><div id="dnd-conditions" class="dnd-tags"></div></div><div><h4>Sample spells</h4><div id="dnd-spells" class="dnd-spells"></div></div></div></article><p class="small dnd-attribution">Rules implementation is compatible with the 2014 fifth-edition SRD 5.1 where noted. See <a href="THIRD_PARTY_NOTICES.md" target="_blank" rel="noopener">third-party notices</a>.</p>';
    main.append(page);
    const rules=document.createElement("div");rules.className="dnd-rule-list";
    rules.innerHTML="";
    const story=document.getElementById("page-story");
    if(story){const heading=story.querySelector("h2");if(heading)heading.textContent="The Shattered Accord · Twelve-Act Campaign";const intro=story.querySelector("p");if(intro)intro.textContent="An original high-fantasy campaign structured around 5E-compatible character progression, exploration, tactical encounters, factions and consequential choices.";const content=document.getElementById("story");if(content)content.innerHTML='<div id="dnd-campaign-overview"></div><div id="dnd-act-list" class="dnd-act-list"></div>';}
    document.getElementById("dnd-ability").innerHTML=abilityKeys.map(k=>'<option value="'+k+'">'+abilityLabels[k]+'</option>').join("");
  }
  function renderRules() {
    const summary=document.getElementById("dnd-rule-summary");if(!summary)return;
    summary.innerHTML=[
      ["D20 tests","Roll 1d20 + ability modifier + proficiency when proficient; meet or beat the DC."],
      ["Ability modifier","Floor((ability score − 10) ÷ 2)."],
      ["Proficiency bonus","+2 at levels 1–4, rising to +6 at level 17–20."],
      ["Advantage / disadvantage","Roll two d20s and keep the higher / lower result."],
      ["Combat turn","Movement, one action, optional bonus action, and one reaction per round."],
      ["Resting","Short rests spend hit dice; long rests restore hit points and recover resources."],
      ["Spellcasting","Spell attacks and saving throw DCs use the class spellcasting ability and proficiency."],
      ["Conditions","Condition effects are represented as structured status tags for encounters."]
    ].map(x=>'<div class="dnd-rule-row"><strong>'+esc(x[0])+'</strong><span>'+esc(x[1])+'</span></div>').join("");
    document.getElementById("dnd-conditions").innerHTML=conditions.map(x=>'<span class="dnd-tag">'+esc(x)+'</span>').join("");
    document.getElementById("dnd-spells").innerHTML=spells.map(x=>'<div class="dnd-spell"><strong>'+esc(x.name)+'</strong><span>Level '+x.level+' · '+esc(x.school)+'</span><p>'+esc(x.effect)+'</p></div>').join("");
    renderBestiary();
  }
  function renderBestiary() {
    const target=document.getElementById("dnd-bestiary");if(!target)return;
    const q=(document.getElementById("dnd-monster-search").value||"").toLowerCase();
    target.innerHTML=monsters.filter(m=>(m.name+" "+m.family+" "+m.cr).toLowerCase().includes(q)).map(m=>'<article class="dnd-monster"><div><strong>'+esc(m.name)+'</strong><span>'+esc(m.family)+' · CR '+esc(m.cr)+' · '+m.xp+' XP</span><p>'+esc(m.lore)+'</p></div><div class="dnd-monster-stats"><b>AC '+m.ac+'</b><b>HP '+m.hp+'</b><b>Speed '+m.speed+'</b><b>'+esc(m.attack)+'</b><b>'+esc(m.damage)+'</b></div></article>').join("")||'<p class="small">No monsters match that search.</p>';
  }
  function renderCampaign() {
    const overview=document.getElementById("dnd-campaign-overview"), list=document.getElementById("dnd-act-list");if(!overview||!list)return;
    const character=currentCharacter(), level=character?Number(character.level||1):1, active=acts.find(a=>a.id===campaign.active)||acts[0];
    overview.innerHTML='<div class="dnd-campaign-banner"><div><span class="dnd-kicker">THE SHATTERED ACCORD</span><h3>Act '+active.id+' · '+esc(active.name)+'</h3><p>'+esc(active.story)+'</p></div><div class="dnd-campaign-progress"><strong>'+campaign.completed.length+' / 12</strong><span>Acts completed</span><strong>Level '+level+'</strong><span>Current hero level</span></div></div>';
    list.innerHTML=acts.map(a=>{
      const done=campaign.completed.includes(a.id), unlocked=level>=a.min, selected=campaign.active===a.id;
      return '<article class="dnd-act '+(done?"is-done":"")+(selected?" is-active":"")+'"><div class="dnd-act-top"><span>ACT '+String(a.id).padStart(2,"0")+' · LEVEL '+esc(a.levels)+'</span><span>'+esc(a.region)+'</span></div><h3>'+esc(a.name)+'</h3><p>'+esc(a.story)+'</p><div class="dnd-act-meta"><span><b>Boss:</b> '+esc(a.boss)+'</span><span><b>Enemies:</b> '+esc(a.monsters.join(", "))+'</span><span><b>Reward:</b> '+esc(a.reward)+'</span></div><details><summary>Objectives & encounter notes</summary><ol>'+a.quests.map(q=>'<li>'+esc(q)+'</li>').join("")+'</ol></details><div class="dnd-act-actions"><button data-act-track="'+a.id+'" '+(!unlocked?"disabled":"")+'>'+(selected?"Tracking":"Track Act")+'</button><button data-act-complete="'+a.id+'" '+(!unlocked||done?"disabled":"")+'>'+(done?"Completed":"Mark Complete")+'</button><span>'+(done?"Completed":unlocked?"Available":"Unlocks at level "+a.min)+'</span></div></article>';
    }).join("");
  }
  function runRoll() {
    const character=currentCharacter();if(!character){document.getElementById("dnd-roll-result").textContent="Create or load a character first.";return;}
    const ability=document.getElementById("dnd-ability").value, type=document.getElementById("dnd-roll-type").value, edge=document.getElementById("dnd-edge").value, dc=Number(document.getElementById("dnd-dc").value)||10;
    const stats=character.stats||{}, level=Number(character.level)||1, modifier=abilityMod(stats[ability])+((type==="check"||type==="save")?0:proficiencyBonus(level));
    const result=d20({modifier,dc,advantage:edge==="advantage",disadvantage:edge==="disadvantage"});
    const status=result.success?"SUCCESS":"FAILURE";
    document.getElementById("dnd-roll-result").innerHTML='<strong>'+status+'</strong><span> d20 '+result.rolls.join(" / ")+' + '+modifier+' = '+result.total+' vs DC '+dc+'</span><small>'+abilityLabels[ability]+' modifier '+abilityMod(stats[ability])+' · proficiency '+((type==="check"||type==="save")?"+0":("+"+proficiencyBonus(level)))+(result.critical?" · Natural 20":"")+(result.fumble?" · Natural 1":"")+'</small>';
  }
  function handleNavigation(event) {
    const button=event.target.closest('button[data-page="rules5e"],button[data-page="story"]');if(!button)return;
    event.preventDefault();event.stopImmediatePropagation();
    document.querySelectorAll(".page").forEach(el=>el.hidden=el.id!=="page-"+button.dataset.page);
    document.querySelectorAll("#nav button").forEach(el=>el.classList.toggle("active",el===button));
    const rules=button.dataset.page==="rules5e";
    document.getElementById("pageTitle").textContent=rules?"5E Rules & Bestiary":"12-Act Campaign";
    document.getElementById("pageDesc").textContent=rules?"D20 checks, combat resolution, conditions, spells and monsters.":"The original Shattered Accord campaign, twelve acts from level 1 to 20.";
    if(rules)renderRules();else renderCampaign();
  }
  function install() {
    populateCreation();addPageAndNavigation();renderRules();renderCampaign();
    const nav=document.getElementById("nav");if(nav)nav.addEventListener("click",handleNavigation,true);
    document.getElementById("dnd-roll").addEventListener("click",runRoll);
    document.getElementById("dnd-monster-search").addEventListener("input",renderBestiary);
    document.getElementById("dnd-act-list").addEventListener("click",event=>{
      const track=event.target.closest("[data-act-track]"), complete=event.target.closest("[data-act-complete]");
      if(track){campaign.active=Number(track.dataset.actTrack);persistCampaign();renderCampaign();}
      if(complete){const id=Number(complete.dataset.actComplete);if(!campaign.completed.includes(id))campaign.completed.push(id);campaign.active=Math.min(12,id+1);persistCampaign();renderCampaign();}
    });
    window.addEventListener("autobattle:state",()=>{renderCampaign();});
    window.addEventListener("storage",event=>{if(event.key===storageKey){try{campaign={...campaign,...JSON.parse(event.newValue||"{}")};renderCampaign();}catch(_){}}});
  }
  window.PQ5E = {
    edition:"2014-compatible SRD 5.1 rules implementation",
    abilityMod,proficiencyBonus,rollDice,d20,resolveAttack,skills,conditions,spells,monsters,acts,
    skillCheck:(stats,skill,level,proficient,options)=>{const ability=skills.find(x=>x[0]===skill)?.[1]||"strength";return d20({...options,modifier:abilityMod(stats[ability])+ (proficient?proficiencyBonus(level):0)});},
    savingThrow:(stats,ability,level,proficient,options)=>d20({...options,modifier:abilityMod(stats[ability])+(proficient?proficiencyBonus(level):0)}),
    initiative:(stats,options)=>d20({...options,modifier:abilityMod(stats.dexterity)}),
    armorClass:(dexterity,armorBase)=>Number(armorBase||10)+abilityMod(dexterity),
    spellSaveDC:(stats,ability,level)=>8+proficiencyBonus(level)+abilityMod(stats[ability]),
    actionEconomy:()=>({movement:true,action:true,bonusAction:true,reaction:true}),
    longRest:resources=>({...resources,hp:resources.maxHp||resources.hp,hitDiceRecovered:Math.max(1,Math.floor((resources.level||1)/2))})
  };
  if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",install);else install();
})();