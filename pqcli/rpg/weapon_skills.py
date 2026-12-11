"""Weapon mastery and active technique framework for the fortress campaign."""
from __future__ import annotations
from dataclasses import dataclass, field

@dataclass(frozen=True)
class WeaponTechnique:
    id: str
    name: str
    weapon_class: str
    mastery_required: int
    stamina_cost: int
    cooldown_turns: int
    power_coefficient: float
    description: str

TECHNIQUE_CATALOG = (
    WeaponTechnique("longsword_rising_arc", "Rising Arc", "longsword", 1, 12, 2, 1.35, "A measured rising cut."),
    WeaponTechnique("longsword_guard_break", "Guard Break", "longsword", 15, 20, 4, 1.8, "A heavy strike that pressures guarding foes."),
    WeaponTechnique("longsword_oath_counter", "Oath Counter", "longsword", 35, 18, 5, 2.1, "A counterattack after a successful guard."),
    WeaponTechnique("longsword_sunbreak", "Sunbreak", "longsword", 60, 25, 5, 2.35, "A sweeping finisher that rewards precise timing."),
    WeaponTechnique("longsword_finale", "Dawn Finale", "longsword", 80, 35, 7, 3.0, "A mastery capstone strike."),
    WeaponTechnique("rapier_threading_thrust", "Threading Thrust", "rapier", 1, 10, 1, 1.2, "A quick precision thrust."),
    WeaponTechnique("rapier_silver_riposte", "Silver Riposte", "rapier", 20, 16, 3, 1.75, "A precise response to an enemy opening."),
    WeaponTechnique("katana_moon_draw", "Moon Draw", "katana", 1, 14, 2, 1.5, "A fast draw-cut."),
    WeaponTechnique("katana_storm_sequence", "Storm Sequence", "katana", 40, 28, 5, 2.4, "A chained series of advancing cuts."),
    WeaponTechnique("greatsword_quake_splitter", "Quake Splitter", "greatsword", 1, 22, 3, 1.9, "A deliberate two-handed blow."),
    WeaponTechnique("greatsword_worldroot_fall", "Worldroot Fall", "greatsword", 45, 32, 6, 2.8, "A crushing overhead attack."),
    WeaponTechnique("dagger_shadowstep", "Shadowstep", "dagger", 1, 9, 2, 1.1, "A repositioning strike."),
    WeaponTechnique("spear_phalanx_drive", "Phalanx Drive", "spear", 1, 15, 2, 1.55, "A forward-driving reach attack."),
    WeaponTechnique("bow_pinpoint_volley", "Pinpoint Volley", "bow", 1, 13, 2, 1.45, "A focused ranged volley."),
)
TECHNIQUE_BY_ID = {item.id: item for item in TECHNIQUE_CATALOG}

@dataclass
class WeaponLoadout:
    weapon_class: str
    mastery: int = 1
    stamina: int = 100
    cooldowns: dict[str, int] = field(default_factory=dict)
    equipped_techniques: list[str] = field(default_factory=list)
    max_equipped: int = 4

    def __post_init__(self) -> None:
        if not self.weapon_class.strip():
            raise ValueError("weapon class is required")
        if not 1 <= self.mastery <= 100:
            raise ValueError("mastery must be between 1 and 100")
        if not 0 <= self.stamina <= 100:
            raise ValueError("stamina must be between 0 and 100")
        if self.max_equipped < 1:
            raise ValueError("loadout capacity must be positive")

    def equip(self, technique_id: str) -> None:
        technique = TECHNIQUE_BY_ID.get(technique_id)
        if technique is None:
            raise ValueError("unknown weapon technique")
        if technique.weapon_class != self.weapon_class:
            raise ValueError("technique does not match the equipped weapon")
        if self.mastery < technique.mastery_required:
            raise ValueError("weapon mastery requirement not met")
        if technique_id not in self.equipped_techniques:
            if len(self.equipped_techniques) >= self.max_equipped:
                raise ValueError("weapon technique loadout is full")
            self.equipped_techniques.append(technique_id)

    def use(self, technique_id: str) -> float:
        technique = TECHNIQUE_BY_ID.get(technique_id)
        if technique is None or technique_id not in self.equipped_techniques:
            raise ValueError("technique is not equipped")
        if self.mastery < technique.mastery_required:
            raise ValueError("weapon mastery requirement not met")
        if self.cooldowns.get(technique_id, 0) > 0:
            raise ValueError("technique is on cooldown")
        if self.stamina < technique.stamina_cost:
            raise ValueError("not enough stamina")
        self.stamina -= technique.stamina_cost
        self.cooldowns[technique_id] = technique.cooldown_turns
        return technique.power_coefficient

    def advance_turn(self) -> None:
        self.cooldowns = {key: turns - 1 for key, turns in self.cooldowns.items() if turns > 1}

    def recover_stamina(self, amount: int) -> int:
        if amount < 0:
            raise ValueError("stamina recovery cannot be negative")
        before = self.stamina
        self.stamina = min(100, self.stamina + amount)
        return self.stamina - before

def techniques_for_weapon(weapon_class: str, mastery: int = 100) -> tuple[WeaponTechnique, ...]:
    if mastery < 1 or mastery > 100:
        raise ValueError("mastery must be between 1 and 100")
    return tuple(item for item in TECHNIQUE_CATALOG if item.weapon_class == weapon_class and item.mastery_required <= mastery)
