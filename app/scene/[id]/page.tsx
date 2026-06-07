'use client';

import { useState, useEffect } from 'react';
import { useParams, useRouter } from 'next/navigation';
import { usePlayer } from '@/context/PlayerContext';
import { getSceneById } from '@/data/scenes';
import { AMBIENCES } from '@/data/ambiences';
import { ONE_SHOTS } from '@/data/oneshots';
import MusicModeSelector from '@/components/scene/MusicModeSelector';
import IntensitySlider from '@/components/scene/IntensitySlider';
import AmbienceList from '@/components/library/AmbienceList';
import OneShotGrid from '@/components/library/OneShotGrid';

type SceneTab = 'ambiences' | 'oneshots';

export default function SceneDetailPage() {
  const params = useParams();
  const router = useRouter();
  const { setScene, activeScene, isPaused, togglePause } = usePlayer();
  const [subTab, setSubTab] = useState<SceneTab>('ambiences');

  const sceneId = typeof params.id === 'string' ? params.id : '';
  const scene = getSceneById(sceneId);

  useEffect(() => {
    if (scene && activeScene?.id !== scene.id) {
      setScene(scene.id);
    }
  }, [scene, activeScene, setScene]);

  if (!scene) {
    return (
      <div className="flex items-center justify-center h-full text-muted text-sm">
        Scene not found.
      </div>
    );
  }

  const totalAmbiences = AMBIENCES.length;
  const totalOneShots = ONE_SHOTS.length;

  return (
    <div className="min-h-screen bg-cream">
      {/* Top bar */}
      <div className="flex items-center gap-3 px-4 pt-4 pb-2">
        <button
          onClick={() => router.back()}
          className="w-9 h-9 rounded-full bg-card flex items-center justify-center text-brown hover:bg-card-active transition-colors"
          aria-label="Back"
        >
          <svg viewBox="0 0 24 24" fill="currentColor" className="w-5 h-5">
            <path d="M20 11H7.83l5.59-5.59L12 4l-8 8 8 8 1.41-1.41L7.83 13H20v-2z" />
          </svg>
        </button>

        <h1 className="flex-1 text-lg font-bold text-brown">{scene.name}</h1>

        <button
          onClick={togglePause}
          className="w-10 h-10 rounded-full bg-dark-btn flex items-center justify-center text-cream shadow transition-transform active:scale-95"
          aria-label={isPaused ? 'Resume' : 'Pause'}
        >
          {isPaused ? (
            <svg viewBox="0 0 24 24" fill="currentColor" className="w-5 h-5 ml-0.5">
              <path d="M8 5v14l11-7z" />
            </svg>
          ) : (
            <svg viewBox="0 0 24 24" fill="currentColor" className="w-5 h-5">
              <path d="M6 19h4V5H6v14zm8-14v14h4V5h-4z" />
            </svg>
          )}
        </button>
      </div>

      {/* Banner */}
      <div
        className="mx-4 rounded-2xl overflow-hidden"
        style={{ background: scene.gradient, height: 200 }}
      >
        {scene.imagePath && (
          // eslint-disable-next-line @next/next/no-img-element
          <img
            src={scene.imagePath}
            alt={scene.name}
            className="w-full h-full object-cover"
            onError={(e) => {
              (e.target as HTMLImageElement).style.display = 'none';
            }}
          />
        )}
      </div>

      {/* Music controls */}
      <div className="px-4 pt-4 space-y-3">
        <div>
          <p className="text-xs font-bold text-muted uppercase tracking-wider mb-2">Music</p>
          <MusicModeSelector />
        </div>
        <IntensitySlider />
      </div>

      {/* Sub tabs */}
      <div className="flex border-b border-card mt-4">
        {(['ambiences', 'oneshots'] as SceneTab[]).map((t) => (
          <button
            key={t}
            onClick={() => setSubTab(t)}
            className={`flex-1 py-3 text-sm font-semibold capitalize tracking-wide transition-colors relative ${
              subTab === t ? 'text-brown' : 'text-muted hover:text-brown-light'
            }`}
          >
            {t === 'ambiences' ? 'Ambiences' : 'One-shots'}
            {subTab === t && (
              <span className="absolute bottom-0 left-0 right-0 h-0.5 bg-accent rounded-full" />
            )}
          </button>
        ))}
      </div>

      {/* Count + content */}
      <div className="pt-3">
        <div className="flex items-center justify-between px-4 mb-3">
          <span className="text-sm font-semibold text-brown">
            {subTab === 'ambiences'
              ? `${totalAmbiences} ambiences`
              : `${totalOneShots} one-shots`}
          </span>
          <button className="text-sm text-accent font-semibold">Manage</button>
        </div>

        {subTab === 'ambiences' && <AmbienceList ambiences={AMBIENCES} categoryFilter={null} />}
        {subTab === 'oneshots' && <OneShotGrid oneShots={ONE_SHOTS} categoryFilter={null} />}
      </div>
    </div>
  );
}
