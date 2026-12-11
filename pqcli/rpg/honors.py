"""Rank ladders and collectible character titles for Auto Battle."""
from __future__ import annotations

from dataclasses import dataclass, field
from .compat import StrEnum


class RankTrack(StrEnum):
    ADVENTURER = "adventurer"
    ARENA = "arena"
    GUILD = "guild"
    PROFESSION = "profession"


@dataclass(frozen=True)
class RankDef:
    id: str
    name: str
    track: RankTrack
    points_required: int
    tier: int
    description: str


def _ladder(track: RankTrack, names: tuple[str, ...], step: int, descriptions: tuple[str, ...]) -> tuple[RankDef, ...]:
    return tuple(
        RankDef(f"{track.value}-{i + 1}", name, track, i * step, i + 1, descriptions[i])
        for i, name in enumerate(names)
    )


ADVENTURER_RANKS = _ladder(
    RankTrack.ADVENTURER,
    ("Unranked", "Initiate", "Adventurer", "Delver", "Veteran", "Champion",
     "Hero", "Warlord", "Paragon", "Mythic", "Ascendant", "Eternal", "Aelorian"),
    100, ("No rank yet", "Newly recognized", "Proven in the field", "Dungeon-tested",
          "Seasoned explorer", "Renowned champion", "Hero of the realm",
          "Battlefield commander", "Paragon of achievement", "Mythic challenger",
          "Ascendant contender", "Eternal legend", "Aelorian pinnacle")
)
ARENA_RANKS = _ladder(
    RankTrack.ARENA,
    ("Unrated", "Bronze", "Silver", "Gold", "Platinum", "Diamond",
     "Master", "Grandmaster", "Legend", "Immortal"),
    250, ("Unrated competitor", "Bronze division", "Silver division", "Gold division",
          "Platinum division", "Diamond division", "Master division",
          "Grandmaster division", "Legend division", "Immortal division")
)
GUILD_RANKS = _ladder(
    RankTrack.GUILD,
    ("Recruit", "Initiate", "Member", "Veteran", "Officer", "Champion", "Guildmaster"),
    500, ("New recruit", "Initiated member", "Recognized member", "Veteran contributor",
          "Trusted officer", "Guild champion", "Leader of the guild")
)
PROFESSION_RANKS = _ladder(
    RankTrack.PROFESSION,
    ("Novice", "Apprentice", "Journeyman", "Expert", "Artisan", "Master", "Grandmaster"),
    15, ("Learning the trade", "Apprentice craftsperson", "Reliable practitioner",
         "Experienced specialist", "Skilled artisan", "Master of the trade",
         "Grandmaster of the profession")
)
RANK_CATALOG: tuple[RankDef, ...] = (
    *ADVENTURER_RANKS, *ARENA_RANKS, *GUILD_RANKS, *PROFESSION_RANKS
)
RANK_BY_ID = {rank.id: rank for rank in RANK_CATALOG}


@dataclass(frozen=True)
class TitleDef:
    id: str
    name: str
    description: str
    requirements: tuple[tuple[str, int], ...]
    category: str = "achievement"


