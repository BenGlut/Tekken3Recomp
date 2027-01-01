<h1 align="center">Tekken 3 Recompiled</h1>

<p align="center">
  <b>The PlayStation version of Tekken 3, running as a native program on your computer.</b><br>
  The console's own speed, no BIOS to find. Built from <i>your own</i> disc.
</p>

<p align="center">
  <a href="https://benglut.github.io/Recomp-Playstation-Games-PSX/games/tekken-3/"><img src="docs/readme/site.svg" width="460" alt="Visit the game page: videos, features and install guide"></a>
</p>

<p align="center">
  <a href="https://benglut.github.io/Recomp-Playstation-Games-PSX/games/tekken-3/install/macos/"><img src="docs/readme/macos.svg" height="44" alt="Install on macOS"></a>
  <a href="https://benglut.github.io/Recomp-Playstation-Games-PSX/games/tekken-3/install/windows/"><img src="docs/readme/windows.svg" height="44" alt="Install on Windows"></a>
  <a href="https://benglut.github.io/Recomp-Playstation-Games-PSX/games/tekken-3/install/linux/"><img src="docs/readme/linux.svg" height="44" alt="Install on Linux"></a>
  <a href="https://discord.gg/Ad9BwSzctP"><img src="docs/readme/discord.svg" height="44" alt="Join the Discord"></a>
</p>

<p align="center">
  <a href="https://github.com/BenGlut/Tekken3Recomp/releases/latest"><img src="https://img.shields.io/github/v/release/BenGlut/Tekken3Recomp?label=version&color=ffbe3c" alt="Latest version"></a>
  <a href="https://github.com/BenGlut/Tekken3Recomp/releases"><img src="https://img.shields.io/github/downloads/BenGlut/Tekken3Recomp/total?color=555" alt="Downloads"></a>
</p>

<p align="center">
  <img src="docs/readme/hero.webp" alt="An arcade fight recorded from this port" width="640">
</p>

<p align="center"><sub>Recorded from this port at internal resolution 4x, played by a script.</sub></p>

<div align="center">

| <img src="docs/readme/start.svg" width="36" height="36" alt=""> | <img src="docs/readme/speed.svg" width="36" height="36" alt=""> | <img src="docs/readme/played.svg" width="36" height="36" alt=""> | <img src="docs/readme/region.svg" width="36" height="36" alt=""> |
|:---:|:---:|:---:|:---:|
| **No BIOS to find** | **Original speed** | **Music from your disc** | **English (PAL)** |

**Languages in the game:** 🇬🇧 English

**The disc you need:** `Tekken 3 (Europe, Australia)`, reference SCES-01237. The reference is printed on the disc and on its box.

</div>

> [!IMPORTANT]
> **You need your own copy of the game.** This project contains no game code or data
> from the disc. The game is built on your computer from your disc image.

## Contents

