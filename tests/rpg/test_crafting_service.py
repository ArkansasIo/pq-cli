import pytest

from pqcli.rpg.crafting import Recipe
from pqcli.rpg.crafting_service import CraftingService
from pqcli.rpg.items import Inventory
from pqcli.rpg.professions import MasterworkState, ProfessionBook, ProfessionId, TemperingRecipe, TemperingCategory


def test_craft_consumes_materials_and_adds_output():
    inventory = Inventory()
    inventory.add("ore", 5)
    book = ProfessionBook()
    progress = book.learn_profession(ProfessionId.BLACKSMITHING)
    recipe = Recipe("iron-sword", "Iron Sword", "blacksmithing", 1, {"ore": 3}, "iron-sword", 1)
    crafting = CraftingService(inventory, book)
    crafting.crafting_book.learn(recipe)
    progress.learn("iron-sword")
    assert crafting.craft("iron-sword") == ("iron-sword", 1)
    assert inventory.count("ore") == 2
    assert inventory.count("iron-sword") == 1


def test_craft_rolls_back_materials_when_inventory_is_full():
    inventory = Inventory(capacity=1)
    inventory.add("ore", 5, stack_size=5)
    book = ProfessionBook()
    progress = book.learn_profession(ProfessionId.BLACKSMITHING)
    recipe = Recipe("iron-sword", "Iron Sword", "blacksmithing", 1, {"ore": 3}, "iron-sword")
    service = CraftingService(inventory, book)
    service.crafting_book.learn(recipe)
    progress.learn(recipe.id)
    with pytest.raises(ValueError, match="Inventory is full"):
        service.craft(recipe.id)
    assert inventory.count("ore") == 5
    assert inventory.count("iron-sword") == 0


def test_masterwork_service_deducts_inventory_and_commits_state():
    inventory = Inventory()
    inventory.add("masterwork-core", 4)
    book = ProfessionBook()
    service = CraftingService(inventory, book)
    service.gear["relic"] = __import__("pqcli.rpg.crafting_service", fromlist=["GearUpgradeRecord"]).GearUpgradeRecord(
        masterworking=MasterworkState(base_affixes={"attack": 100.0})
    )
    assert service.masterwork("relic") == {"attack": 5.0}
    assert inventory.count("masterwork-core") == 3
    assert service.gear["relic"].masterworking.rank == 1
