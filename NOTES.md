# Tekken 3 (Europe (PAL)): notes

"Read" means read in the code or on the disc; nothing here was seen in a running game yet, unless it says so.

Helped by (read, nothing copied): SomeoneIsWorking/tekken3-decomp, psxports/Tekken3-xport and xan1242/Tek3Ex (MIT, US and JP
versions): archive table, overlay slots, LZ code. ai-tdd-labs/tekken3-psxrecomp-macos (notes of a first start). Addresses above are
the European ones, checked on our disc.

## Disc

- 3 tracks, 2 of them CD audio.
- Track 1: 632,530,416 bytes, MD5 f50622c42b3a579a16d140e587456c1c, SHA-1 d5ed4d66cd09fd2be5e67f8de33372d36137496f, CRC-32 7eb2ae00.
- Serial SCES-01237, volume TEKKEN3. Program SCES_012.37: load 0x80010000, entry 0x80079C58, size 0x126800.

## Code (read on the disc, PAL; how to find each again is in tools/)

- Program: BSS 0x8009B970 to 0x800B0510 (crt0 at 0x80079C58), game main 0x80028BA0. Screen state: s16 at 0x800AE1CC, 20 values
  (switch at 0x80028C64).
- TEKKEN3.BNS has no header: 303 {sector, size} pairs at 0x80024400, contiguous, ending exactly at the file's end.
- Ten members are code: match modes 5 to 8 at 0x800B0510, members 0, 9, 10, 11, 301, 302 at 0x800B8E78 (loader, 0x80052B6C to
  0x80052BAC). `tools/make_overlay_recipe.py` writes `aot/overlays.json`; `overlay_region_floor` in `game.toml` is 0x000B0510.
- Video region: the program never reads the BIOS region byte (0xBFC7FF52).
- Two pads.

## Pictures on the disc (first inventory, for HD)

1. TEKKEN3.BNS is where nearly all of them are: 8,660 raw TIM headers.
2. Fighters (members 71 to 294, four per costume slot, 27 MB): 2,757 raw TIM, plus models.
3. Arenas (members 34 to 55): 4,648 raw TIM.
4. Portraits (members 12 to 33): 104 TIM packed with the game's own LZ code; none raw.
5. Members 1 to 3 (2 MB, no code): 944 raw TIM, content not identified.
6. Code members (menus, title, modes): 311 raw TIM; fonts and title art are probably there, not identified.
7. The program itself: 1 TIM header.
8. TEKKEN3.XAS: 22 MDEC films (21 at 256 wide, 1 at 320x240) and the streamed music.
9. Not looked at yet: pictures without a TIM header, and packed streams inside other members.
10. Only the engine's counter in the running game will say what is drawn without HD.

## Commands

Heavy jobs go one at a time through `tools/heavy_lock.sh`. Debug port 4384. The disc is read from `ISO/`, which git ignores.
Start one only if the one before ended with 0.

```bash
tools/heavy_lock.sh tekken3-gen tools/run/generate.sh
tools/heavy_lock.sh tekken3-build tools/run/build.sh
tools/heavy_lock.sh tekken3-first tools/run/run.sh build-release tools/run/first_run.py
```