- [What it looks like](#what-it-looks-like)
- [What works](#what-works)
- [Play in four steps](#play-in-four-steps)
- [HD textures](#hd-textures)
- [Widescreen](#widescreen)
- [Controls](#controls)
- [Troubleshooting](#troubleshooting)
- For developers: [build from source](#build-from-source), [framework](#framework), [repository layout](#repository-layout)
- [Credits](#credits), [license](#license) and [legal](#legal)

## What it looks like

| | | |
|:---:|:---:|:---:|
| <img src="docs/screenshots/title.jpg" alt="The title menu: arcade mode chosen"> | <img src="docs/screenshots/select.jpg" alt="The choice of a fighter"> | <img src="docs/screenshots/fight-1.jpg" alt="Xiaoyu jumps at Lei in a street of Hong Kong"> |
| <img src="docs/screenshots/fight-2.jpg" alt="Xiaoyu and Jin in front of a painted screen"> | <img src="docs/screenshots/stage.jpg" alt="Xiaoyu kicks Hwoarang in front of a temple"> | <img src="docs/screenshots/fight-3.jpg" alt="Nina kicks high at Xiaoyu"> |

<p align="center"><sub>Pictures from this port, at internal resolution 4x.</sub></p>

## What works

| | | |
|---|---|---|
| <img src="docs/readme/i-played.svg" width="24" height="24" alt=""> | **Played** | The opening film, the title menu, and a first fight in arcade, VS, team battle, time attack, survival, Tekken Force and practice. 30 minutes of arcade fights without a stop at internal resolution 4x, up to arcade stage 4. The ten arenas of the starting fighters, each fought in practice. All driven by a script on the macOS kit. Arcade was also played to the ending by a script that wins by writing the health bars into the game's memory (a build from source, Mac mini M4): ten fights up to Ogre, the ending and the ranking, with four fighters, each ending opening a new one. That shows the game gets to its end, not that a person can win. Theatre and Tekken Ball did not open. The unlocked fighters are not played |
| <img src="docs/readme/i-speed.svg" width="24" height="24" alt=""> | **Speed** | The speed of the European console: 49.99 pictures a second in the fights at internal resolution 4x, the default (Mac mini M4); 49.75 in the opening film |
| <img src="docs/readme/i-start.svg" width="24" height="24" alt=""> | **Response** | In the option menu the picture answers a button 3 pictures later (60 ms). Not measured with a real pad and screen |
| <img src="docs/readme/i-adds.svg" width="24" height="24" alt=""> | **Memory card** | Options saved on the card are there again after a restart; the game loads them by itself |
| <img src="docs/readme/i-region.svg" width="24" height="24" alt=""> | **Language** | English only, like the European disc |
| <img src="docs/readme/i-disc.svg" width="24" height="24" alt=""> | **BIOS** | None to find: the free OpenBIOS is built in |
| <img src="docs/readme/i-adds.svg" width="24" height="24" alt=""> | **HD textures** | Optional: made on your computer from your own disc, with a switch in the launcher ([below](#hd-textures)). The films stay as they are |
| <img src="docs/readme/i-systems.svg" width="24" height="24" alt=""> | **Widescreen** | Optional: fights fill a 16:9 screen, with a switch in the launcher ([below](#widescreen)). Nothing is stretched |

This is an **early version**. A script played it on macOS (Apple Silicon), and one fight on a Windows 11 PC (Core i5-6500, Intel HD Graphics 530;
version 0.2; memory card, HD textures, 16:9 and sound not tested there); no person has played it yet, and a real controller
is not tested. Tell us how far you get: open an issue with your system and the place in the game.

The public Linux kit also installed, generated code, built and opened the intro in an Ubuntu 24.04 x64 container on an Apple M4 (16 GB). Six code files compiled; the check reached frame 6019. This was a build and startup check, not interactive play, speed, sound, HD or save testing.

## Play in four steps

### 1. Download the game for your system

| macOS | Windows | Linux |
|:---:|:---:|:---:|
| Apple Silicon (M1 or newer) | Windows 10 / 11, 64-bit | x64 |
| `…-macos-arm64.zip` | `…-windows-x64.zip` | `…-linux-x64.zip` |
| Set up from the disc and played by a script | One fight of 0.2 played by a script on a Windows 11 PC | Built. Not played |

All three are on the latest release page. Unzip yours into a folder of its own, for example `Documents/Tekken 3`.

### 2. Have your disc image ready

You need the **European (PAL) disc, SCES-01237**, as a `.cue` file with **all 3 `.bin` files** beside it: tracks 2 and 3 are
audio. To make an image from your own disc, use [redumper](https://github.com/superg/redumper) with a CD drive.

### 3. Install the build tools (once)

The game is compiled on your computer, so it needs a C compiler and a few tools.

| System | What to do |
|---|---|
| **macOS** | Open **Terminal** and run the two lines below. The first one opens an Apple installer: click *Install*. The second needs [Homebrew](https://brew.sh). |
| **Windows** | Nothing: the kit fetches its own tools. |
| **Linux** | A compiler, CMake, Ninja, Python 3.11 or newer and some libraries: the Ubuntu 24.04 command below installs them. On another system, install the same packages under the names they have there. |

```bash
xcode-select --install
```

```bash
brew install cmake ninja python
```

**Ubuntu 24.04** (tried on a fresh one with the kit of Micro Machines V3: installed, built and started):

```bash
sudo apt install build-essential cmake ninja-build pkg-config python3 zlib1g-dev \
  libgl1-mesa-dev libopengl0 libx11-dev libxext-dev libxrandr-dev libxcursor-dev \
  libxfixes-dev libxi-dev libxss-dev libxtst-dev libxkbcommon-dev libwayland-dev \
  wayland-protocols libdecor-0-dev libasound2-dev libpulse-dev libudev-dev
```

### 4. Start the game and let it build itself

1. In the folder you unzipped, open **`Tekken_3`** (`Tekken_3.exe` on Windows).
2. In the setup window, click **Browse Disc** and choose your `.cue` file. Leave the BIOS as it is.
3. Click **Generate & rebuild…** and wait: a little over 2 minutes on a Mac mini M4. Keep 2 GB of disk free.
4. The launcher opens by itself. Click **Confirm BIOS and Disc**, then **▶ PLAY**.

Press **Start** (`Enter`) to leave the opening film and open the title menu, and again to choose a mode. Cross does nothing on
the title menu.

Your saves are the memory card files in the folder you unzipped: in **`saves`**, or in **`build-release/saves`** if you changed
settings in the setup window. Keep a copy of them before you change version. Nothing else is recorded unless you turn it on in the
launcher's **Mods** page.

> [!TIP]
> **macOS says the app "cannot be opened" or "is damaged"?** The download is not signed by Apple. In Terminal, run this once
> on the folder you unzipped (adjust the path), then open the game again:
> ```bash
> xattr -dr com.apple.quarantine "$HOME/Documents/Tekken 3"
> ```

## HD textures

In the launcher, open the **Mods** page and switch on **HD Textures (from your disc)**. The pictures are then made on your
computer, from your disc: the first time, the Real-ESRGAN program is downloaded, so you need the internet once and a graphics
card with Metal or Vulkan. It takes about 3 minutes on a Mac mini M4 and 430 MB of disk. Then click **▶ PLAY**. Switch it
off to get the game's own textures back.

- All 6,387 pictures of the disc get a larger one: they are cleaned up, then enlarged by Real-ESRGAN (40 pictures that come
  without colours get the clean-up only).
- In the menus, the fights and the ten arenas, nearly every textured thing drawn uses them. In the fights about 9 in 10 use a
  picture the AI made; where the game changes a picture's colours as it goes (much of the title menu, nearly all of the
  options page), the cleaned-up picture is used. The counts are in [`docs/hd-coverage.json`](docs/hd-coverage.json).
- The films are video, not textures: they stay as they are.
- They cost more work. On a MacBook Pro M1, in a practice fight at internal resolution 4x, the game held 49.99 of 50
  pictures a second with them on, without a sound gap in 60 seconds; its main thread used 75 % of a processor core,
  against 36 % with them off. On a Mac mini M4, 30 minutes of arcade fights at 4x with them on went by without a sound
  gap, with up to 1.3 GB of memory (262 MB without them). If the sound breaks up on a slower computer, switch them off.

## Widescreen

In the launcher, open the **Mods** page and switch on **Widescreen 16:9**, then click **▶ PLAY**.

- Fights fill the screen: the engine draws more of the arena at both sides. Nothing is stretched.
- Menus, the fighter choice, the versus screen and the films keep their 4:3 picture, with black sides.
- The health bars, names and timer of a fight stay where they were on the 4:3 picture.
- **Tekken Force stays 4:3**, with black sides: the game only loads its street as wide as its own screen, and wider showed
  wrong pieces at the sides.
- Tried by a script on a Mac mini M4 only: 20 minutes of arcade fights with 16:9 and HD textures on, without a sound gap.
  Two players and the endings were not tried in 16:9.

## Controls

The buttons of the original pad, on the keyboard:

| Pad | Key | In the game |
|:---:|:---:|---|
| D-pad | Arrow keys | Move, jump, crouch |
| Square | `Z` | Left punch |
| Triangle | `A` | Right punch |
| Cross | `X` | Left kick; choose your fighter and in the option menus |
| Circle | `S` | Right kick |
| L1, R1, L2, R2 | `Q`, `W`, `E`, `R` | The buttons you give them in the game's options |
| Start | `Enter` | Open the title menu and choose a mode, pause |

Every key can be changed in the launcher's **Controller** page. A second player needs a second pad or keys of their own,
set there; the menu skips VS mode while only one pad is plugged in.

## Troubleshooting

<details>
<summary><b>The build does not accept my disc</b></summary>

Only the European version, SCES-01237, is supported. Choose the `.cue` file, not a `.bin`, and keep all 3 `.bin` files in the
same folder, with their names unchanged.
</details>

<details>
<summary><b>"No module named 'tomllib'", or the setup stops at once</b></summary>

Python is too old: it must be 3.11 or newer, and the one that comes with macOS is not. Install a newer one with
`brew install python`, then open the game from a new Terminal window. `python3 --version` shows which one is used.
</details>

<details>
<summary><b>VS mode cannot be chosen</b></summary>

The title menu skips it while only one pad is plugged in, as on the console: set a second player in the launcher's
**Controller** page.
</details>

<details>
<summary><b>Still stuck?</b></summary>

Open an issue with your system, the step where it stops and the last lines shown in the terminal.
</details>

## Build from source

The kit is the simple way to play. To work on the project, with the tools of step 3:

```bash
git clone --recursive https://github.com/BenGlut/Tekken3Recomp
```

```bash
cd Tekken3Recomp
```

```bash
python3 psxrecomp/psxrecomp_cli.py generate --config game.toml --project-root . --disc "path/to/your disc.cue"
```

```bash
python3 psxrecomp/psxrecomp_cli.py rebuild --config game.toml --project-root . --build-dir build-release --exe-basename Tekken_3
```

## Framework

The game's MIPS code is translated to C ahead of time by [psxrecomp](https://github.com/RetroPortingToolKit/psxrecomp), then
compiled for your computer. The launcher is [recomp-ui](https://github.com/RetroPortingToolKit/recomp-ui).
[NOTES.md](NOTES.md) explains how the disc and the game are laid out.

## Repository layout

| Path | Contents |
|---|---|
| `game.toml`, `seeds/`, `aot/` | Configuration of the game, its functions, and the recipe for its code loaded from the disc |
| `tools/` | Checks, the scripts that play the game, measures |
| `packaging/`, `scripts/` | How the kits are made |
| `psxrecomp/`, `recomp-ui/` | Framework submodules |
| [`NOTES.md`](NOTES.md) | How the game works, what was found on the disc |

## Credits

- **[psxrecomp and recomp-ui](https://github.com/RetroPortingToolKit)**: the recompiler, the runtime and the launcher.
- **[OpenBIOS](https://github.com/grumpycoders/pcsx-redux/tree/main/src/mips/openbios)** of the PCSX-Redux project (MIT): the free PlayStation BIOS.
- **[PSX-SPX](https://psx-spx.consoledev.net/)**: how the console behaves.
- Who studied this game before us, on the American and Japanese versions; we read their work to find the archive and the code
  parts faster, and copied nothing from it: [tekken3-decomp](https://github.com/SomeoneIsWorking/tekken3-decomp),
  [Tekken3-xport](https://github.com/psxports/Tekken3-xport), [Tek3Ex](https://github.com/xan1242/Tek3Ex) (MIT), and the notes of
  [tekken3-psxrecomp-macos](https://github.com/ai-tdd-labs/tekken3-psxrecomp-macos).

## License

[PolyForm Noncommercial 1.0.0](LICENSE) for this project's own work. The submodules keep their own licenses.

## Legal

This is an unofficial fan project, not affiliated with or endorsed by Namco, Bandai Namco or Sony. Names and pictures
belong to their owners. No game data is distributed here: use a disc you own, and keep the built game for yourself.
