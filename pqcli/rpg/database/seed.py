"""Starter reference records shared by local development and integration tests."""

from __future__ import annotations

from typing import Any

STARTER_RECORDS: dict[str, list[dict[str, Any]]] = {
    "worlds": [
        {
            "id": "na-01",
            "region": "north-america",
            "name": "Aelmoor - Dawn",
            "capacity": 1000,
        },
        {
            "id": "eu-01",
            "region": "europe",
            "name": "Aelmoor - Dusk",
            "capacity": 1000,
        },
        {
            "id": "jp-01",
            "region": "japan",
            "name": "Aelmoor - Moon",
            "capacity": 1000,
        },
    ],
    "currencies": [
        {"id": "gold", "name": "Gold"},
        {"id": "shards", "name": "Aether Shards"},
        {"id": "honor", "name": "Honor"},
        {"id": "guild_crest", "name": "Guild Crests"},
    ],
    "professions": [
        {"id": n.lower().replace(" ", "_"), "name": n, "type": t}
        for n, t in [
            ("Alchemy", "primary"),
            ("Blacksmithing", "primary"),
            ("Enchanting", "primary"),
            ("Engineering", "primary"),
            ("Herbalism", "gathering"),
            ("Inscription", "primary"),
            ("Jewelcrafting", "primary"),
            ("Leatherworking", "primary"),
            ("Mining", "gathering"),
            ("Skinning", "gathering"),
            ("Tailoring", "primary"),
            ("Cooking", "secondary"),
            ("Fishing", "secondary"),
            ("Archaeology", "secondary"),
        ]
    ],
    "items": [
        {
            "id": "starter_iron_sword",
            "name": "Ironbound Sword",
            "type": "weapon",
            "level": 1,
        },
        {
            "id": "starter_wood_shield",
            "name": "Wayfarer Shield",
            "type": "offhand",
            "level": 1,
        },
        {
            "id": "minor_health_potion",
            "name": "Minor Health Potion",
            "type": "consumable",
            "level": 1,
        },
        {
            "id": "aether_shard",
            "name": "Aether Shard",
            "type": "material",
            "level": 1,
        },
        {
            "id": "rough_ore",
            "name": "Rough Ore",
            "type": "material",
            "level": 1,
        },
    ],
    "skills": [
        {
            "id": "weapon_basic_strike",
            "name": "Basic Strike",
            "school": "martial",
        },
        {
            "id": "spell_arcane_bolt",
            "name": "Arcane Bolt",
            "school": "evocation",
        },
        {
            "id": "spell_healing_light",
            "name": "Healing Light",
            "school": "celestial",
        },
    ],
    "quests": [
        {
            "id": "intro_first_steps",
            "name": "First Steps",
            "category": "campaign",
        },
        {
            "id": "intro_gathering",
            "name": "A Gatherer Begins",
            "category": "profession",
        },
    ],
    "achievements": [
        {"id": "first_blood", "name": "First Blood", "points": 5},
        {
            "id": "adventurer_level_10",
            "name": "Rising Adventurer",
            "points": 10,
        },
        {
            "id": "artisan_apprentice",
            "name": "Apprentice Artisan",
            "points": 10,
        },
    ],
    "dungeons": [
        {
            "id": "dungeon_mosslight_grotto",
            "name": "Mosslight Grotto",
            "region": "Aelmoor",
        },
        {
            "id": "dungeon_embervault",
            "name": "Embervault",
            "region": "Ashen March",
        },
    ],
    "raids": [
        {
            "id": "raid_shadowbane_citadel",
            "name": "Shadowbane Citadel",
            "wings": 4,
            "bosses": 12,
        },
    ],
}