TITLE_CATALOG: tuple[TitleDef, ...] = (
    TitleDef("the-awakened", "the Awakened", "Reach character level 10.", (("level", 10),), "progression"),
    TitleDef("the-veteran", "the Veteran", "Reach character level 50.", (("level", 50),), "progression"),
    TitleDef("the-pathfinder", "the Pathfinder", "Reach character level 60.", (("level", 60),), "progression"),
    TitleDef("the-champion", "the Champion", "Reach character level 120.", (("level", 120),), "progression"),
    TitleDef("the-paragon", "the Paragon", "Reach character level 300.", (("level", 300),), "progression"),
    TitleDef("the-eternal", "the Eternal", "Reach character level 480.", (("level", 480),), "progression"),
    TitleDef("godforged", "Godforged", "Reach character level 600.", (("level", 600),), "progression"),
    TitleDef("aelorian-ascendant", "Aelorian Ascendant", "Reach level 720.", (("level", 720),), "progression"),
    TitleDef("delver", "the Delver", "Complete 10 dungeons.", (("dungeons_cleared", 10),), "dungeons"),
    TitleDef("deep-delver", "the Deep Delver", "Complete 100 dungeons.", (("dungeons_cleared", 100),), "dungeons"),
    TitleDef("mythic-conqueror", "Mythic Conqueror", "Complete 25 Mythic dungeons.", (("mythic_dungeons_cleared", 25),), "dungeons"),
    TitleDef("raider", "the Raider", "Defeat 10 raid bosses.", (("raid_bosses_defeated", 10),), "raids"),
    TitleDef("apex-slayer", "Apex Slayer", "Defeat 25 world or archbosses.", (("world_bosses_defeated", 25),), "combat"),
    TitleDef("dragonbane", "Dragonbane", "Defeat 100 dragons.", (("dragons_defeated", 100),), "combat"),
    TitleDef("unyielding", "the Unyielding", "Win 100 PvP matches.", (("pvp_wins", 100),), "pvp"),
    TitleDef("arena-legend", "Arena Legend", "Reach 2,000 arena rating.", (("arena_rating", 2000),), "pvp"),
    TitleDef("artisan", "the Artisan", "Reach skill 50 in any profession.", (("highest_profession_skill", 50),), "professions"),
    TitleDef("grand-artisan", "Grand Artisan", "Reach skill 100 in any profession.", (("highest_profession_skill", 100),), "professions"),
    TitleDef("master-collector", "Master Collector", "Collect 100 achievements.", (("achievements_unlocked", 100),), "collections"),
    TitleDef("completionist", "the Completionist", "Collect 500 achievements.", (("achievements_unlocked", 500),), "collections"),
    TitleDef("renowned", "the Renowned", "Reach Exalted with 5 factions.", (("exalted_factions", 5),), "reputation"),
    TitleDef("guild-pillar", "Pillar of the Guild", "Contribute 100,000 guild reputation.", (("guild_contribution", 100000),), "guild"),
    TitleDef("wealthy", "the Wealthy", "Accumulate 1,000,000 gold earned.", (("lifetime_gold_earned", 1000000),), "economy"),
    TitleDef("explorer", "the Explorer", "Discover 50 locations.", (("locations_discovered", 50),), "exploration"),
    TitleDef("cartographer", "the Cartographer", "Discover 250 locations.", (("locations_discovered", 250),), "exploration"),
    TitleDef("towerbreaker", "Towerbreaker", "Clear all 100 tower floors.", (("tower_floors_cleared", 100),), "trials"),
    TitleDef("prestigious", "the Prestigious", "Reach prestige 10.", (("prestige", 10),), "progression"),
    TitleDef("first-light", "First Light", "Complete the first campaign chapter.", (("chapters_completed", 1),), "story"),
    TitleDef("world-savior", "Savior of Worlds", "Complete all 12 campaign acts.", (("acts_completed", 12),), "story"),
    TitleDef("survivor", "the Unbroken", "Win 100 encounters without a defeat.", (("streak_wins", 100),), "combat"),
    TitleDef("master-of-all", "Master of All", "Reach skill 100 in 5 professions.", (("professions_at_100", 5),), "professions"),
)
TITLE_BY_ID = {title.id: title for title in TITLE_CATALOG}


@dataclass
class HonorProgress:
    rank_points: dict[RankTrack, int] = field(default_factory=dict)
    unlocked_titles: set[str] = field(default_factory=set)
    active_title_id: str | None = None

    def points(self, track: RankTrack) -> int:
        return max(0, self.rank_points.get(track, 0))

    def add_points(self, track: RankTrack, amount: int) -> int:
        if amount < 0:
            raise ValueError("rank points cannot be negative")
        self.rank_points[track] = self.points(track) + amount
        return self.rank_points[track]

    def rank(self, track: RankTrack) -> RankDef:
        ladder = tuple(rank for rank in RANK_CATALOG if rank.track == track)
        points = self.points(track)
        return max((rank for rank in ladder if points >= rank.points_required), key=lambda rank: rank.tier)

    def unlock_eligible_titles(self, metrics: dict[str, int]) -> tuple[str, ...]:
        newly_unlocked: list[str] = []
        for title in TITLE_CATALOG:
            if title.id in self.unlocked_titles:
                continue
            if all(metrics.get(metric, 0) >= required for metric, required in title.requirements):
                self.unlocked_titles.add(title.id)
                newly_unlocked.append(title.id)
        return tuple(newly_unlocked)

    def equip_title(self, title_id: str | None) -> None:
        if title_id is None:
            self.active_title_id = None
            return
        if title_id not in self.unlocked_titles:
            raise ValueError("Title has not been unlocked")
        if title_id not in TITLE_BY_ID:
            raise ValueError("Unknown title")
        self.active_title_id = title_id

    @property
    def active_title(self) -> TitleDef | None:
        return TITLE_BY_ID.get(self.active_title_id) if self.active_title_id else None


def titles_for_category(category: str) -> tuple[TitleDef, ...]:
    return tuple(title for title in TITLE_CATALOG if title.category == category)
