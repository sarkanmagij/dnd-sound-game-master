'use client';

import { useState } from 'react';
import { usePlayer } from '@/context/PlayerContext';
import { OneShot } from '@/data/oneshots';

interface OneShotButtonProps {
  oneShot: OneShot;
}

export default function OneShotButton({ oneShot }: OneShotButtonProps) {
  const { playOneShot } = usePlayer();
  const [flash, setFlash] = useState(false);

  function handlePlay() {
    playOneShot(oneShot.id);
    setFlash(true);
    setTimeout(() => setFlash(false), 200);
  }

  return (
    <button
      onClick={handlePlay}
      className={`flex flex-col items-center gap-1 p-2 rounded-2xl transition-colors active:scale-95 ${
        flash ? 'bg-card-active' : 'hover:bg-card'
      }`}
    >
      <div className="w-14 h-14 rounded-full bg-icon-bg flex items-center justify-center text-2xl">
        {oneShot.icon}
      </div>
      <span className="text-[10px] font-semibold text-brown text-center leading-tight max-w-[64px] truncate">
        {oneShot.name}
      </span>
    </button>
  );
}
