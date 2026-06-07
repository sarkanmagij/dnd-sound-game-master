import { AMBIENCE_FADE_MS, INTENSITY_FADE_MS, MUSIC_FADE_MS } from './constants';

type HowlInstance = {
  play: () => number;
  stop: (id?: number) => void;
  pause: (id?: number) => void;
  playing: (id?: number) => boolean;
  volume: (vol?: number, id?: number) => number;
  fade: (from: number, to: number, duration: number, id?: number) => void;
  unload: () => void;
  on: (event: string, fn: () => void, id?: number) => void;
};

type HowlConstructor = new (options: {
  src: string[];
  loop?: boolean;
  volume?: number;
  html5?: boolean;
  onloaderror?: () => void;
}) => HowlInstance;

function getHowl(): HowlConstructor | null {
  if (typeof window === 'undefined') return null;
  try {
    // eslint-disable-next-line @typescript-eslint/no-require-imports
    return require('howler').Howl as HowlConstructor;
  } catch {
    return null;
  }
}

class AudioManager {
  private musicHowl: HowlInstance | null = null;
  private musicSrc = '';
  private musicTargetVolume = 0;
  private ambienceHowls = new Map<string, HowlInstance>();
  private paused = false;

  playMusic(src: string, volume: number) {
    const Howl = getHowl();
    if (!Howl) return;

    if (src === this.musicSrc && this.musicHowl?.playing()) {
      this.musicHowl.fade(this.musicHowl.volume(), volume, INTENSITY_FADE_MS);
      this.musicTargetVolume = volume;
      return;
    }

    const prev = this.musicHowl;
    if (prev) {
      prev.fade(prev.volume(), 0, MUSIC_FADE_MS);
      setTimeout(() => prev.stop(), MUSIC_FADE_MS + 100);
    }

    this.musicSrc = src;
    this.musicTargetVolume = volume;
    const howl = new Howl({ src: [src], loop: true, volume: 0, onloaderror: () => {} });
    this.musicHowl = howl;
    howl.play();
    if (!this.paused) howl.fade(0, volume, MUSIC_FADE_MS);
  }

  stopMusic() {
    if (!this.musicHowl) return;
    const howl = this.musicHowl;
    this.musicHowl = null;
    this.musicSrc = '';
    howl.fade(howl.volume(), 0, MUSIC_FADE_MS);
    setTimeout(() => howl.stop(), MUSIC_FADE_MS + 100);
  }

  setMusicVolume(volume: number) {
    this.musicTargetVolume = volume;
    if (this.musicHowl && !this.paused) {
      this.musicHowl.fade(this.musicHowl.volume(), volume, INTENSITY_FADE_MS);
    }
  }

  playAmbience(id: string, src: string, volume: number) {
    const Howl = getHowl();
    if (!Howl) return;
    if (this.ambienceHowls.has(id)) return;

    const howl = new Howl({ src: [src], loop: true, volume: 0, onloaderror: () => {} });
    this.ambienceHowls.set(id, howl);
    howl.play();
    if (!this.paused) howl.fade(0, volume, AMBIENCE_FADE_MS);
  }

  stopAmbience(id: string) {
    const howl = this.ambienceHowls.get(id);
    if (!howl) return;
    this.ambienceHowls.delete(id);
    howl.fade(howl.volume(), 0, AMBIENCE_FADE_MS);
    setTimeout(() => { howl.stop(); howl.unload(); }, AMBIENCE_FADE_MS + 100);
  }

  setAmbienceVolume(id: string, volume: number) {
    const howl = this.ambienceHowls.get(id);
    if (howl && !this.paused) {
      howl.fade(howl.volume(), volume, INTENSITY_FADE_MS);
    }
  }

  playOneShot(src: string) {
    const Howl = getHowl();
    if (!Howl) return;
    const howl = new Howl({ src: [src], volume: 1, onloaderror: () => {} });
    howl.play();
  }

  pause() {
    this.paused = true;
    if (this.musicHowl) {
      this.musicHowl.fade(this.musicHowl.volume(), 0, AMBIENCE_FADE_MS);
      setTimeout(() => this.musicHowl?.pause(), AMBIENCE_FADE_MS + 100);
    }
    this.ambienceHowls.forEach((howl) => {
      howl.fade(howl.volume(), 0, AMBIENCE_FADE_MS);
      setTimeout(() => howl.pause(), AMBIENCE_FADE_MS + 100);
    });
  }

  resume() {
    this.paused = false;
    if (this.musicHowl) {
      this.musicHowl.play();
      this.musicHowl.fade(0, this.musicTargetVolume, AMBIENCE_FADE_MS);
    }
    this.ambienceHowls.forEach((howl, id) => {
      howl.play();
    });
  }

  stopAll() {
    this.stopMusic();
    [...this.ambienceHowls.keys()].forEach((id) => this.stopAmbience(id));
  }

  isPaused() {
    return this.paused;
  }
}

let _audioManager: AudioManager | null = null;

export function getAudioManager(): AudioManager {
  if (!_audioManager) _audioManager = new AudioManager();
  return _audioManager;
}
