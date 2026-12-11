"""Coverage for the interactive Auto Battle browser workspace."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
JS = (ROOT / "docs" / "gui-interactive.js").read_text(encoding="utf-8")
CSS = (ROOT / "docs" / "gui-system.css").read_text(encoding="utf-8")
HTML = (ROOT / "docs" / "game.html").read_text(encoding="utf-8")


def test_interactive_workspace_is_loaded_after_the_system_dossiers():
    assert 'src="gui-content.js" defer' in HTML
    assert 'src="gui-interactive.js" defer' in HTML
    assert HTML.index('src="gui-content.js" defer') < HTML.index(
        'src="gui-interactive.js" defer'
    )


def test_left_navigation_and_responsive_right_work_area_are_defined():
    assert 'grid-template-areas:"navigation content"' in CSS
    assert ".layout>.menu{grid-area:navigation!important" in CSS
    assert "@media(max-width:700px)" in CSS
    assert "abNavSearch" in JS
    assert "Expand all" in JS


def test_all_workspace_tabs_have_real_interaction_handlers():
    for tab in ("overview", "manage", "records", "history"):
        assert f'{tab}:"' in JS
    for action in (
        "add", "delete", "toggle-status", "equip", "save",
        "allocate", "queue", "discover",
    ):
        assert f'"{action}"' in JS


def test_character_inventory_and_gameplay_state_are_persisted_locally():
    for field in ("profile", "stats", "inventory", "gear", "abilities", "quests"):
        assert f"{field}:" in JS
    assert "localStorage.setItem(KEY" in JS
    assert "window.AutoBattleUI" in JS


def test_navigation_covers_all_registered_game_modules():
    assert "groups=()=>window.PQGUI?.modules" in JS
    assert "window.PQGUI.navigate" in JS
    assert "data-gui-page" in JS

def test_browser_workspace_seeds_major_endgame_catalogues():
    assert "dungeons," in JS
    assert "length:100" in JS
    assert '"Abyssal"' in JS and "world-tier-" in JS
    assert "weaponNames.map" in JS
    assert "pid===\"bags\"" in JS
    assert "window.AutoBattleBridge.addItem" in JS

def test_every_remaining_game_page_has_a_domain_specific_form():
    page_ids = (
        "ranks", "fortress", "progression", "talents", "reputation",
        "companions", "bags", "armory", "elden", "enhance", "gems",
        "hud", "weaponarts", "effects", "pve", "pvp", "worldtiers",
        "biomes", "events", "fortresses", "gathering", "fortressraids",
        "fortressevents", "trials", "groups", "campaign", "bounties",
        "achievements", "book", "crafting", "refining", "economy",
        "friends", "arena", "battlegrounds", "ranked", "mounts", "pets",
        "wardrobe", "lore", "settings", "ui", "keybinds", "saves",
        "notifications", "help",
    )
    for page_id in page_ids:
        assert f"{page_id}:pageConfig(" in JS

def test_tower_fortress_and_world_tiers_enforce_sequential_unlocks():
    assert "function advanceRecord(id,r,rows)" in JS
    assert "Clear the previous floor" in JS
    assert "Complete the previous world-tier guardian trial" in JS
    assert "next.status=\"Available\"" in JS

def test_spellbook_fortress_raids_and_events_have_seed_records():
    assert "fortressraids:Array.from" in JS
    assert "fortressevents:[" in JS
    assert "spellbook:[" in JS
    assert "ranks:[" in JS
    assert "Adventurer,Arena,Guild,Profession" in JS

def test_system_dossiers_and_data_contracts_render_in_management_panels():
    assert "Detailed system specification & data contract" in JS
    assert "d?.sections||[]" in JS
    assert "desc.map(x=>" in JS
    assert ".ab-spec-grid" in CSS
