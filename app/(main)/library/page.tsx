'use client';

import { useState } from 'react';
import TabBar, { LibraryTab } from '@/components/nav/TabBar';
import CategoryFilter from '@/components/library/CategoryFilter';
import SceneGrid from '@/components/library/SceneGrid';
import AmbienceList from '@/components/library/AmbienceList';
import OneShotGrid from '@/components/library/OneShotGrid';
import { SCENES } from '@/data/scenes';
import { AMBIENCES, AMBIENCE_CATEGORIES } from '@/data/ambiences';
import { ONE_SHOTS, ONE_SHOT_CATEGORIES } from '@/data/oneshots';

const SCENE_FILTER_CATEGORIES = [
  { id: 'fantasy', label: 'Fantasy' },
  { id: 'horror', label: 'Dark' },
  { id: 'sci-fi', label: 'Sci-Fi' },
];

export default function LibraryPage() {
  const [tab, setTab] = useState<LibraryTab>('scenes');
  const [filter, setFilter] = useState<string | null>(null);

  function handleTabChange(newTab: LibraryTab) {
    setTab(newTab);
    setFilter(null);
  }

  const filterCategories =
    tab === 'scenes'
      ? SCENE_FILTER_CATEGORIES
      : tab === 'ambiences'
      ? AMBIENCE_CATEGORIES
      : ONE_SHOT_CATEGORIES;

  return (
    <div className="flex flex-col min-h-full bg-cream">
      {/* Header */}
      <div className="sticky top-0 z-10 bg-cream">
        <div className="flex items-center justify-between px-4 pt-4 pb-1">
          <div className="flex items-center gap-2">
            <span className="text-2xl">🎵</span>
            <h1 className="text-xl font-bold text-brown">D&D Soundboard</h1>
          </div>
        </div>
        <TabBar active={tab} onChange={handleTabChange} />
        <CategoryFilter categories={filterCategories} active={filter} onSelect={setFilter} />
      </div>

      {/* Content */}
      <div className="flex-1 pt-2">
        {tab === 'scenes' && <SceneGrid scenes={SCENES} categoryFilter={filter} />}
        {tab === 'ambiences' && <AmbienceList ambiences={AMBIENCES} categoryFilter={filter} />}
        {tab === 'oneshots' && <OneShotGrid oneShots={ONE_SHOTS} categoryFilter={filter} />}
      </div>
    </div>
  );
}
