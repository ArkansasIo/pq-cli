# Auto Battle UML Diagrams

These diagrams describe current product boundaries and intended flows. Planned backend components are marked as planned; diagrams do not imply that online services are deployed.

## 1. System component diagram

```mermaid
flowchart TB
  Player([Player])
  subgraph Clients[Player-facing clients]
    Terminal[Python terminal app - pqcli]
    Browser[Browser game - GitHub Pages]
    GUI[Browser GUI - PQGUI]
  end
  subgraph Domain[RPG domain layer]
    Character[Character and progression]
    Combat[Combat and effects]
    Items[Items and equipment]
    World[World, quests and activities]
    Bestiary[Creatures and bosses]
    Social[Social and economy models]
  end
  Local[Local persistence - terminal roster / browser storage]
  API[Authoritative online API - planned]
  DB[(Shared database - planned)]
  Player --> Terminal
  Player --> Browser
  Browser --> GUI
  Terminal --> Character
  GUI --> Character
  GUI --> Combat
  GUI --> Items
  GUI --> World
  Character --> Local
  Browser --> Local
  Combat --> Bestiary
  World --> Bestiary
  API --> Domain
  API --> DB
  GUI -. authenticated requests when deployed .-> API
```

## 2. Character progression class diagram

```mermaid
classDiagram
  class Character {
    +string id
    +string name
    +int level
    +int experience
    +Attributes attributes
    +ResourcePool resources
    +EquipmentLoadout equipment
    +ProgressionState progression
  }
  class Attributes {
    +int strength
    +int dexterity
    +int constitution
    +int intelligence
    +int wisdom
    +int vitality
  }
  class ResourcePool {
    +int current
    +int maximum
    +restore(amount)
    +spend(amount)
  }
  class ProgressionState {
    +string classId
    +string subclassId
    +int talentPoints
    +list skills
    +unlock(id)
  }
  class EquipmentLoadout {
    +list slots
    +equip(itemId, slot)
    +unequip(slot)
    +calculateBonuses()
  }
  Character *-- Attributes
  Character *-- ResourcePool
  Character *-- ProgressionState
  Character *-- EquipmentLoadout
```

## 3. Autobattle encounter sequence

```mermaid
sequenceDiagram
  actor Player
  participant UI as Auto Battle UI
  participant Engine as Combat Resolver
  participant Enemy as Encounter Target
  participant Rewards as Reward Handler
  Player->>UI: Start or resume autobattle
  UI->>Engine: Submit player intent and local state
  Engine->>Enemy: Select action and resolve response
  Enemy-->>Engine: Target state and effects
  Engine-->>UI: Combat result, log and updated state
  alt Encounter won
    Engine->>Rewards: Validate local reward definition
    Rewards-->>UI: XP, currency and item result
  else Player defeated or retreats
    Engine-->>UI: Defeat or retreat result
  end
  UI-->>Player: Render outcome and next action
```

## 4. Boss encounter state machine

```mermaid
stateDiagram-v2
  [*] --> Dormant
  Dormant --> Available: Spawn conditions met
  Available --> Engaged: Encounter begins
  Engaged --> PhaseTransition: Phase threshold reached
  PhaseTransition --> Engaged: New phase initialized
  Engaged --> Enraged: Enrage condition reached
  Enraged --> Defeated: Boss health reaches zero
  Engaged --> Defeated: Boss health reaches zero
  Available --> Despawned: Event window ends
  Engaged --> Resetting: Encounter reset
  Resetting --> Available: Reset complete
  Defeated --> Rewarded: Reward resolution
  Rewarded --> [*]
  Despawned --> [*]
```

## 5. Future multiplayer transaction sequence

```mermaid
sequenceDiagram
  actor Player
  participant Client as Browser client
  participant API as Authenticated API - planned
  participant Session as Session service - planned
  participant Store as Database - planned
  Player->>Client: Request party or encounter action
  Client->>API: Authenticated intent
  API->>Session: Authorize membership and validate state
  Session->>Store: Load authoritative state
  Store-->>Session: Character, party and encounter records
  Session->>Session: Resolve rules and validate reward eligibility
  Session->>Store: Commit state and idempotent reward grant
  Store-->>Session: Commit result
  Session-->>API: Authoritative event
  API-->>Client: Updated state
  Client-->>Player: Render confirmed result
```

## Diagram maintenance

Update diagrams when module boundaries, persistence ownership or encounter state transitions change. Keep planned server components marked as planned until implemented, deployed and tested.
