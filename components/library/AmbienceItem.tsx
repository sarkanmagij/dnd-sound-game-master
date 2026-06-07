'use client';

import { usePlayer, IntensityLevel } from '@/context/PlayerContext';
import { Ambience } from '@/data/ambiences';

interface AmbienceItemProps {
  ambience: Ambience;
}

const LEVELS: IntensityLevel[] = [1, 2, 3];

export default function AmbienceItem({ ambience }: AmbienceItemProps) {
  const { activeAmbiences, toggleAmbience } = usePlayer();
  const activeLevel = activeAmbiences[ambience.id];

  return (
    <div
      className={`flex items-center gap-3 px-4 py-3 rounded-xl transition-colors ${
        activeLevel ? 'bg-card-active' : 'bg-card'
      }`}
    >
      <div className="w-10 h-10 shrink-0 rounded-full bg-icon-bg flex items-center justify-center text-xl">
        {ambience.icon}
      </div>
      <span className="flex-1 font-medium text-brown text-sm">{ambience.name}</span>
      <div className="flex gap-1">
        {LEVELS.map((level) => (
          <button
            key={level}
            onClick={() => toggleAmbience(ambience.id, level)}
            className={`w-9 h-8 rounded-lg text-xs font-bold transition-colors border ${
              activeLevel === level
                ? 'bg-accent text-cream border-accent'
                : 'bg-cream text-brown border-[#d4b896] hover:border-accent'
            }`}
            aria-label={`Intensity ${level}`}
          >
            {'I'.repeat(level)}
          </button>
        ))}
      </div>
    </div>
  );
}
