"""Profession, tempering and masterworking systems for Auto Battle."""
from __future__ import annotations

from dataclasses import dataclass, field
from .compat import StrEnum


class ProfessionType(StrEnum):
    GATHERING = "gathering"
    CRAFTING = "crafting"
    SECONDARY = "secondary"


class ProfessionId(StrEnum):
    ALCHEMY = "alchemy"
    BLACKSMITHING = "blacksmithing"
    ENCHANTING = "enchanting"
    ENGINEERING = "engineering"
    HERBALISM = "herbalism"
    INSCRIPTION = "inscription"
    JEWELCRAFTING = "jewelcrafting"
    LEATHERWORKING = "leatherworking"
    MINING = "mining"
    SKINNING = "skinning"
    TAILORING = "tailoring"
    COOKING = "cooking"
    FISHING = "fishing"
    ARCHAEOLOGY = "archaeology"


@dataclass(frozen=True)
class ProfessionDef:
    id: ProfessionId
    name: str
    kind: ProfessionType
    description: str
    specializations: tuple[str, ...]
    primary: bool = True
    gathers: tuple[str, ...] = ()
    produces: tuple[str, ...] = ()


PROFESSION_CATALOG: tuple[ProfessionDef, ...] = (
    ProfessionDef(ProfessionId.ALCHEMY, "Alchemy", ProfessionType.CRAFTING, "Brew potions, elixirs, flasks, transmutations and combat consumables.", ("Potion Mastery", "Elixir Science", "Transmutation", "Phial Research"), produces=("potions", "elixirs", "flasks", "transmuted materials")),
    ProfessionDef(ProfessionId.BLACKSMITHING, "Blacksmithing", ProfessionType.CRAFTING, "Forge weapons, plate armor, shields, keys and upgrade components.", ("Weapon Smithing", "Armorsmithing", "Weaponsmithing", "Specialty Forging"), produces=("weapons", "plate armor", "shields", "forge components")),
    ProfessionDef(ProfessionId.ENCHANTING, "Enchanting", ProfessionType.CRAFTING, "Disenchant gear and imbue equipment with persistent magical bonuses.", ("Weapon Enchanting", "Armor Enchanting", "Elemental Infusion", "Runic Binding"), produces=("enchants", "illusions", "runes")),
    ProfessionDef(ProfessionId.ENGINEERING, "Engineering", ProfessionType.CRAFTING, "Build devices, gadgets, explosives, repair tools and mechanical companions.", ("Mechanical Systems", "Explosives", "Gadgets", "Automation"), produces=("gadgets", "devices", "repair kits", "companions")),
    ProfessionDef(ProfessionId.HERBALISM, "Herbalism", ProfessionType.GATHERING, "Harvest herbs, flowers, roots and rare reagents from the wild.", ("Botany", "Bountiful Harvests", "Wildcrafting"), gathers=("herbs", "flowers", "roots", "rare reagents")),
    ProfessionDef(ProfessionId.INSCRIPTION, "Inscription", ProfessionType.CRAFTING, "Create glyphs, contracts, scrolls, missives, maps and runic codices.", ("Glyphcraft", "Runescribing", "Contracts", "Codex Lore"), produces=("glyphs", "scrolls", "missives", "maps")),
    ProfessionDef(ProfessionId.JEWELCRAFTING, "Jewelcrafting", ProfessionType.CRAFTING, "Cut gems and craft rings, amulets, prisms and gem settings.", ("Gem Cutting", "Lapidary", "Jewelry Design", "Prismatic Setting"), produces=("gems", "rings", "amulets", "settings")),
    ProfessionDef(ProfessionId.LEATHERWORKING, "Leatherworking", ProfessionType.CRAFTING, "Turn hides and scales into leather armor, mail armor, kits and drums.", ("Leather Armor", "Mail Armor", "Scaleworking", "Armor Kits"), produces=("leather armor", "mail armor", "armor kits")),
    ProfessionDef(ProfessionId.MINING, "Mining", ProfessionType.GATHERING, "Extract ore, stone, crystals and elemental minerals from deposits.", ("Prospecting", "Smelting", "Deep Mining"), gathers=("ore", "stone", "crystals", "elemental minerals")),
    ProfessionDef(ProfessionId.SKINNING, "Skinning", ProfessionType.GATHERING, "Harvest hides, scales, bones and rare creature components.", ("Hideworking", "Scale Harvesting", "Trophy Harvesting"), gathers=("hides", "scales", "bones", "trophies")),
    ProfessionDef(ProfessionId.TAILORING, "Tailoring", ProfessionType.CRAFTING, "Craft cloth armor, bags, banners, spellthreads and garments.", ("Cloth Armor", "Spellweaving", "Bags and Utility", "Textile Mastery"), produces=("cloth armor", "bags", "banners", "spellthreads")),
    ProfessionDef(ProfessionId.COOKING, "Cooking", ProfessionType.SECONDARY, "Prepare meals, feasts and long-duration combat food.", ("Wayfarer Cuisine", "Feastcraft", "Field Rations"), primary=False, produces=("meals", "feasts", "rations")),
    ProfessionDef(ProfessionId.FISHING, "Fishing", ProfessionType.SECONDARY, "Catch fish, aquatic reagents, treasures and rare water creatures.", ("Angling", "Deepwater Fishing", "Treasure Fishing"), primary=False, gathers=("fish", "aquatic reagents", "treasures")),
    ProfessionDef(ProfessionId.ARCHAEOLOGY, "Archaeology", ProfessionType.SECONDARY, "Survey ruins and reconstruct relics, lore fragments and ancient artifacts.", ("Surveying", "Relic Restoration", "Ancient Languages"), primary=False, gathers=("artifacts", "lore fragments", "relic fragments")),
)

