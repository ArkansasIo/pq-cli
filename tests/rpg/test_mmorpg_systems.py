from pqcli.rpg.abilities import AbilityDef, AbilityLoadout, AbilityState
from pqcli.rpg.character import Character
from pqcli.rpg.crafting import CraftingBook, Recipe
from pqcli.rpg.economy import Market, MarketOrder, Wallet
from pqcli.rpg.enums import ClassId
from pqcli.rpg.instances import InstanceService
from pqcli.rpg.multiplayer import Guild, MemberRole, Party
from pqcli.rpg.persistence import load_json, save_json
from pqcli.rpg.progression import Progression, TalentNode, TalentTree, xp_required
from pqcli.rpg.quests import Objective, Quest, QuestLog
from pqcli.rpg.seasons import SeasonDef, SeasonProgress, SeasonReward
from pqcli.rpg.world import Biome, World, Zone


def test_progression_awards_points_and_caps() -> None:
    progression = Progression()
    assert progression.grant_xp(xp_required(3)) == 2
    assert progression.level == 3
    assert progression.unspent_attribute_points == 10
    assert progression.unspent_talent_points == 2


def test_talent_tree_prerequisites_and_spending() -> None:
    progression = Progression(unspent_talent_points=2)
    tree = TalentTree()
    tree.add(TalentNode("root", "Root"))
    tree.add(TalentNode("branch", "Branch", prerequisites=("root",)))
    assert tree.invest("root", progression) == 1
    assert tree.invest("branch", progression) == 1
    assert progression.unspent_talent_points == 0


def test_ability_cooldown_and_loadout() -> None:
    definition = AbilityDef("slash", "Slash", ClassId.WARRIOR, resource_cost=10, cooldown=4)
    state = AbilityState("slash")
    assert state.activate(definition, 20) == 10
    state.tick(4)
    loadout = AbilityLoadout()
    loadout.equip(0, "slash")
    assert loadout.equipped[0] == "slash"


def test_quest_lifecycle() -> None:
    quest = Quest(
        "hunt", "Wolf Hunt", "Defeat two wolves",
        objectives=[Objective("wolves", "Defeat wolves", 2)],
    )
    log = QuestLog()
    assert log.accept(quest)
    assert quest.update("wolves")
    assert not quest.complete
    assert quest.update("wolves")
    assert quest.complete


def test_world_zones_and_biome() -> None:
    world = World()
    world.biomes["forest"] = Biome("forest", "Whispering Forest", 1, 20)
    world.add_zone(Zone("northwood", "Northwood", "forest", 1, 10))
    assert [z.id for z in world.zones_for_level(5)] == ["northwood"]


def test_party_and_guild_permissions() -> None:
    party = Party("leader")
    party.invite("friend")
    assert party.members == ["leader", "friend"]
    guild = Guild("g1", "Test Guild", "leader")
    guild.add_member("officer", "leader")
    guild.promote("officer", MemberRole.OFFICER, "leader")
    guild.add_member("member", "officer")
    assert "member" in guild.members


def test_crafting_recipe_requirements() -> None:
    book = CraftingBook(profession_levels={"smithing": 10})
    book.learn(Recipe(
        "iron_sword", "Iron Sword", "smithing", 5, {"iron": 3}, "sword"
    ))
    assert book.can_craft("iron_sword", {"iron": 3})
    assert not book.can_craft("iron_sword", {"iron": 2})


def test_market_and_wallet() -> None:
    market = Market()
    market.list(MarketOrder("order-1", "seller", "potion", 2, 10))
    assert market.search("potion")[0].unit_price == 10
    wallet = Wallet()
    wallet.add("gold", 50)
    assert wallet.spend("gold", 20)
    assert wallet.currencies["gold"] == 30


def test_instance_service_lifecycle() -> None:
    service = InstanceService()
    instance = service.create("crypt", "normal", ["hero"])
    instance.start()
    assert instance.state == "active"
    instance.complete()
    assert service.get(instance.instance_id).state == "completed"


def test_season_reward_claim_and_versioned_save_roundtrip(tmp_path) -> None:
    season = SeasonDef(
        "s1", "Season One", 100, 1000, 10, (SeasonReward(2, "mount"),)
    )
    progress = SeasonProgress("s1")
    progress.grant_xp(1000)
    assert progress.claim(season, "mount", 200) == "mount"
    path = tmp_path / "rpg-save.json"
    save_json(path, [Character("hero")])
    payload = load_json(path)
    assert payload["schema_version"] == 1
    assert payload["characters"][0]["name"] == "hero"
