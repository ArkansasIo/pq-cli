# Floating Fortress Climb

Auto Battle's original 100-floor fortress campaign is an MMORPG-style
progression track inspired by the broad dungeon-climbing genre. It does not use
Sword Art Online characters, setting, names, plot, or proprietary assets.

## Core loop
1. Explore the current floor's region and discover its checkpoint.
2. Clear the floor's field objectives and dungeon encounter.
3. Defeat the guardian on every tenth floor to open the next floor band.
4. Claim each floor reward once; revisit cleared floors for eligible activities.
5. Progress weapon mastery through actual weapon use and unlock original relics.

## Campaign structure
- 100 floors in ten original regions.
- Every floor has a unique boss/warden encounter identifier and dungeon key.
- Every tenth floor is a guardian gate; floor 100 is the campaign finale.
- Checkpoints are recorded at five-floor intervals.
- Level recommendations are guidance; a server must validate actual entry rules.

## Party and social play
Fortress groups support one to eight unique characters and require the leader
to be a member. This value object validates party shape only. Invitations,
presence, matchmaking, raid locks and shared rewards require authenticated
server services.

## Weapon skills and unique weapons
Weapon mastery is tracked independently by weapon class from skill level 1–100.
The original relic catalogue includes Dawn Oath, Storm Requiem, Worldroot Edge,
Nightglass and Crown of Dawn. Availability is derived from highest cleared floor.

## Death and recovery
The default checkpoint mode returns the character to the latest checkpoint.
Hardcore mode is opt-in and marks the character as eliminated. A production
server must enforce the mode, prevent client-side resets, and persist the
transition atomically. No permanent-death rule is enabled by default.

## Persistence and authority
Persist FortressProgress with character progression: unlocked and cleared
floors, reward claims, checkpoint, weapon mastery and hardcore state. For online
play, the server owns floor clears, guardian defeat, rewards, party membership
and death transitions. This module is deterministic domain logic; it does not
itself provide authentication, real-time networking or shared-world hosting.

## Validation
Run pytest tests/rpg/test_fortress_climb.py. The catalog validator checks 100
ordered floors and unique guardian IDs.