PROFESSION_BY_ID = {p.id: p for p in PROFESSION_CATALOG}
PRIMARY_PROFESSIONS = tuple(p for p in PROFESSION_CATALOG if p.primary)
SECONDARY_PROFESSIONS = tuple(p for p in PROFESSION_CATALOG if not p.primary)


@dataclass
class ProfessionProgress:
    profession_id: ProfessionId
    skill: int = 1
    experience: int = 0
    specialization_points: int = 0
    learned_recipes: set[str] = field(default_factory=set)

    def gain_experience(self, amount: int) -> int:
        if amount <= 0 or self.skill >= 100:
            return 0
        self.experience += amount
        gained = 0
        while self.skill < 100:
            required = self.skill * 100
            if self.experience < required:
                break
            self.experience -= required
            self.skill += 1
            gained += 1
            if self.skill % 10 == 0:
                self.specialization_points += 1
        if self.skill == 100:
            self.experience = 0
        return gained

    def learn(self, recipe_id: str) -> None:
        self.learned_recipes.add(recipe_id)


@dataclass
class ProfessionBook:
    professions: dict[ProfessionId, ProfessionProgress] = field(default_factory=dict)
    max_primary_professions: int = 2

    def learn_profession(self, profession_id: ProfessionId) -> ProfessionProgress:
        definition = PROFESSION_BY_ID[profession_id]
        if profession_id not in self.professions and definition.primary:
            count = sum(PROFESSION_BY_ID[key].primary for key in self.professions)
            if count >= self.max_primary_professions:
                raise ValueError("Primary profession limit reached")
        progress = self.professions.setdefault(profession_id, ProfessionProgress(profession_id))
        return progress

    def get(self, profession_id: ProfessionId) -> ProfessionProgress | None:
        return self.professions.get(profession_id)


class TemperingCategory(StrEnum):
    OFFENSE = "offense"
    DEFENSE = "defense"
    UTILITY = "utility"
    ELEMENTAL = "elemental"
    RESOURCE = "resource"


@dataclass(frozen=True)
class TemperingRecipe:
    id: str
    name: str
    category: TemperingCategory
    eligible_slots: tuple[str, ...]
    affix_id: str
    affix_name: str
    min_value: float
    max_value: float
    material_cost: dict[str, int]
    unlock_skill: int = 1


TEMPERING_RECIPES: tuple[TemperingRecipe, ...] = (
    TemperingRecipe("keen-edge", "Keen Edge", TemperingCategory.OFFENSE, ("weapon",), "weapon_damage_pct", "Weapon Damage", 3, 8, {"tempering-salts": 4, "refined-ore": 2}),
    TemperingRecipe("executioners-force", "Executioner's Force", TemperingCategory.OFFENSE, ("weapon",), "elite_damage_pct", "Damage to Elites", 4, 10, {"tempering-salts": 5, "arcane-dust": 2}),
    TemperingRecipe("unyielding-guard", "Unyielding Guard", TemperingCategory.DEFENSE, ("head", "chest", "legs", "hands", "feet", "shield"), "damage_reduction_pct", "Damage Reduction", 2, 6, {"tempering-salts": 4, "refined-ore": 2}),
    TemperingRecipe("vital-thread", "Vital Thread", TemperingCategory.DEFENSE, ("head", "chest", "legs", "hands", "feet"), "maximum_health_pct", "Maximum Health", 3, 9, {"tempering-salts": 3, "woven-thread": 3}),
    TemperingRecipe("swiftstep", "Swiftstep", TemperingCategory.UTILITY, ("boots", "feet", "amulet"), "movement_speed_pct", "Movement Speed", 2, 7, {"tempering-salts": 3, "wind-crystal": 1}),
    TemperingRecipe("resource-reservoir", "Resource Reservoir", TemperingCategory.RESOURCE, ("head", "chest", "amulet", "ring"), "resource_generation_pct", "Resource Generation", 3, 8, {"tempering-salts": 3, "arcane-dust": 2}),
    TemperingRecipe("storm-channel", "Storm Channel", TemperingCategory.ELEMENTAL, ("weapon", "amulet", "ring"), "elemental_damage_pct", "Elemental Damage", 4, 10, {"tempering-salts": 5, "storm-shard": 2}),
    TemperingRecipe("critical-focus", "Critical Focus", TemperingCategory.OFFENSE, ("weapon", "gloves", "ring"), "critical_chance_pct", "Critical Chance", 1, 4, {"tempering-salts": 4, "precision-core": 1}),
    TemperingRecipe("fortified-resistance", "Fortified Resistance", TemperingCategory.DEFENSE, ("head", "chest", "legs", "amulet", "ring"), "all_resistance_pct", "All Resistance", 2, 6, {"tempering-salts": 4, "ward-stone": 2}),
    TemperingRecipe("arcane-celerity", "Arcane Celerity", TemperingCategory.UTILITY, ("weapon", "gloves", "amulet"), "cooldown_reduction_pct", "Cooldown Reduction", 1, 4, {"tempering-salts": 5, "arcane-dust": 3}),
)


