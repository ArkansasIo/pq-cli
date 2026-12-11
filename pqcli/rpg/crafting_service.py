"""Inventory-backed crafting and equipment upgrade service.

The service is a local domain adapter. Online deployments should wrap each
operation in a database transaction and perform authorization server-side.
"""
from __future__ import annotations

from dataclasses import dataclass, field

from .crafting import CraftingBook
from .items import Inventory
from .professions import (
    MasterworkState,
    ProfessionBook,
    ProfessionId,
    TemperedAffix,
    TemperingRecipe,
    TemperingState,
)


@dataclass
class GearUpgradeRecord:
    tempering: TemperingState = field(default_factory=TemperingState)
    masterworking: MasterworkState = field(default_factory=MasterworkState)


class CraftingService:
    def __init__(
        self,
        inventory: Inventory,
        professions: ProfessionBook,
        crafting_book: CraftingBook | None = None,
    ) -> None:
        self.inventory = inventory
        self.professions = professions
        self.crafting_book = crafting_book or CraftingBook()
        self.gear: dict[str, GearUpgradeRecord] = {}

    def register_item(self, item_id: str, base_affixes: dict[str, float]) -> GearUpgradeRecord:
        if not item_id:
            raise ValueError("item_id cannot be empty")
        if item_id in self.gear:
            raise ValueError("Item already has an upgrade record")
        record = GearUpgradeRecord(
            masterworking=MasterworkState(base_affixes=dict(base_affixes))
        )
        self.gear[item_id] = record
        return record

    def craft(self, recipe_id: str) -> tuple[str, int]:
        recipe = self.crafting_book.recipes.get(recipe_id)
        if recipe is None:
            raise KeyError(recipe_id)
        progress = self.professions.get(ProfessionId(recipe.profession))
        if progress is None or progress.skill < recipe.level:
            raise ValueError("Required profession is not learned or skill is too low")
        if recipe_id not in progress.learned_recipes:
            raise ValueError("Recipe has not been learned")
        if any(self.inventory.count(item) < qty for item, qty in recipe.ingredients.items()):
            raise ValueError("Insufficient crafting materials")

        snapshot = [(stack.item_id, stack.quantity) for stack in self.inventory.stacks]
        try:
            for item, qty in recipe.ingredients.items():
                if not self.inventory.remove(item, qty):
                    raise ValueError("Crafting material transaction failed")
            overflow = self.inventory.add(recipe.output_item, recipe.output_quantity)
            if overflow:
                raise ValueError("Inventory is full")
        except Exception:
            self.inventory.stacks.clear()
            from .items import InventoryStack
            self.inventory.stacks.extend(InventoryStack(item, qty) for item, qty in snapshot)
            raise
        progress.gain_experience(max(1, recipe.level * 10))
        return recipe.output_item, recipe.output_quantity

    def temper(
        self,
        item_id: str,
        recipe: TemperingRecipe,
        *,
        slot: str,
        profession_id: ProfessionId,
        roll: float = 0.5,
    ) -> TemperedAffix:
        progress = self.professions.get(profession_id)
        if progress is None:
            raise ValueError("Required profession is not learned")
        record = self.gear.setdefault(item_id, GearUpgradeRecord())
        material_snapshot = [(stack.item_id, stack.quantity) for stack in self.inventory.stacks]
        state = TemperingState(
            max_slots=record.tempering.max_slots,
            max_attempts=record.tempering.max_attempts,
            attempts_used=record.tempering.attempts_used,
            affixes=list(record.tempering.affixes),
            locked=record.tempering.locked,
        )
        try:
            available = {material: self.inventory.count(material) for material in recipe.material_cost}
            affix = state.temper(
                recipe, slot=slot, profession_skill=progress.skill,
                materials=available, roll=roll,
            )
            for material, required in recipe.material_cost.items():
                if not self.inventory.remove(material, required):
                    raise ValueError("Tempering material transaction failed")
            record.tempering = state
            return affix
        except Exception:
            from .items import InventoryStack
            self.inventory.stacks.clear()
            self.inventory.stacks.extend(InventoryStack(item, qty) for item, qty in material_snapshot)
            raise

    def masterwork(self, item_id: str, *, critical_affix: str | None = None, material_cost: int = 1) -> dict[str, float]:
        record = self.gear.get(item_id)
        if record is None:
            raise ValueError("Item has no upgrade record")
        if self.inventory.count("masterwork-core") < material_cost:
            raise ValueError("Insufficient masterworking materials")
        # Validate against a copy first so failed upgrades cannot mutate item state.
        state = MasterworkState(
            rank=record.masterworking.rank,
            max_rank=record.masterworking.max_rank,
            base_affixes=dict(record.masterworking.base_affixes),
            bonuses=dict(record.masterworking.bonuses),
            critical_affix=record.masterworking.critical_affix,
        )
        available = {"masterwork-core": self.inventory.count("masterwork-core")}
        applied = state.upgrade(available, material_cost=material_cost, critical_affix=critical_affix)
        if not self.inventory.remove("masterwork-core", material_cost):
            raise ValueError("Masterworking material transaction failed")
        record.masterworking = state
        return applied
