'use client';

import { usePlayer, IntensityLevel } from '@/context/PlayerContext';

const SNAP_POINTS: IntensityLevel[] = [1, 2, 3];

export default function IntensitySlider() {
  const { musicIntensity, setMusicIntensity } = usePlayer();

  return (
    <div className="flex items-center gap-3">
      <span className="text-sm font-semibold text-brown w-16">Intensity</span>
      <div className="relative flex-1 flex items-center h-8">
        {/* Track */}
        <div className="absolute inset-x-0 h-1 bg-[#d4b896] rounded-full" />
        {/* Fill */}
        <div
          className="absolute left-0 h-1 bg-accent rounded-full transition-all"
          style={{ width: `${((musicIntensity - 1) / 2) * 100}%` }}
        />
        {/* Snap dots */}
        {SNAP_POINTS.map((pt) => (
          <button
            key={pt}
            onClick={() => setMusicIntensity(pt)}
            className={`absolute w-3 h-3 rounded-full border-2 transition-all z-10 ${
              musicIntensity >= pt
                ? 'bg-accent border-accent'
                : 'bg-cream border-[#d4b896]'
            }`}
            style={{ left: `calc(${((pt - 1) / 2) * 100}% - 6px)` }}
            aria-label={`Intensity ${pt}`}
          />
        ))}
        {/* Invisible range for drag */}
        <input
          type="range"
          min={1}
          max={3}
          step={1}
          value={musicIntensity}
          onChange={(e) => setMusicIntensity(Number(e.target.value) as IntensityLevel)}
          className="absolute inset-0 w-full opacity-0 cursor-pointer z-20"
        />
      </div>
    </div>
  );
}
