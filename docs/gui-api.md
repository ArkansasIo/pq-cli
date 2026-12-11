# Auto Battle Browser GUI API

The browser edition exposes a modular navigation and panel API at `window.PQGUI`.

## Included interface structure

The GUI workspace currently defines 12 modules, 61 subpages and 180+ generated panel/subpanel entry points:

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

Each of the 61 subpages now has a system dossier with purpose, rules and mechanics, data dictionary, compatibility boundary and player workflow. Four contextual detail panels (overview, rules, data and management/QA) provide persistent local checklists and implementation notes. The workspace uses the existing game's navigation shell and does not replace its original character, inventory, equipment, crafting or catalogue pages.

## API

```js
// Navigate to a module and one of its pages.
PQGUI.navigate("character", "attributes");

// Open and close the right-side detail panel.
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
- `docs/gui-content.js`: expanded system dossiers, contextual detail panels, local QA checklists and notes.

Additional API:

```js
const dossier = PQGUI.getSystemDossier("attributes");
const notes = PQGUI.get("expanded:attributes:overview");
```
- `docs/gui-system.css`: responsive workspace, panel, subpanel and drawer styling.
- `docs/game.html`: host page and integration with the existing game.

## Runtime boundaries

This is a static GitHub Pages browser build. GUI state and notes are local to the current browser. The menu and panel framework provides extension points and working local UI interactions; it does not create server-backed accounts, cross-player chat, guild synchronization, matchmaking, multiplayer combat, trading or cloud saves. Those require authenticated backend services. Panels whose domain systems are not yet connected are intentionally presented as UI scaffolds rather than pretending those services are live.
