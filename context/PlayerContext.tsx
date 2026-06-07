'use client';

import React, { createContext, useCallback, useContext, useState } from 'react';
import { getAudioManager } from '@/lib/audioManager';
import { INTENSITY_VOLUME, MUSIC_INTENSITY_VOLUME } from '@/lib/constants';
import { getSceneById, MusicMode, Scene } from '@/data/scenes';
import { getAmbienceById } from '@/data/ambiences';
import { getOneShotById } from '@/data/oneshots';

export type IntensityLevel = 1 | 2 | 3;

interface PlayerState {
  activeScene: Scene | null;
  musicMode: MusicMode;
  musicIntensity: IntensityLevel;
  activeAmbiences: Record<string, IntensityLevel>;
  isPaused: boolean;
}

interface PlayerContextValue extends PlayerState {
  setScene: (sceneId: string) => void;
  setMusicMode: (mode: MusicMode) => void;
  setMusicIntensity: (level: IntensityLevel) => void;
  toggleAmbience: (id: string, level: IntensityLevel) => void;
  playOneShot: (id: string) => void;
  togglePause: () => void;
}

const PlayerContext = createContext<PlayerContextValue | null>(null);

export function PlayerProvider({ children }: { children: React.ReactNode }) {
  const [state, setState] = useState<PlayerState>({
    activeScene: null,
    musicMode: 'explore',
    musicIntensity: 2,
    activeAmbiences: {},
    isPaused: false,
  });

  const setScene = useCallback((sceneId: string) => {
    const scene = getSceneById(sceneId);
    if (!scene) return;
    const am = getAudioManager();

    setState((prev) => {
      const mode: Exclude<MusicMode, 'off'> =
        prev.musicMode === 'off' ? 'explore' : prev.musicMode;
      {
        const src = scene.musicTracks[mode];
        am.playMusic(src, MUSIC_INTENSITY_VOLUME[prev.musicIntensity]);
      }
      // Stop ambiences from the previous scene that are still playing
      Object.keys(prev.activeAmbiences).forEach((id) => am.stopAmbience(id));
      return {
        ...prev,
        activeScene: scene,
        musicMode: mode as MusicMode,
        activeAmbiences: {},
        isPaused: false,
      };
    });
  }, []);

  const setMusicMode = useCallback((mode: MusicMode) => {
    setState((prev) => {
      const am = getAudioManager();
      if (mode === 'off') {
        am.stopMusic();
      } else if (prev.activeScene) {
        const src = prev.activeScene.musicTracks[mode];
        am.playMusic(src, MUSIC_INTENSITY_VOLUME[prev.musicIntensity]);
      }
      return { ...prev, musicMode: mode };
    });
  }, []);

  const setMusicIntensity = useCallback((level: IntensityLevel) => {
    setState((prev) => {
      getAudioManager().setMusicVolume(MUSIC_INTENSITY_VOLUME[level]);
      return { ...prev, musicIntensity: level };
    });
  }, []);

  const toggleAmbience = useCallback((id: string, level: IntensityLevel) => {
    const ambience = getAmbienceById(id);
    if (!ambience) return;
    const am = getAudioManager();

    setState((prev) => {
      const current = prev.activeAmbiences[id];
      const next = { ...prev.activeAmbiences };

      if (current === level) {
        // Same level tapped — deactivate
        am.stopAmbience(id);
        delete next[id];
      } else if (current !== undefined) {
        // Different level tapped — change volume
        am.setAmbienceVolume(id, INTENSITY_VOLUME[level]);
        next[id] = level;
      } else {
        // Not active — start
        am.playAmbience(id, ambience.filePath, INTENSITY_VOLUME[level]);
        next[id] = level;
      }

      return { ...prev, activeAmbiences: next };
    });
  }, []);

  const playOneShot = useCallback((id: string) => {
    const oneShot = getOneShotById(id);
    if (!oneShot) return;
    getAudioManager().playOneShot(oneShot.filePath);
  }, []);

  const togglePause = useCallback(() => {
    setState((prev) => {
      const am = getAudioManager();
      if (prev.isPaused) {
        am.resume();
      } else {
        am.pause();
      }
      return { ...prev, isPaused: !prev.isPaused };
    });
  }, []);

  return (
    <PlayerContext.Provider
      value={{ ...state, setScene, setMusicMode, setMusicIntensity, toggleAmbience, playOneShot, togglePause }}
    >
      {children}
    </PlayerContext.Provider>
  );
}

export function usePlayer(): PlayerContextValue {
  const ctx = useContext(PlayerContext);
  if (!ctx) throw new Error('usePlayer must be used inside PlayerProvider');
  return ctx;
}
