'use client';

import Link from 'next/link';
import { usePlayer } from '@/context/PlayerContext';

export default function NowPlayingBar() {
  const { activeScene, isPaused, togglePause } = usePlayer();

  if (!activeScene) return null;

  return (
    <div className="fixed bottom-14 md:bottom-0 left-0 right-0 md:left-16 z-20 flex items-center gap-3 px-4 py-2 bg-card border-t border-[#d4b896] shadow-lg">
      {/* Thumbnail */}
      <Link href={`/scene/${activeScene.id}`} className="shrink-0">
        <div
          className="w-12 h-12 rounded-xl overflow-hidden"
          style={{ background: activeScene.gradient }}
        />
      </Link>

      {/* Info */}
      <Link href={`/scene/${activeScene.id}`} className="flex-1 min-w-0">
        <p className="text-[10px] text-muted font-medium uppercase tracking-wide">Now Playing</p>
        <p className="text-brown font-semibold text-sm truncate">{activeScene.name}</p>
      </Link>

      {/* Pause / Play */}
      <button
        onClick={togglePause}
        className="shrink-0 w-10 h-10 rounded-full bg-dark-btn flex items-center justify-center text-cream shadow transition-transform active:scale-95"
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
  );
}
