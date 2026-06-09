#!/usr/bin/env bash
# D&D Soundboard — Sound Download Helper
#
# Downloads CC0/free sounds from Freesound.org and Kenney.nl
# Usage:
#   1. Get a free Freesound API key at https://freesound.org/apiv2/apply/
#   2. Run: FREESOUND_KEY=your_key bash scripts/download-sounds.sh
#
# Kenney packs are zipped archives. This script downloads and extracts them.

set -e

FREESOUND_KEY="${FREESOUND_KEY:-}"
AMBIENCES_DIR="public/sounds/ambiences"
ONESHOTS_DIR="public/sounds/oneshots"
MUSIC_DIR="public/sounds/music"

mkdir -p "$AMBIENCES_DIR" "$ONESHOTS_DIR" "$MUSIC_DIR"

# ── Freesound downloader ────────────────────────────────────────────────────
freesound_download() {
  local id="$1"
  local dest="$2"
  if [ -z "$FREESOUND_KEY" ]; then
    echo "  ⚠ Skipping Freesound $id — set FREESOUND_KEY env var"
    return
  fi
  if [ -f "$dest" ]; then
    echo "  ✓ Already exists: $dest"
    return
  fi
  echo "  ↓ Freesound $id → $dest"
  local preview_url
  preview_url=$(curl -s "https://freesound.org/apiv2/sounds/$id/?token=$FREESOUND_KEY" \
    | python3 -c "import sys,json; d=json.load(sys.stdin); print(d.get('previews',{}).get('preview-hq-mp3',''))" 2>/dev/null)
  if [ -n "$preview_url" ]; then
    curl -sL "$preview_url" -o "$dest"
    echo "  ✓ Downloaded $dest"
  else
    echo "  ✗ Could not fetch preview URL for $id"
  fi
}

echo "=== Downloading Ambience Loops ==="

freesound_download 366111 "$AMBIENCES_DIR/wind.mp3"
freesound_download 346642 "$AMBIENCES_DIR/rain.mp3"
freesound_download 398377 "$AMBIENCES_DIR/thunder.mp3"
freesound_download 270890 "$AMBIENCES_DIR/river.mp3"
freesound_download 348271 "$AMBIENCES_DIR/waterfall.mp3"
freesound_download 361590 "$AMBIENCES_DIR/waves.mp3"
freesound_download 432199 "$AMBIENCES_DIR/campfire.mp3"
freesound_download 270890 "$AMBIENCES_DIR/location.mp3"
freesound_download 204948 "$AMBIENCES_DIR/whispers.mp3"
freesound_download 205086 "$AMBIENCES_DIR/clock.mp3"
freesound_download 332628 "$AMBIENCES_DIR/alarm.mp3"
freesound_download 371277 "$AMBIENCES_DIR/maniacal-laughter.mp3"
freesound_download 547812 "$AMBIENCES_DIR/crowd.mp3"
freesound_download 209232 "$AMBIENCES_DIR/fistfight.mp3"
freesound_download 411090 "$AMBIENCES_DIR/weapon-fighting.mp3"
freesound_download 241765 "$AMBIENCES_DIR/heartbeat.mp3"
freesound_download 531947 "$AMBIENCES_DIR/dungeon-drip.mp3"
freesound_download 414209 "$AMBIENCES_DIR/creaking-door.mp3"
freesound_download 547812 "$AMBIENCES_DIR/tavern-crowd.mp3"
freesound_download 150502 "$AMBIENCES_DIR/market-chatter.mp3"
freesound_download 519895 "$AMBIENCES_DIR/church-choir.mp3"
freesound_download 432199 "$AMBIENCES_DIR/fireplace.mp3"
freesound_download 493164 "$AMBIENCES_DIR/machinery.mp3"

echo ""
echo "=== Downloading One-shot SFX ==="

freesound_download 411090 "$ONESHOTS_DIR/bell.mp3"
freesound_download 414209 "$ONESHOTS_DIR/pour.mp3"
freesound_download 242742 "$ONESHOTS_DIR/cheers.mp3"
freesound_download 371277 "$ONESHOTS_DIR/mockery.mp3"
freesound_download 282969 "$ONESHOTS_DIR/wolf.mp3"
freesound_download 269571 "$ONESHOTS_DIR/rock-door.mp3"
freesound_download 277383 "$ONESHOTS_DIR/abjure.mp3"
freesound_download 366111 "$ONESHOTS_DIR/air.mp3"
freesound_download 205086 "$ONESHOTS_DIR/chrono.mp3"
freesound_download 519895 "$ONESHOTS_DIR/conjure.mp3"
freesound_download 398377 "$ONESHOTS_DIR/divine.mp3"
freesound_download 269571 "$ONESHOTS_DIR/earth.mp3"
freesound_download 277383 "$ONESHOTS_DIR/enchant.mp3"
freesound_download 277383 "$ONESHOTS_DIR/evoke.mp3"
freesound_download 432199 "$ONESHOTS_DIR/fire.mp3"
freesound_download 277383 "$ONESHOTS_DIR/ice.mp3"
freesound_download 204948 "$ONESHOTS_DIR/illude.mp3"
freesound_download 398377 "$ONESHOTS_DIR/lightning.mp3"
freesound_download 519895 "$ONESHOTS_DIR/necro.mp3"
freesound_download 277383 "$ONESHOTS_DIR/transmute.mp3"
freesound_download 348271 "$ONESHOTS_DIR/water.mp3"

