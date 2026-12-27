#!/bin/bash
# kit.sh: the macOS kit of this clone made with the steps of .github/workflows/setup-kit.yml, then set up from a disc as a player does.
#   kit.sh compile              the emitters and the setup program. Heavy. In a clean clone with its submodules, no generated/, and the
#                               SDL3 source already fetched: psxrecomp/tools/ci/prefetch_sdl3.sh --out-dir .cache/sdl3-src
#   kit.sh pack <folder>        the zip from what compile made, checked for disc data, unzipped in <folder> with the test scripts beside it.
#                               Needs bash 4 or newer (brew install bash).
#   kit.sh setup <disc.cue>     inside that folder: the two commands a player's "Generate & rebuild" runs (the window itself is not clicked).
#                               Heavy. The program to test is then build-release/Tekken_3.
set -euo pipefail
WHAT="${1:?compile, pack or setup}"; A="${2:-}"
case "$WHAT" in
  setup) A="$(cd "$(dirname "$A")" && pwd)/$(basename "$A")" ;;
  pack) mkdir -p "${A:?folder}"; A="$(cd "$A" && pwd)" ;;
esac
source "$(dirname "$0")/env.sh"
export MACOSX_DEPLOYMENT_TARGET=13.0
step() { echo "== $(date +%H:%M:%S) $1"; }
case "$WHAT" in
compile)
  [ -d .cache/sdl3-src ] || { echo "no SDL3 source: see the top of this file"; exit 1; }
  step "emitters";   bash psxrecomp/tools/ci/build_emitters.sh --framework psxrecomp --build-dir build-recompiler > logs/kit-emitters.log 2>&1
  step "setup host"; { cmake -S . -B build-ci -G Ninja -DCMAKE_BUILD_TYPE=Release -DPSX_SETUP_WIZARD=ON -DPSXRECOMP_FORCE_SETUP_HOST=ON \
    -DPSX_SDL_BACKEND=SDL3 -DCMAKE_OSX_DEPLOYMENT_TARGET=13.0 -DCMAKE_DISABLE_FIND_PACKAGE_SDL3=ON -DCMAKE_DISABLE_FIND_PACKAGE_OpenSSL=ON \
    -DCMAKE_DISABLE_FIND_PACKAGE_Freetype=ON -DFETCHCONTENT_SOURCE_DIR_SDL3="$W/.cache/sdl3-src" -DPython3_EXECUTABLE="$PY" \
    && cmake --build build-ci; } > logs/kit-host.log 2>&1
  grep -q "setup host (no game C" logs/kit-host.log
  step "compiled" ;;
pack)
  BASH4="$(command -v /opt/homebrew/bin/bash || command -v bash)"
  step "package";    rm -rf dist; SKIP_BUILD=1 "$BASH4" scripts/package_setup_kit.sh macos-arm64 > logs/kit-package.log 2>&1
  Z="$(ls dist/*.zip)"; ls -l "$Z"
  step "audit";      unzip -Z1 "$Z" > logs/kit-files.txt
  if grep -E -i '^generated/|\.(cue|iso|chd)$|\.(sbi|str|xa)$|(^|/)Tekken 3 \(Europe, Australia\).*\.(bin|cue)$|(^|/)(SCES_012\.37|TEKKEN3\.BNS|TEKKEN3\.DA|TEKKEN3\.DMY|TEKKEN3\.XAS)$|-texture-replacements/|Hashes\.ini$|mods/state\.toml$|overlay_captures\.json$|^saves/|^psxrecomp/overlay_toolchain/psxrecomp-(game|bios)' logs/kit-files.txt; then     # the workflow's own test
    echo "the kit holds disc-derived or per-user files"; exit 1; fi
  grep -q '^Tekken_3$' logs/kit-files.txt; grep -q '^bios/openbios.bin$' logs/kit-files.txt
  step "unzip";      unzip -q -o "$Z" -d "$A"; mkdir -p "$A/tools" "$A/ISO" "$A/logs"; cp -R tools/run "$A/tools/"
  step "packed" ;;
setup)
  mkdir -p ISO; ln -sf "$A" ISO/; for t in 1 2 3; do ln -sf "${A%.cue} (Track $t).bin" ISO/; done
  step "generate";   "$PY" psxrecomp/psxrecomp_cli.py generate --config game.toml --project-root . --disc "$A" > logs/kit-generate.log 2>&1 || { tail -30 logs/kit-generate.log; exit 1; }
  step "rebuild";    "$PY" psxrecomp/psxrecomp_cli.py rebuild --config game.toml --project-root . --build-dir build-release --exe-basename Tekken_3 > logs/kit-rebuild.log 2>&1 || { tail -30 logs/kit-rebuild.log; exit 1; }
  ls -l build-release/Tekken_3; step "set up" ;;
*) echo "compile, pack or setup"; exit 2 ;;
esac
