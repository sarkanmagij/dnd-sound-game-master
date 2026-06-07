'use client';

import Link from 'next/link';
import { usePlayer } from '@/context/PlayerContext';
import { Scene } from '@/data/scenes';

interface SceneCardProps {
  scene: Scene;
}

export default function SceneCard({ scene }: SceneCardProps) {
  const { setScene, activeScene } = usePlayer();
  const isActive = activeScene?.id === scene.id;

  return (
    <Link
      href={`/scene/${scene.id}`}
      onClick={() => setScene(scene.id)}
      className="flex flex-col gap-1 group"
    >
      <div
        className={`aspect-square rounded-2xl overflow-hidden transition-transform group-active:scale-95 ${
          isActive ? 'ring-2 ring-accent ring-offset-2 ring-offset-cream' : ''
        }`}
        style={{ background: scene.gradient }}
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
      <p className="text-center text-xs font-semibold text-brown truncate">{scene.name}</p>
    </Link>
  );
}
