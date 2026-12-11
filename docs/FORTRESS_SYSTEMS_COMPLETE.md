# Auto Battle — Floating Fortress Systems

This is an original 100-floor MMORPG campaign. It uses broad dungeon-climbing
conventions but original worldbuilding, encounters, items and progression.

## Campaign
- 100 floors across ten original regions, with unique floor records.
- Guardian gates every tenth floor and a final guardian on floor 100.
- Character progression remains compatible with the level 1–720 cap.
- Floor clears, checkpoint position, reward claims and weapon mastery persist.
- Recommended level bands are guidance; authoritative services validate entry.

## Combat and weapon mastery
The weapon_skills module defines techniques by weapon class. Each technique
declares a mastery gate, stamina cost, cooldown and power coefficient. A
loadout equips four techniques. The domain layer validates weapon matching,
mastery, stamina and cooldown. Combat resolution must apply the coefficient
through the central combat/stat pipeline; this module does not independently
calculate final damage, accuracy or hit chance.

## Party and raids
The fortress_party module supports up to eight members, leader-controlled
invitations/removal, role assignments, ready checks and raid composition.
Original campaign raids are located at floors 10, 30, 50 and 100. Role checks
are configurable and do not prevent solo campaign progression. Presence,
matchmaking, cross-world travel, lockouts and shared rewards require online
services.

## Floor objectives, events and hazards
The fortress_events module provides objective records, six rotating event
profiles and six hazard archetypes: fire, frost, arcane, poison, void and wind.
Objectives track capped progress and signal first completion. The server owns
event schedules, enemy kills, objective credit and reward eligibility.
Hazard counterplay text is a gameplay specification, not a real-time
environment simulation.

## Rewards and economy
The fortress_rewards module provides deterministic first-clear and repeat
reward tables. First-clear claims are one-time per floor. Repeat rewards accept
a configurable daily claim limit; production services must scope that limit by
character, activity date and server region, and commit claims and inventory
grants atomically. Currency and materials must reconcile with inventory and
wallet services rather than being granted directly by the UI.

## Existing campaign integration
The existing fortress_climb module owns 100 floor definitions, guardian
gating, checkpoint state, weapon-use mastery, party shape validation and five
original relic weapon definitions. New modules extend it with technique
loadouts, party role rules, floor objectives and reward tables. The existing
100-floor tower system remains separate; avoid duplicated unlock state until
a migration explicitly unifies them.

## Save schema
Persist a versioned fortress character extension containing schema_version,
highest_unlocked_floor, highest_cleared_floor, current_floor, cleared_floors,
checkpoint_floor, hardcore_eliminated, claimed_floor_rewards, weapon_skills,
equipped techniques and reward ledger claims. Store party/raid session
identifiers only in server session storage, not local saves.

Local saves are convenience state. For online play, the server is the source
of truth for floor clears, boss defeat, technique execution, group membership,
death transitions and item grants.

## Validation
Run pytest on tests/rpg/test_fortress_climb.py and the four new test modules.
These tests cover deterministic domain rules, not online multiplayer,
persistence integration, live matchmaking or production combat.
