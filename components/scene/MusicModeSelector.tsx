'use client';

import { usePlayer } from '@/context/PlayerContext';
import { MusicMode } from '@/data/scenes';

const MODES: { id: MusicMode; label: string }[] = [
  { id: 'off', label: 'Off' },
  { id: 'explore', label: 'Explore' },
  { id: 'combat', label: 'Combat' },
  { id: 'victory', label: 'Victory' },
];

export default function MusicModeSelector() {
  const { musicMode, setMusicMode } = usePlayer();

  return (
    <div className="flex rounded-2xl overflow-hidden bg-[#f0d8ba] p-1 gap-1">
      {MODES.map(({ id, label }) => (
        <button
          key={id}
          onClick={() => setMusicMode(id)}
          className={`flex-1 py-2.5 text-sm font-semibold rounded-xl transition-all ${
            musicMode === id
              ? 'bg-accent text-cream shadow'
              : 'text-brown hover:text-brown bg-transparent'
          }`}
        >
          {label}
        </button>
      ))}
    </div>
  );
}
