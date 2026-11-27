from pqcli.rpg.abilities import AbilityDef, AbilityLoadout, AbilityKind, AbilityState
from pqcli.rpg.crafting import Profession, Recipe
from pqcli.rpg.economy import Wallet, Vendor, VendorOffer
from pqcli.rpg.enums import ClassId
from pqcli.rpg.instances import Difficulty, InstanceDef, InstanceKind, InstanceRun
from pqcli.rpg.multiplayer import Guild, MemberRole, Party
from pqcli.rpg.persistence import DomainSnapshot
from pqcli.rpg.progression import Progression, TalentNode, TalentTree, xp_required
from pqcli.rpg.quests import ObjectiveKind, QuestDef, QuestObjective, QuestProgress
from pqcli.rpg.world import WorldLocation, WorldMap, WorldRegion


def test_progression_awards_points_and_caps() -> None:
    p = Progression()
    assert p.grant_xp(xp_required(3)) == 2
    assert p.level == 3
    assert p.unspent_attribute_points == 10
    assert p.unspent_talent_points == 2


def test_talent_prerequisite_and_point_spend() -> None:
    p = Progression(level=10, unspent_talent_points=2)
    tree = TalentTree({"root": TalentNode("root", "Root"), "branch": TalentNode("branch", "Branch", prerequisites=("root",))})
    tree.invest("root", p)
    tree.invest("branch", p)
    assert tree.ranks == {"root": 1, "branch": 1}


def test_ability_cooldown_and_loadout() -> None:
    definition = AbilityDef("slash", "Slash", ClassId.WARRIOR, AbilityKind.ACTIVE, resource_cost=10, cooldown=4)
    state = AbilityState("slash")
    assert state.activate(definition, 20) == 10
    state.tick(4)
    loadout = AbilityLoadout()
    loadout.equip(0, "slash")
    assert loadout.equipped[0] == "slash"


def test_quest_objective_claim_and_reset() -> None:
    quest = QuestDef("hunt", "Hunt", "Defeat two wolves", (QuestObjective("wolves", ObjectiveKind.KILL, "wolf", 2),), repeatable=True)
    progress = QuestProgress(quest)
    progress.record(ObjectiveKind.KILL, "wolf")
    assert not progress.completed
    progress.record(ObjectiveKind.KILL, "wolf")
    assert progress.claim().xp == 0
    progress.reset()
    assert not progress.completed


def test_world_map_validates_and_discovers() -> None:
    loc = WorldLocation("crypt", "Old Crypt", "north", "crypt", 5)
    region = WorldRegion("north", "Northreach", 1, 20, ("crypt",))
    world = WorldMap({"north": region}, {"crypt": loc})
    world.validate()
    assert world.discover("crypt") == loc


def test_party_and_guild_permissions() -> None:
    party = Party("leader")
    party.invite("friend")
    assert len(party.members) == 2
    guild = Guild("g1", "Test Guild", "leader")
    guild.add_member("officer", "leader")
    guild.promote("officer", MemberRole.OFFICER, "leader")
    guild.add_member("member", "officer")
    assert "member" in guild.members


def test_crafting_consumes_materials() -> None:
    profession = Profession("smithing", skill=10)
    recipe = Recipe("iron_sword", "Iron Sword", "smithing", {"iron": 3}, "sword")
    materials = {"iron": 3}
    assert profession.craft(recipe, materials) == ("sword", 1)
    assert materials["iron"] == 0


def test_wallet_vendor_transaction() -> None:
    wallet = Wallet({"gold": 50})
    vendor = Vendor("blacksmith", {"potion": VendorOffer("potion", 10)})
    assert vendor.buy("potion", wallet) == "potion"
    assert wallet.balance() == 40


def test_instance_completion_and_snapshot_roundtrip() -> None:
    definition = InstanceDef("crypt", "Crypt", InstanceKind.DUNGEON, 1, boss_ids=("warden",))
    run = InstanceRun(definition, Difficulty.NORMAL)
    run.join("hero", 1)
    assert run.defeat_boss("warden")
    snapshot = DomainSnapshot(1, "hero", {"level": 10})
    assert DomainSnapshot.from_json(snapshot.to_json()) == snapshot