echo ""
echo "=== Downloading Kenney SFX Pack ==="
# Kenney Impact Sounds (CC0) — https://kenney.nl/assets/impact-sounds
KENNEY_DIR="/tmp/kenney-impact"
if [ ! -f "$KENNEY_DIR/done" ]; then
  rm -rf "$KENNEY_DIR" /tmp/kenney-impact.zip
  echo "  ↓ Kenney Impact Sounds pack..."
  curl -sL "https://kenney.nl/assets/impact-sounds" -o /tmp/kenney-page.html 2>/dev/null
  KENNEY_URL=$(grep -o 'href="[^"]*\.zip"' /tmp/kenney-page.html | head -1 | cut -d'"' -f2)
  if [ -n "$KENNEY_URL" ]; then
    [ "${KENNEY_URL:0:4}" != "http" ] && KENNEY_URL="https://kenney.nl$KENNEY_URL"
    curl -sL "$KENNEY_URL" -o /tmp/kenney-impact.zip
  else
    # Fallback: known direct URL pattern
    curl -sL "https://kenney.nl/media/pages/assets/impact-sounds/1.0/impact-sounds.zip" -o /tmp/kenney-impact.zip 2>/dev/null || true
  fi
  mkdir -p "$KENNEY_DIR"
  unzip -q /tmp/kenney-impact.zip -d "$KENNEY_DIR" 2>/dev/null || true
  touch "$KENNEY_DIR/done"
fi

OGG_COUNT=$(find "$KENNEY_DIR" -name "*.ogg" 2>/dev/null | wc -l | tr -d ' ')
echo "  Kenney OGG files found: $OGG_COUNT"

convert_kenney() {
  local src="$1"
  local dest="$2"
  if [ -f "$dest" ]; then
    echo "  ✓ Already exists: $dest"
    return
  fi
  local found
  found=$(find "$KENNEY_DIR" -name "$src" 2>/dev/null | head -1)
  if [ -n "$found" ]; then
    ffmpeg -hide_banner -loglevel error -i "$found" -c:a libmp3lame -b:a 128k -y "$dest"
    echo "  ✓ Converted: $dest"
  else
    echo "  ✗ Not found in Kenney pack: $src"
  fi
}

convert_kenney "explosion1.ogg"           "$ONESHOTS_DIR/explosion.mp3"
convert_kenney "explosion2.ogg"           "$ONESHOTS_DIR/boom.mp3"
convert_kenney "impactGeneric_light_000.ogg" "$ONESHOTS_DIR/body-fall.mp3"
convert_kenney "impactWater_medium_000.ogg"  "$ONESHOTS_DIR/splash.mp3"
convert_kenney "impactMetal_heavy_000.ogg"   "$ONESHOTS_DIR/axe.mp3"
convert_kenney "impactWood_heavy_000.ogg"    "$ONESHOTS_DIR/club.mp3"
convert_kenney "impactMetal_medium_000.ogg"  "$ONESHOTS_DIR/dagger-throw.mp3"
convert_kenney "impactMetal_heavy_004.ogg"   "$ONESHOTS_DIR/hammer.mp3"
convert_kenney "impactMetal_heavy_002.ogg"   "$ONESHOTS_DIR/heavy-sword.mp3"
convert_kenney "impactMetal_light_000.ogg"   "$ONESHOTS_DIR/light-sword.mp3"
convert_kenney "impactMetal_medium_004.ogg"  "$ONESHOTS_DIR/metal-clash.mp3"
convert_kenney "impactMetal_heavy_003.ogg"   "$ONESHOTS_DIR/shield-bash.mp3"
convert_kenney "impactMetal_medium_002.ogg"  "$ONESHOTS_DIR/spear.mp3"

echo ""
echo "=== Music Tracks (Kevin MacLeod — CC BY 4.0) ==="
echo "Download from https://incompetech.com/music/royalty-free/music.html"
echo "See SOUNDS.md for the full track list."
echo "Place files in public/sounds/music/"
echo ""
echo "⚠  Remember to add attribution in your app — see SOUNDS.md"
echo ""
echo "Done!"
