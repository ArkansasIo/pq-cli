"""Floor objectives, hazards and rotating events for the floating fortress."""
from __future__ import annotations
from dataclasses import dataclass
from enum import Enum

class HazardKind(str, Enum):
    FIRE = "fire"
    FROST = "frost"
    ARCANE = "arcane"
    POISON = "poison"
    VOID = "void"
    WIND = "wind"

@dataclass(frozen=True)
class FloorObjective:
    id: str
    name: str
    description: str
    required_count: int
    reward_tokens: int

@dataclass(frozen=True)
class FloorHazard:
    id: str
    name: str
    kind: HazardKind
    intensity: int
    counterplay: str

@dataclass(frozen=True)
class FortressEvent:
    id: str
    name: str
    floor_min: int
    floor_max: int
    duration_minutes: int
    objective: FloorObjective
    hazard: FloorHazard

OBJECTIVE_CATALOG = (
    FloorObjective("seal_rifts", "Seal the Rift Anchors", "Close unstable gates before reinforcements arrive.", 3, 25),
    FloorObjective("rescue_scouts", "Rescue the Lost Scouts", "Find and escort stranded expedition members.", 4, 20),
    FloorObjective("disable_obelisks", "Silence the Obelisks", "Disable hostile warding structures.", 5, 30),
    FloorObjective("hunt_elites", "Hunt the Elite Wardens", "Defeat marked elite enemies in the region.", 3, 35),
    FloorObjective("recover_relics", "Recover the Lost Relics", "Locate relic fragments hidden across the floor.", 6, 25),
    FloorObjective("escort_caravan", "Escort the Supply Caravan", "Protect the expedition convoy through hostile ground.", 1, 30),
)
HAZARD_CATALOG = (
    FloorHazard("cinderfall", "Cinderfall", HazardKind.FIRE, 2, "Fire resistance and movement between eruptions."),
    FloorHazard("rime_bloom", "Rime Bloom", HazardKind.FROST, 2, "Frost resistance and clearing frozen ground."),
    FloorHazard("aether_surge", "Aether Surge", HazardKind.ARCANE, 3, "Interrupt the focus crystal to stop pulses."),
    FloorHazard("venom_mist", "Venom Mist", HazardKind.POISON, 2, "Antidotes and safe-air pockets."),
    FloorHazard("null_tide", "Null Tide", HazardKind.VOID, 3, "Break void pylons before the tide peaks."),
    FloorHazard("sky_pressure", "Sky Pressure", HazardKind.WIND, 1, "Use cover and anchor points."),
)
FORTRESS_EVENTS = tuple(
    FortressEvent(
        f"fortress_event_{index + 1:02d}",
        f"{OBJECTIVE_CATALOG[index % len(OBJECTIVE_CATALOG)].name}: "
        f"{HAZARD_CATALOG[index % len(HAZARD_CATALOG)].name}",
        1 + index * 10,
        10 + index * 10,
        20 + (index % 3) * 10,
        OBJECTIVE_CATALOG[index % len(OBJECTIVE_CATALOG)],
        HAZARD_CATALOG[index % len(HAZARD_CATALOG)],
    )
    for index in range(10)
)

@dataclass
class ObjectiveProgress:
    objective_id: str
    count: int = 0
    completed: bool = False

    def advance(self, amount: int, required: int) -> bool:
        if amount < 0:
            raise ValueError("objective progress cannot decrease")
        if required < 1:
            raise ValueError("required objective count must be positive")
        self.count = min(required, self.count + amount)
        was_complete = self.completed
        self.completed = self.count >= required
        return self.completed and not was_complete

def event_for_floor(floor: int) -> FortressEvent:
    if floor < 1 or floor > 100:
        raise ValueError("floor must be between 1 and 100")
    return FORTRESS_EVENTS[min((floor - 1) // 10, len(FORTRESS_EVENTS) - 1)]
