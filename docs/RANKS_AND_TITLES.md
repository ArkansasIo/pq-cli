# Auto Battle — Ranks & Titles

## Rank tracks

Ranks are independent progression ladders. Earning arena rating does not advance adventurer or profession rank.

| Track | Tiers | Progression |
|---|---:|---|
| Adventurer | 13 | Earn rank points through campaign, dungeons, raids, bosses and exploration |
| Arena | 10 | Earn competitive rating from ranked PvP |
| Guild | 7 | Earn guild contribution through approved guild activities |
| Profession | 7 | Earn profession mastery points |

Rank point thresholds are data-driven in `pqcli/rpg/honors.py`. Each rank definition includes an ID, display name, track, threshold, tier and description. Rank awards must be validated by the server for online play; clients should never award their own competitive points.

## Titles

The initial catalog contains 30 collectible titles across progression, dungeons, raids, combat, PvP, professions, collections, reputation, guild, economy, exploration, trials and story.

Titles unlock from named character metrics. Multi-condition titles require every configured metric. Unlocking is idempotent and title selection is separate from title ownership. Characters can equip one active title or hide it.

## Integration contract

- Persist rank points, unlocked title IDs and active title ID with character progression.
- Update metrics from authoritative game events (boss defeat, dungeon completion, profession skill-up, PvP result).
- Re-evaluate eligible titles after relevant events, not every UI frame.
- Never trust client-provided PvP rating, gold totals or boss counts.
- Render rank track, current points, next threshold, title collection and active title in the character profile.
- Rank names and titles are original Auto Battle content; they are not copies of another game's proprietary reward catalog.
