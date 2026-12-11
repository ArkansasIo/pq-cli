"""Static coverage checks for every Auto Battle side-menu page."""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GUI = (ROOT / "docs" / "gui-system.js").read_text(encoding="utf-8")
CONTENT = (ROOT / "docs" / "gui-content.js").read_text(encoding="utf-8")
HTML = (ROOT / "docs" / "game.html").read_text(encoding="utf-8")
KEY_PATTERN = r"^([a-zA-Z0-9_]+):\["


def test_every_side_menu_page_has_a_system_dossier():
    specs_start = GUI.index("const specs=[")
    specs_end = GUI.index("const modules=", specs_start)
    specs = GUI[specs_start:specs_end]
    modules = re.findall(r'"([^"]+)","([^"]+)","([^"]+)"', specs)
    page_ids = {
        entry.split(":", 1)[0]
        for _, _, raw_pages in modules
        for entry in raw_pages.split(",")
    }

    data_start = CONTENT.index("const D={")
    data_end = CONTENT.index("D.spellbook=")
    data_keys = set(
        re.findall(KEY_PATTERN, CONTENT[data_start:data_end], re.M)
    )
    data_keys.update(
        re.findall(r"^D\.([a-zA-Z0-9_]+)=\[", CONTENT, re.M)
    )
    data_keys.add("spellbook")

    guide_start = CONTENT.index("const G={")
    guide_end = CONTENT.index("const EXTRA={")
    guide_keys = set(
        re.findall(KEY_PATTERN, CONTENT[guide_start:guide_end], re.M)
    )

    assert len(modules) == 12
    assert len(page_ids) == 70
    assert page_ids <= data_keys | guide_keys


def test_every_page_renders_four_management_panels():
    assert 'panels:["overview","rules","data","operations"]' in CONTENT
    assert "d.panels.map((key,i)" in CONTENT
    assert 'data-exp-panel="' in CONTENT
    assert "window.PQGUI.getSystemDossier=id=>" in CONTENT


def test_all_gui_assets_are_loaded_by_the_game_page():
    assert 'src="gui-system.js" defer' in HTML
    assert 'src="gui-content.js" defer' in HTML
    assert 'id="page-gui-workspace"' in HTML
    assert 'id="guiDrawer"' in HTML
    assert "Subpages<strong>70</strong>" in HTML
    assert "Panels<strong>280+</strong>" in HTML
