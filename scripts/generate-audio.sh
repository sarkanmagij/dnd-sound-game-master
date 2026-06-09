#!/usr/bin/env bash
# Generates placeholder audio files using ffmpeg.
# These give the app functional audio while you source real recordings.
set -e

MUSIC="public/sounds/music"
AMB="public/sounds/ambiences"
SFX="public/sounds/oneshots"
mkdir -p "$MUSIC" "$AMB" "$SFX"

ff() {
  local dest="$1"; shift
  [ -f "$dest" ] && { echo "  ✓ exists: $dest"; return; }
  ffmpeg -hide_banner -loglevel error "$@" -y "$dest"
  echo "  ✓ $dest"
}

# ── MUSIC (30s looping tones — vary by mood) ─────────────────────────────────

echo "=== Music ==="

# Helper: explore = calm (110Hz), combat = tense (220Hz bpm pulse), victory = bright chord
mk_explore() { ff "$1" -f lavfi -i "anoisesrc=c=brown:d=30:a=0.25" -af "lowpass=f=600,volume=1.8" -c:a libmp3lame -b:a 96k; }
mk_combat()  { ff "$1" -f lavfi -i "anoisesrc=c=white:d=30:a=0.15" -af "highpass=f=200,lowpass=f=2000" -c:a libmp3lame -b:a 96k; }
mk_victory() { ff "$1" -f lavfi -i "sine=frequency=440:duration=5" -af "afade=t=out:st=4:d=1" -c:a libmp3lame -b:a 96k; }

for scene in town city village tavern dark-streets springvale mountains plains \
             forest cave ancient-grove swamp graveyard dungeon-entrance \
             dungeon-corridor dungeon-lair dwarven-kingdom; do
  mk_explore "$MUSIC/${scene}-explore.mp3"
  mk_combat  "$MUSIC/${scene}-combat.mp3"
  mk_victory "$MUSIC/${scene}-victory.mp3"
done

# ── AMBIENCES (10s loops) ─────────────────────────────────────────────────────

echo ""
echo "=== Ambiences ==="

# wind: high-pass white noise
ff "$AMB/wind.mp3"           -f lavfi -i "anoisesrc=c=white:d=10:a=0.2" -af "highpass=f=1000,lowpass=f=4000" -c:a libmp3lame -b:a 64k
# rain: pink noise
ff "$AMB/rain.mp3"           -f lavfi -i "anoisesrc=c=pink:d=10:a=0.3" -c:a libmp3lame -b:a 64k
# thunder: low rumble burst
ff "$AMB/thunder.mp3"        -f lavfi -i "anoisesrc=c=brown:d=10:a=0.5" -af "lowpass=f=200,volume=3" -c:a libmp3lame -b:a 64k
# river: mid-band noise
ff "$AMB/river.mp3"          -f lavfi -i "anoisesrc=c=pink:d=10:a=0.25" -af "bandpass=f=800:width_type=h:w=600" -c:a libmp3lame -b:a 64k
# waterfall: broader rushing sound
ff "$AMB/waterfall.mp3"      -f lavfi -i "anoisesrc=c=white:d=10:a=0.3" -af "bandpass=f=1200:width_type=h:w=2000" -c:a libmp3lame -b:a 64k
# waves: slow low noise
ff "$AMB/waves.mp3"          -f lavfi -i "anoisesrc=c=brown:d=10:a=0.3" -af "lowpass=f=400" -c:a libmp3lame -b:a 64k
# campfire: brown crackle
ff "$AMB/campfire.mp3"       -f lavfi -i "anoisesrc=c=brown:d=10:a=0.35" -c:a libmp3lame -b:a 64k
# location: generic nature
ff "$AMB/location.mp3"       -f lavfi -i "anoisesrc=c=pink:d=10:a=0.2" -af "lowpass=f=1500" -c:a libmp3lame -b:a 64k
# whispers: very quiet white
ff "$AMB/whispers.mp3"       -f lavfi -i "anoisesrc=c=white:d=10:a=0.05" -af "lowpass=f=600" -c:a libmp3lame -b:a 64k
# clock: 1Hz tick pulse
ff "$AMB/clock.mp3"          -f lavfi -i "sine=f=800:d=10" -af "aeval='sin(2*PI*800*t)*if(gt(mod(t,1),0.95),1,0)':c=stereo" -c:a libmp3lame -b:a 64k 2>/dev/null || \
  ff "$AMB/clock.mp3"        -f lavfi -i "anoisesrc=c=white:d=10:a=0.1" -af "highpass=f=2000" -c:a libmp3lame -b:a 64k
