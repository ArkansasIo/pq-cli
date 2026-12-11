# Auto Battle Browser GUI API

The browser edition exposes a modular navigation and panel API at `window.PQGUI`.

## Included interface structure

The GUI workspace currently defines 12 modules, 70 subpages and 280+ generated interactive panel views:

- Character: profile, attributes, talents, skills, reputation and companions.
- Inventory & Gear: bags, equipment, armory, Elden Ring item library, enhancement and runes.
- Combat Systems: HUD, abilities, effects and build planners.
- World & Exploration: map, biomes, events, fortresses and gathering.
- Activities: dungeons, raids, trials, bosses and group finder.
- Quests & Story: journal, campaign, bounties and achievements.
- Professions & Crafting: professions, workbench, refining and economy.
- Social & Community: friends, party, guild and chat.
- PvP & Competitive: arena, battlegrounds and ranked seasons.
- Collections & Codex: mounts, pets, wardrobe and lore.
- System & Interface: settings, HUD editor, keybinds, saves, notifications and diagnostics.

Each of the 70 subpages now has a system dossier with purpose, rules and mechanics, data dictionary, compatibility boundary and player workflow. Every page has four interactive workbench tabs: Overview, Management, Records & Collection, and Activity & History. The left navigation is searchable and collapsible; the selected page opens in the right work area. Create, inspect, update status, equip/activate and delete actions are available where the page's record type supports them. Character profile, attributes, inventory and equipped gear synchronize with the browser game's active character.

## API

```js
// Navigate to a module and one of its pages.
PQGUI.navigate("character", "attributes");

// Open and close the right-side detail drawer.
PQGUI.openPanel("attributes-overview");
PQGUI.closePanel();

// Read and update GUI-local state (persisted in localStorage).
PQGUI.set("my-plugin:option", { enabled: true });
const option = PQGUI.get("my-plugin:option");

// Subscribe to GUI events. The returned function unsubscribes.
const unsubscribe = PQGUI.on("navigate", event => {
  console.log(event.module, event.page);
});
unsubscribe();

// Emit an application event.
PQGUI.emit("my-plugin:updated", { changed: true });

// Register another module at runtime.
PQGUI.registerModule({
  id: "my-module",
  label: "My Module",
  pages: [{
    id: "dashboard",
    title: "Dashboard",
    desc: "Plugin dashboard",
    panels: ["overview", "settings"]
  }]
});

// Inspect current state.
const current = PQGUI.getState();
```

## Files

- `docs/gui-system.js`: module registry, navigation, panel drawer, event bus and local preference persistence.
- `docs/gui-content.js`: expanded system dossiers, rules, data dictionaries and integration boundaries.\n- `docs/gui-interactive.js`: left-side navigation search, four-tab workbench, record forms, local history and `window.AutoBattleUI`.\n- `window.AutoBattleBridge`: adapter for the live browser character, attributes, inventory and equipment.

Additional API:

```js
const dossier = PQGUI.getSystemDossier("attributes");
const notes = PQGUI.get("expanded:attributes:overview");
```
- `docs/gui-system.css`: responsive workspace, panel, subpanel and drawer styling.
- `docs/game.html`: host page and integration with the existing game.

## Runtime boundaries

This is a static GitHub Pages browser build. GUI workbench data is stored in browser local storage. The active character, attributes, inventory and equipment are bridged to the browser game's local save. Party invitations, cross-player chat, guild synchronization, matchmaking, multiplayer combat, trading and cloud saves still require authenticated backend services. A local activity status is not a server-confirmed encounter result. Those require authenticated backend services. Panels whose domain systems are not yet connected are intentionally presented as UI scaffolds rather than pretending those services are live.
