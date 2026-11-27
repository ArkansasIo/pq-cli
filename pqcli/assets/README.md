# Game Art Assets

The supplied art sheets are the visual source material for this RPG expansion.
They are 1536×1024 PNG sheets and contain distinct sprite/UI groups.

## Source sheets to place in this directory

- `characters_monsters_items_tiles_ui.png` — character classes, monsters,
  weapons, armor, consumables, map tiles, HUD meters and interface frames.
- `environment_dungeon_biomes.png` — environment, terrain, dungeon and
  additional game-world pieces.
- `fantasy_game_asset_sheet.png` — supplementary fantasy item and world art.

## Integration rules

1. Preserve the original sheets as source artwork; do not recompress or
   destructively edit them.
2. Use the first sheet's character row for class/avatar concepts, second row
   for enemy concepts, third row for item/equipment concepts, fourth row for
   terrain/biome tiles, and lower rows for HUD/UI elements.
3. Slice individual sprites into named files only after confirming crop bounds
   and transparent-background requirements. Keep a source-coordinate manifest
   for every extracted sprite.
4. Use original names and game lore. The art is a visual reference pack, not
   proof that all sprites have animation frames or production-ready collision
   bounds.
5. Keep UI panels and HUD elements separate from gameplay sprites so they can
   be assembled responsively.

The repository currently contains a lightweight SVG placeholder atlas. The
three supplied PNG sheets still need to be committed as binary assets and
cropped into individual files; this README records the integration map without
pretending that those binary imports have already happened.