# alarm: bright tone
ff "$AMB/alarm.mp3"          -f lavfi -i "sine=f=880:d=10" -af "tremolo=f=2:d=0.8" -c:a libmp3lame -b:a 64k
# maniacal-laughter: mid noise
ff "$AMB/maniacal-laughter.mp3" -f lavfi -i "anoisesrc=c=pink:d=10:a=0.2" -af "bandpass=f=600:width_type=h:w=400" -c:a libmp3lame -b:a 64k
# crowd: low murmur
ff "$AMB/crowd.mp3"          -f lavfi -i "anoisesrc=c=pink:d=10:a=0.3" -af "lowpass=f=800" -c:a libmp3lame -b:a 64k
# fistfight: mid thud noise
ff "$AMB/fistfight.mp3"      -f lavfi -i "anoisesrc=c=brown:d=10:a=0.4" -af "bandpass=f=300:width_type=h:w=300" -c:a libmp3lame -b:a 64k
# weapon-fighting: metallic white
ff "$AMB/weapon-fighting.mp3" -f lavfi -i "anoisesrc=c=white:d=10:a=0.2" -af "highpass=f=800,lowpass=f=6000" -c:a libmp3lame -b:a 64k
# heartbeat: 60bpm low pulse
ff "$AMB/heartbeat.mp3"      -f lavfi -i "sine=f=60:d=10" -af "lowpass=f=100,tremolo=f=1:d=0.9" -c:a libmp3lame -b:a 64k
# dungeon-drip: sparse pink
ff "$AMB/dungeon-drip.mp3"   -f lavfi -i "anoisesrc=c=pink:d=10:a=0.05" -af "lowpass=f=300" -c:a libmp3lame -b:a 64k
# creaking-door: slow brown
ff "$AMB/creaking-door.mp3"  -f lavfi -i "anoisesrc=c=brown:d=10:a=0.3" -af "bandpass=f=400:width_type=h:w=200" -c:a libmp3lame -b:a 64k
# tavern-crowd: warm murmur
ff "$AMB/tavern-crowd.mp3"   -f lavfi -i "anoisesrc=c=pink:d=10:a=0.25" -af "lowpass=f=1000" -c:a libmp3lame -b:a 64k
# market-chatter: bright crowd
ff "$AMB/market-chatter.mp3" -f lavfi -i "anoisesrc=c=pink:d=10:a=0.3" -af "bandpass=f=1000:width_type=h:w=1500" -c:a libmp3lame -b:a 64k
# church-choir: 440Hz tone
ff "$AMB/church-choir.mp3"   -f lavfi -i "sine=f=440:d=10" -af "tremolo=f=0.3:d=0.2" -c:a libmp3lame -b:a 64k
# fireplace: warm brown
ff "$AMB/fireplace.mp3"      -f lavfi -i "anoisesrc=c=brown:d=10:a=0.35" -c:a libmp3lame -b:a 64k
# machinery: mechanical hum
ff "$AMB/machinery.mp3"      -f lavfi -i "sine=f=100:d=10" -af "vibrato=f=8:d=0.05" -c:a libmp3lame -b:a 64k

# ── ONE-SHOTS (0.8s punchy effects) ──────────────────────────────────────────

echo ""
echo "=== One-shots ==="

sfx_boom()  { ff "$1" -f lavfi -i "anoisesrc=c=brown:d=0.8:a=0.8" -af "lowpass=f=300,afade=t=out:st=0.2:d=0.6" -c:a libmp3lame -b:a 96k; }
sfx_crack() { ff "$1" -f lavfi -i "anoisesrc=c=white:d=0.3:a=0.6" -af "highpass=f=400,afade=t=out:st=0.1:d=0.2" -c:a libmp3lame -b:a 96k; }
sfx_magic() { ff "$1" -f lavfi -i "sine=f=${2:-660}:d=0.6" -af "tremolo=f=8:d=0.5,afade=t=out:st=0.4:d=0.2" -c:a libmp3lame -b:a 96k; }
sfx_metal() { ff "$1" -f lavfi -i "anoisesrc=c=white:d=0.5:a=0.4" -af "highpass=f=1000,lowpass=f=8000,afade=t=out:st=0.2:d=0.3" -c:a libmp3lame -b:a 96k; }
sfx_tone()  { ff "$1" -f lavfi -i "sine=f=${2:-440}:d=0.5" -af "afade=t=out:st=0.3:d=0.2" -c:a libmp3lame -b:a 96k; }

sfx_boom  "$SFX/explosion.mp3"
sfx_boom  "$SFX/boom.mp3"
sfx_crack "$SFX/body-fall.mp3"
sfx_crack "$SFX/splash.mp3"

sfx_tone  "$SFX/bell.mp3"      880
sfx_crack "$SFX/pour.mp3"
sfx_tone  "$SFX/cheers.mp3"    550
sfx_crack "$SFX/mockery.mp3"

sfx_metal "$SFX/axe.mp3"
sfx_metal "$SFX/club.mp3"
sfx_metal "$SFX/dagger-throw.mp3"
sfx_metal "$SFX/hammer.mp3"
sfx_metal "$SFX/heavy-sword.mp3"
sfx_metal "$SFX/light-sword.mp3"
sfx_metal "$SFX/metal-clash.mp3"
sfx_metal "$SFX/shield-bash.mp3"
sfx_metal "$SFX/spear.mp3"
sfx_crack "$SFX/arrow.mp3"
sfx_crack "$SFX/bow-draw.mp3"
sfx_crack "$SFX/crossbow-kill.mp3"

sfx_magic "$SFX/abjure.mp3"    330
sfx_magic "$SFX/air.mp3"       660
sfx_magic "$SFX/chrono.mp3"    523
sfx_magic "$SFX/conjure.mp3"   440
sfx_magic "$SFX/divine.mp3"    880
sfx_magic "$SFX/earth.mp3"     220
sfx_magic "$SFX/enchant.mp3"   550
sfx_magic "$SFX/evoke.mp3"     660
sfx_magic "$SFX/fire.mp3"      415
sfx_magic "$SFX/ice.mp3"       700
sfx_magic "$SFX/illude.mp3"    494
sfx_magic "$SFX/lightning.mp3" 770
sfx_magic "$SFX/necro.mp3"     196
sfx_magic "$SFX/transmute.mp3" 587
sfx_magic "$SFX/water.mp3"     622

sfx_crack "$SFX/wolf.mp3"
sfx_boom  "$SFX/rock-door.mp3"

echo ""
echo "Done! $(find "$MUSIC" "$AMB" "$SFX" -name '*.mp3' | wc -l | tr -d ' ') MP3 files generated."