@dataclass(frozen=True)
class TemperedAffix:
    recipe_id: str
    affix_id: str
    name: str
    value: float


@dataclass
class TemperingState:
    max_slots: int = 2
    max_attempts: int = 5
    attempts_used: int = 0
    affixes: list[TemperedAffix] = field(default_factory=list)
    locked: bool = False

    @property
    def attempts_remaining(self) -> int:
        return max(0, self.max_attempts - self.attempts_used)

    def temper(self, recipe: TemperingRecipe, *, slot: str, profession_skill: int,
               materials: dict[str, int], roll: float = 0.5) -> TemperedAffix:
        if self.locked:
            raise ValueError("Tempering state is locked")
        if self.attempts_remaining <= 0:
            raise ValueError("No tempering attempts remaining")
        if len(self.affixes) >= self.max_slots:
            raise ValueError("No tempering slots remaining")
        if slot not in recipe.eligible_slots:
            raise ValueError("Tempering recipe is not valid for this equipment slot")
        if profession_skill < recipe.unlock_skill:
            raise ValueError("Profession skill too low")
        if not 0 <= roll <= 1:
            raise ValueError("roll must be between 0 and 1")
        if any(existing.affix_id == recipe.affix_id for existing in self.affixes):
            raise ValueError("This tempering affix is already applied")
        if any(materials.get(item, 0) < qty for item, qty in recipe.material_cost.items()):
            raise ValueError("Insufficient tempering materials")
        for item, qty in recipe.material_cost.items():
            materials[item] -= qty
        value = recipe.min_value + (recipe.max_value - recipe.min_value) * roll
        affix = TemperedAffix(recipe.id, recipe.affix_id, recipe.affix_name, round(value, 2))
        self.attempts_used += 1
        self.affixes.append(affix)
        return affix


@dataclass
class MasterworkState:
    rank: int = 0
    max_rank: int = 12
    base_affixes: dict[str, float] = field(default_factory=dict)
    bonuses: dict[str, float] = field(default_factory=dict)
    critical_affix: str | None = None

    @property
    def complete(self) -> bool:
        return self.rank >= self.max_rank

    def upgrade(self, materials: dict[str, int], *, material_cost: int = 1,
                critical_affix: str | None = None) -> dict[str, float]:
        if self.complete:
            raise ValueError("Masterwork rank cap reached")
        if material_cost <= 0:
            raise ValueError("material_cost must be positive")
        if materials.get("masterwork-core", 0) < material_cost:
            raise ValueError("Insufficient masterworking materials")
        if not self.base_affixes:
            raise ValueError("Item has no masterworkable affixes")
        next_rank = self.rank + 1
        is_critical_rank = next_rank in (4, 8, 12)
        if is_critical_rank and critical_affix is None:
            raise ValueError("Select an affix for the critical masterwork upgrade")
        if not is_critical_rank and critical_affix is not None:
            raise ValueError("Critical affix selection is only valid at ranks 4, 8 and 12")
        if critical_affix is not None and critical_affix not in self.base_affixes:
            raise ValueError("Critical affix is not present on this item")
        if any(value < 0 for value in self.base_affixes.values()):
            raise ValueError("Masterwork base affixes cannot be negative")
        materials["masterwork-core"] -= material_cost
        self.rank = next_rank
        multiplier = 1.25 if is_critical_rank else 0.05
        targets = self.base_affixes
        if is_critical_rank:
            self.critical_affix = critical_affix
            targets = {critical_affix: self.base_affixes[critical_affix]}
        applied: dict[str, float] = {}
        for affix_id, base_value in targets.items():
            bonus = base_value * multiplier
            self.bonuses[affix_id] = self.bonuses.get(affix_id, 0.0) + bonus
            applied[affix_id] = bonus
        return applied


def profession_summary() -> dict[str, int]:
    return {
        "total": len(PROFESSION_CATALOG),
        "primary": len(PRIMARY_PROFESSIONS),
        "secondary": len(SECONDARY_PROFESSIONS),
        "crafting": sum(p.kind == ProfessionType.CRAFTING for p in PROFESSION_CATALOG),
        "gathering": sum(p.kind == ProfessionType.GATHERING for p in PROFESSION_CATALOG),
    }
