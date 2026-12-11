-- Idempotent starter content records for Auto Battle.
USE autobattle;
INSERT INTO worlds(id,region,name,status,capacity,population,rules_json) VALUES
('na-01','north-america','Aelmoor - Dawn','online',1000,0,JSON_OBJECT('pvp','optional','tier_min',1,'tier_max',9)),
('eu-01','europe','Aelmoor - Dusk','online',1000,0,JSON_OBJECT('pvp','optional','tier_min',1,'tier_max',9)),
('jp-01','japan','Aelmoor - Moon','online',1000,0,JSON_OBJECT('pvp','optional','tier_min',1,'tier_max',9))
ON DUPLICATE KEY UPDATE name=VALUES(name);
INSERT INTO currencies(id,name,max_balance) VALUES
('gold','Gold',999999999),('shards','Aether Shards',999999999),('honor','Honor',999999999),('guild_crest','Guild Crests',999999999)
ON DUPLICATE KEY UPDATE name=VALUES(name);
INSERT INTO profession_definitions(id,name,profession_type,definition_json) VALUES
('alchemy','Alchemy','primary',JSON_OBJECT('focus','potions','crafting',true)),
('blacksmithing','Blacksmithing','primary',JSON_OBJECT('focus','weapons_armor','crafting',true)),
('enchanting','Enchanting','primary',JSON_OBJECT('focus','enchants','crafting',true)),
('engineering','Engineering','primary',JSON_OBJECT('focus','devices','crafting',true)),
('herbalism','Herbalism','gathering',JSON_OBJECT('focus','herbs')),
('inscription','Inscription','primary',JSON_OBJECT('focus','runes','crafting',true)),
('jewelcrafting','Jewelcrafting','primary',JSON_OBJECT('focus','gems','crafting',true)),
('leatherworking','Leatherworking','primary',JSON_OBJECT('focus','leather_armor','crafting',true)),
('mining','Mining','gathering',JSON_OBJECT('focus','ore')),
('skinning','Skinning','gathering',JSON_OBJECT('focus','hides')),
('tailoring','Tailoring','primary',JSON_OBJECT('focus','cloth_armor','crafting',true)),
('cooking','Cooking','secondary',JSON_OBJECT('focus','food','crafting',true)),
('fishing','Fishing','secondary',JSON_OBJECT('focus','fish')),
('archaeology','Archaeology','secondary',JSON_OBJECT('focus','relics'))
ON DUPLICATE KEY UPDATE name=VALUES(name);
INSERT INTO item_definitions(id,name,item_type,rarity,item_level,stack_limit,definition_json) VALUES
('starter_iron_sword','Ironbound Sword','weapon','common',1,1,JSON_OBJECT('slot','main_hand','damage',8)),
('starter_wood_shield','Wayfarer Shield','offhand','common',1,1,JSON_OBJECT('slot','off_hand','armor',4)),
('minor_health_potion','Minor Health Potion','consumable','common',1,20,JSON_OBJECT('effect','heal','amount',50)),
('aether_shard','Aether Shard','material','uncommon',1,999,JSON_OBJECT('crafting_material',true)),
('rough_ore','Rough Ore','material','common',1,999,JSON_OBJECT('crafting_material',true))
ON DUPLICATE KEY UPDATE name=VALUES(name);
INSERT INTO skill_definitions(id,name,school,definition_json) VALUES
('weapon_basic_strike','Basic Strike','martial',JSON_OBJECT('kind','damage','cooldown',0)),
('spell_arcane_bolt','Arcane Bolt','evocation',JSON_OBJECT('kind','projectile','resource','mana')),
('spell_healing_light','Healing Light','celestial',JSON_OBJECT('kind','healing','resource','faith'))
ON DUPLICATE KEY UPDATE name=VALUES(name);
INSERT INTO quest_definitions(id,name,category,definition_json) VALUES
('intro_first_steps','First Steps','campaign',JSON_OBJECT('objectives',JSON_ARRAY('speak_to_warden','defeat_training_dummy'),'xp',100)),
('intro_gathering','A Gatherer Begins','profession',JSON_OBJECT('objectives',JSON_ARRAY('collect_3_herbs'),'xp',50))
ON DUPLICATE KEY UPDATE name=VALUES(name);
INSERT INTO achievement_definitions(id,name,points,definition_json) VALUES
('first_blood','First Blood',5,JSON_OBJECT('condition','win_first_combat')),
('adventurer_level_10','Rising Adventurer',10,JSON_OBJECT('condition','reach_level','value',10)),
('artisan_apprentice','Apprentice Artisan',10,JSON_OBJECT('condition','profession_level','value',10))
ON DUPLICATE KEY UPDATE name=VALUES(name);
INSERT INTO dungeon_definitions(id,name,region,difficulty,definition_json) VALUES
('dungeon_mosslight_grotto','Mosslight Grotto','Aelmoor','normal',JSON_OBJECT('party_size',5,'bosses',JSON_ARRAY('Rootfang','Mire Witch','Grotto Warden'))),
('dungeon_embervault','Embervault','Ashen March','heroic',JSON_OBJECT('party_size',5,'bosses',JSON_ARRAY('Cinder Guard','Ash Matron','Vault Tyrant')))
ON DUPLICATE KEY UPDATE name=VALUES(name);
INSERT INTO raid_definitions(id,name,wing_count,boss_count,definition_json) VALUES
('raid_shadowbane_citadel','Shadowbane Citadel',4,12,JSON_OBJECT('difficulty',JSON_ARRAY('normal','heroic','mythic'),'original_content',true))
ON DUPLICATE KEY UPDATE name=VALUES(name);
