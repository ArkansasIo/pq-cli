-- Auto Battle MySQL 8.0+ canonical MMO schema.
-- Apply with: mysql --default-character-set=utf8mb4 < schema/mysql/001_core.sql
SET NAMES utf8mb4;
SET time_zone = '+00:00';

CREATE DATABASE IF NOT EXISTS autobattle CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci;
USE autobattle;

CREATE TABLE IF NOT EXISTS accounts (
 id CHAR(36) PRIMARY KEY, username VARCHAR(32) NOT NULL UNIQUE,
 email VARCHAR(254) NULL UNIQUE, password_hash VARCHAR(255) NOT NULL,
 status ENUM('active','locked','deleted') NOT NULL DEFAULT 'active',
 created_at TIMESTAMP(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6),
 updated_at TIMESTAMP(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6) ON UPDATE CURRENT_TIMESTAMP(6)
) ENGINE=InnoDB;
CREATE TABLE IF NOT EXISTS account_sessions (
 id CHAR(36) PRIMARY KEY, account_id CHAR(36) NOT NULL, token_hash CHAR(64) NOT NULL UNIQUE,
 expires_at TIMESTAMP(6) NOT NULL, revoked_at TIMESTAMP(6) NULL,
 created_at TIMESTAMP(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6),
 CONSTRAINT fk_session_account FOREIGN KEY(account_id) REFERENCES accounts(id) ON DELETE CASCADE,
 INDEX idx_session_expiry(expires_at), INDEX idx_session_account(account_id)
) ENGINE=InnoDB;
CREATE TABLE IF NOT EXISTS worlds (
 id VARCHAR(64) PRIMARY KEY, region VARCHAR(32) NOT NULL, name VARCHAR(96) NOT NULL,
 status ENUM('online','maintenance','offline','full') NOT NULL DEFAULT 'online',
 capacity INT UNSIGNED NOT NULL DEFAULT 1000, population INT UNSIGNED NOT NULL DEFAULT 0,
 rules_json JSON NOT NULL, updated_at TIMESTAMP(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6) ON UPDATE CURRENT_TIMESTAMP(6),
 INDEX idx_world_region_status(region,status)
) ENGINE=InnoDB;
CREATE TABLE IF NOT EXISTS characters (
 id CHAR(36) PRIMARY KEY, account_id CHAR(36) NOT NULL, world_id VARCHAR(64) NULL,
 name VARCHAR(32) NOT NULL UNIQUE, race_id VARCHAR(32) NOT NULL, class_id VARCHAR(32) NOT NULL,
 level SMALLINT UNSIGNED NOT NULL DEFAULT 1, experience BIGINT UNSIGNED NOT NULL DEFAULT 0,
 world_tier TINYINT UNSIGNED NOT NULL DEFAULT 1, tower_floor SMALLINT UNSIGNED NOT NULL DEFAULT 1,
 zone_id VARCHAR(64) NULL, status ENUM('active','deleted','blocked') NOT NULL DEFAULT 'active',
 data_json JSON NOT NULL, created_at TIMESTAMP(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6),
 updated_at TIMESTAMP(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6) ON UPDATE CURRENT_TIMESTAMP(6),
 CONSTRAINT fk_character_account FOREIGN KEY(account_id) REFERENCES accounts(id) ON DELETE CASCADE,
 CONSTRAINT fk_character_world FOREIGN KEY(world_id) REFERENCES worlds(id) ON DELETE SET NULL,
 INDEX idx_character_account(account_id), INDEX idx_character_world(world_id), INDEX idx_character_level(level)
) ENGINE=InnoDB;
CREATE TABLE IF NOT EXISTS character_attributes (
 character_id CHAR(36) PRIMARY KEY, strength INT NOT NULL DEFAULT 10, dexterity INT NOT NULL DEFAULT 10,
 constitution INT NOT NULL DEFAULT 10, intelligence INT NOT NULL DEFAULT 10, wisdom INT NOT NULL DEFAULT 10,
 vitality INT NOT NULL DEFAULT 10, spirit INT NOT NULL DEFAULT 10, luck INT NOT NULL DEFAULT 10,
 willpower INT NOT NULL DEFAULT 10, charisma INT NOT NULL DEFAULT 10,
 updated_at TIMESTAMP(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6) ON UPDATE CURRENT_TIMESTAMP(6),
 FOREIGN KEY(character_id) REFERENCES characters(id) ON DELETE CASCADE
) ENGINE=InnoDB;
CREATE TABLE IF NOT EXISTS item_definitions (
 id VARCHAR(96) PRIMARY KEY, name VARCHAR(128) NOT NULL, item_type VARCHAR(32) NOT NULL,
 rarity VARCHAR(24) NOT NULL DEFAULT 'common', item_level SMALLINT UNSIGNED NOT NULL DEFAULT 1,
 stack_limit INT UNSIGNED NOT NULL DEFAULT 1, definition_json JSON NOT NULL,
 INDEX idx_item_type(item_type), INDEX idx_item_rarity(rarity,item_level)
) ENGINE=InnoDB;
CREATE TABLE IF NOT EXISTS character_inventory (
 id BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY, character_id CHAR(36) NOT NULL,
 item_id VARCHAR(96) NOT NULL, quantity INT UNSIGNED NOT NULL,
 instance_json JSON NOT NULL, acquired_at TIMESTAMP(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6),
 FOREIGN KEY(character_id) REFERENCES characters(id) ON DELETE CASCADE,
 FOREIGN KEY(item_id) REFERENCES item_definitions(id), INDEX idx_inventory_owner(character_id)
) ENGINE=InnoDB;
CREATE TABLE IF NOT EXISTS equipment_loadouts (
 character_id CHAR(36) NOT NULL, slot VARCHAR(32) NOT NULL, inventory_id BIGINT UNSIGNED NULL,
 PRIMARY KEY(character_id,slot), FOREIGN KEY(character_id) REFERENCES characters(id) ON DELETE CASCADE,
 FOREIGN KEY(inventory_id) REFERENCES character_inventory(id) ON DELETE SET NULL
) ENGINE=InnoDB;
CREATE TABLE IF NOT EXISTS skill_definitions (
 id VARCHAR(96) PRIMARY KEY, name VARCHAR(128) NOT NULL, school VARCHAR(32) NULL,
 definition_json JSON NOT NULL
) ENGINE=InnoDB;
CREATE TABLE IF NOT EXISTS character_skills (
 character_id CHAR(36) NOT NULL, skill_id VARCHAR(96) NOT NULL, skill_rank SMALLINT UNSIGNED NOT NULL DEFAULT 1,
 unlocked_at TIMESTAMP(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6),
 PRIMARY KEY(character_id,skill_id), FOREIGN KEY(character_id) REFERENCES characters(id) ON DELETE CASCADE,
 FOREIGN KEY(skill_id) REFERENCES skill_definitions(id)
) ENGINE=InnoDB;
CREATE TABLE IF NOT EXISTS quest_definitions (
 id VARCHAR(96) PRIMARY KEY, name VARCHAR(160) NOT NULL, category VARCHAR(32) NOT NULL,
 definition_json JSON NOT NULL
) ENGINE=InnoDB;
CREATE TABLE IF NOT EXISTS character_quests (
 character_id CHAR(36) NOT NULL, quest_id VARCHAR(96) NOT NULL,
 state ENUM('available','active','completed','abandoned') NOT NULL DEFAULT 'available',
 progress_json JSON NOT NULL, accepted_at TIMESTAMP(6) NULL, completed_at TIMESTAMP(6) NULL,
 PRIMARY KEY(character_id,quest_id), FOREIGN KEY(character_id) REFERENCES characters(id) ON DELETE CASCADE,
 FOREIGN KEY(quest_id) REFERENCES quest_definitions(id), INDEX idx_quest_state(state)
) ENGINE=InnoDB;
CREATE TABLE IF NOT EXISTS profession_definitions (
 id VARCHAR(48) PRIMARY KEY, name VARCHAR(96) NOT NULL, profession_type ENUM('primary','secondary','gathering') NOT NULL,
 definition_json JSON NOT NULL
) ENGINE=InnoDB;
CREATE TABLE IF NOT EXISTS character_professions (
 character_id CHAR(36) NOT NULL, profession_id VARCHAR(48) NOT NULL,
 skill_level SMALLINT UNSIGNED NOT NULL DEFAULT 1, specialization VARCHAR(64) NULL,
 PRIMARY KEY(character_id,profession_id), FOREIGN KEY(character_id) REFERENCES characters(id) ON DELETE CASCADE,
 FOREIGN KEY(profession_id) REFERENCES profession_definitions(id)
) ENGINE=InnoDB;
CREATE TABLE IF NOT EXISTS currencies (
 id VARCHAR(32) PRIMARY KEY, name VARCHAR(64) NOT NULL, max_balance BIGINT UNSIGNED NOT NULL
) ENGINE=InnoDB;
CREATE TABLE IF NOT EXISTS character_wallets (
 character_id CHAR(36) NOT NULL, currency_id VARCHAR(32) NOT NULL, balance BIGINT UNSIGNED NOT NULL DEFAULT 0,
 PRIMARY KEY(character_id,currency_id), FOREIGN KEY(character_id) REFERENCES characters(id) ON DELETE CASCADE,
 FOREIGN KEY(currency_id) REFERENCES currencies(id)
) ENGINE=InnoDB;
CREATE TABLE IF NOT EXISTS currency_ledger (
 id BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY, character_id CHAR(36) NOT NULL, currency_id VARCHAR(32) NOT NULL,
 delta BIGINT NOT NULL, reason VARCHAR(96) NOT NULL, reference_id VARCHAR(96) NULL,
 created_at TIMESTAMP(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6),
 FOREIGN KEY(character_id) REFERENCES characters(id), FOREIGN KEY(currency_id) REFERENCES currencies(id),
 INDEX idx_ledger_character(character_id,created_at)
) ENGINE=InnoDB;
CREATE TABLE IF NOT EXISTS achievement_definitions (
 id VARCHAR(96) PRIMARY KEY, name VARCHAR(160) NOT NULL, points INT UNSIGNED NOT NULL DEFAULT 0,
 definition_json JSON NOT NULL
) ENGINE=InnoDB;
CREATE TABLE IF NOT EXISTS character_achievements (
 character_id CHAR(36) NOT NULL, achievement_id VARCHAR(96) NOT NULL,
 progress INT UNSIGNED NOT NULL DEFAULT 0, completed_at TIMESTAMP(6) NULL,
 PRIMARY KEY(character_id,achievement_id), FOREIGN KEY(character_id) REFERENCES characters(id) ON DELETE CASCADE,
 FOREIGN KEY(achievement_id) REFERENCES achievement_definitions(id)
) ENGINE=InnoDB;
CREATE TABLE IF NOT EXISTS dungeon_definitions (
 id VARCHAR(96) PRIMARY KEY, name VARCHAR(160) NOT NULL, region VARCHAR(64) NOT NULL,
 difficulty VARCHAR(24) NOT NULL, definition_json JSON NOT NULL
) ENGINE=InnoDB;
CREATE TABLE IF NOT EXISTS raid_definitions (
 id VARCHAR(96) PRIMARY KEY, name VARCHAR(160) NOT NULL, wing_count SMALLINT UNSIGNED NOT NULL,
 boss_count SMALLINT UNSIGNED NOT NULL, definition_json JSON NOT NULL
) ENGINE=InnoDB;
CREATE TABLE IF NOT EXISTS instances (
 id CHAR(36) PRIMARY KEY, content_id VARCHAR(96) NOT NULL, instance_type ENUM('dungeon','raid','trial') NOT NULL,
 world_id VARCHAR(64) NULL, state ENUM('forming','active','completed','failed','closed') NOT NULL DEFAULT 'forming',
 instance_json JSON NOT NULL, started_at TIMESTAMP(6) NULL, ended_at TIMESTAMP(6) NULL,
 INDEX idx_instance_state(state)
) ENGINE=InnoDB;
CREATE TABLE IF NOT EXISTS parties (
 id CHAR(36) PRIMARY KEY, leader_character_id CHAR(36) NOT NULL, party_type VARCHAR(24) NOT NULL DEFAULT 'adventure',
 created_at TIMESTAMP(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6),
 FOREIGN KEY(leader_character_id) REFERENCES characters(id)
) ENGINE=InnoDB;
CREATE TABLE IF NOT EXISTS party_members (
 party_id CHAR(36) NOT NULL, character_id CHAR(36) NOT NULL, role VARCHAR(32) NOT NULL DEFAULT 'member',
 joined_at TIMESTAMP(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6), PRIMARY KEY(party_id,character_id),
 FOREIGN KEY(party_id) REFERENCES parties(id) ON DELETE CASCADE,
 FOREIGN KEY(character_id) REFERENCES characters(id) ON DELETE CASCADE
) ENGINE=InnoDB;
CREATE TABLE IF NOT EXISTS guilds (
 id CHAR(36) PRIMARY KEY, name VARCHAR(48) NOT NULL UNIQUE, leader_character_id CHAR(36) NOT NULL,
 description VARCHAR(512) NOT NULL DEFAULT '', created_at TIMESTAMP(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6),
 FOREIGN KEY(leader_character_id) REFERENCES characters(id)
) ENGINE=InnoDB;
CREATE TABLE IF NOT EXISTS guild_members (
 guild_id CHAR(36) NOT NULL, character_id CHAR(36) NOT NULL, role VARCHAR(24) NOT NULL DEFAULT 'member',
 joined_at TIMESTAMP(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6), PRIMARY KEY(guild_id,character_id),
 FOREIGN KEY(guild_id) REFERENCES guilds(id) ON DELETE CASCADE,
 FOREIGN KEY(character_id) REFERENCES characters(id) ON DELETE CASCADE
) ENGINE=InnoDB;
CREATE TABLE IF NOT EXISTS friends (
 character_id CHAR(36) NOT NULL, friend_character_id CHAR(36) NOT NULL,
 status ENUM('pending','accepted','blocked') NOT NULL DEFAULT 'pending',
 created_at TIMESTAMP(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6),
 PRIMARY KEY(character_id,friend_character_id), FOREIGN KEY(character_id) REFERENCES characters(id) ON DELETE CASCADE,
 FOREIGN KEY(friend_character_id) REFERENCES characters(id) ON DELETE CASCADE
) ENGINE=InnoDB;
CREATE TABLE IF NOT EXISTS mail (
 id CHAR(36) PRIMARY KEY, sender_character_id CHAR(36) NULL, recipient_character_id CHAR(36) NOT NULL,
 subject VARCHAR(120) NOT NULL, body TEXT NOT NULL, attachments_json JSON NOT NULL,
 read_at TIMESTAMP(6) NULL, expires_at TIMESTAMP(6) NULL, created_at TIMESTAMP(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6),
 FOREIGN KEY(recipient_character_id) REFERENCES characters(id) ON DELETE CASCADE,
 INDEX idx_mail_recipient(recipient_character_id,created_at)
) ENGINE=InnoDB;
CREATE TABLE IF NOT EXISTS auction_listings (
 id CHAR(36) PRIMARY KEY, seller_character_id CHAR(36) NOT NULL, item_id VARCHAR(96) NOT NULL,
 quantity INT UNSIGNED NOT NULL, currency_id VARCHAR(32) NOT NULL, unit_price BIGINT UNSIGNED NOT NULL,
 state ENUM('listed','sold','cancelled','expired') NOT NULL DEFAULT 'listed',
 expires_at TIMESTAMP(6) NOT NULL, created_at TIMESTAMP(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6),
 FOREIGN KEY(seller_character_id) REFERENCES characters(id), FOREIGN KEY(item_id) REFERENCES item_definitions(id),
 FOREIGN KEY(currency_id) REFERENCES currencies(id), INDEX idx_auction_search(state,item_id,unit_price)
) ENGINE=InnoDB;
CREATE TABLE IF NOT EXISTS trades (
 id CHAR(36) PRIMARY KEY, initiator_character_id CHAR(36) NOT NULL, target_character_id CHAR(36) NOT NULL,
 state ENUM('open','accepted','cancelled','expired','completed') NOT NULL DEFAULT 'open',
 offer_json JSON NOT NULL, created_at TIMESTAMP(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6),
 FOREIGN KEY(initiator_character_id) REFERENCES characters(id), FOREIGN KEY(target_character_id) REFERENCES characters(id)
) ENGINE=InnoDB;
CREATE TABLE IF NOT EXISTS pvp_matches (
 id CHAR(36) PRIMARY KEY, mode VARCHAR(32) NOT NULL, state ENUM('queued','active','completed','cancelled') NOT NULL DEFAULT 'queued',
 result_json JSON NOT NULL, created_at TIMESTAMP(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6), ended_at TIMESTAMP(6) NULL
) ENGINE=InnoDB;
CREATE TABLE IF NOT EXISTS world_events (
 id VARCHAR(96) PRIMARY KEY, world_id VARCHAR(64) NULL, event_type VARCHAR(48) NOT NULL,
 starts_at TIMESTAMP(6) NOT NULL, ends_at TIMESTAMP(6) NOT NULL, payload_json JSON NOT NULL,
 INDEX idx_world_event_time(starts_at,ends_at)
) ENGINE=InnoDB;
CREATE TABLE IF NOT EXISTS audit_log (
 id BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY, actor_account_id CHAR(36) NULL, actor_character_id CHAR(36) NULL,
 action VARCHAR(96) NOT NULL, entity_type VARCHAR(48) NOT NULL, entity_id VARCHAR(96) NULL,
 details_json JSON NOT NULL, created_at TIMESTAMP(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6),
 INDEX idx_audit_actor(actor_account_id,created_at), INDEX idx_audit_entity(entity_type,entity_id)
) ENGINE=InnoDB;
CREATE TABLE IF NOT EXISTS scheduled_jobs (
 id BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY, job_name VARCHAR(96) NOT NULL,
 run_at TIMESTAMP(6) NOT NULL, state ENUM('queued','running','completed','failed') NOT NULL DEFAULT 'queued',
 attempts SMALLINT UNSIGNED NOT NULL DEFAULT 0, payload_json JSON NOT NULL,
 locked_at TIMESTAMP(6) NULL, completed_at TIMESTAMP(6) NULL, last_error TEXT NULL,
 INDEX idx_jobs_due(state,run_at)
) ENGINE=InnoDB;
CREATE TABLE IF NOT EXISTS character_save_snapshots (
 id BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY, character_id CHAR(36) NOT NULL,
 save_version INT UNSIGNED NOT NULL, state_json JSON NOT NULL,
 created_at TIMESTAMP(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6),
 FOREIGN KEY(character_id) REFERENCES characters(id) ON DELETE CASCADE,
 INDEX idx_snapshot_character(character_id,created_at)
) ENGINE=InnoDB;
