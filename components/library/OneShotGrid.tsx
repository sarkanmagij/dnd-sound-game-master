import { OneShot, ONE_SHOT_CATEGORIES } from '@/data/oneshots';
import OneShotButton from './OneShotButton';

interface OneShotGridProps {
  oneShots: OneShot[];
  categoryFilter: string | null;
}

const CATEGORY_LABELS: Record<string, string> = {
  impacts: 'Impacts',
  people: 'People',
  magic: 'Magic',
  weapons: 'Weapons',
  creatures: 'Creatures & Monsters',
  objects: 'Objects',
};

export default function OneShotGrid({ oneShots, categoryFilter }: OneShotGridProps) {
  const filtered = categoryFilter
    ? oneShots.filter((o) => o.category === categoryFilter)
    : oneShots;

  const grouped = ONE_SHOT_CATEGORIES.reduce<Record<string, OneShot[]>>((acc, cat) => {
    const items = filtered.filter((o) => o.category === cat.id);
    if (items.length > 0) acc[cat.id] = items;
    return acc;
  }, {});

  if (filtered.length === 0) {
    return <p className="text-center text-muted py-16 text-sm">No one-shots found.</p>;
  }

  return (
    <div className="px-2 pb-4 space-y-4">
      {Object.entries(grouped).map(([catId, items]) => (
        <div key={catId}>
          <h2 className="text-base font-bold text-brown mb-2 px-2">
            {CATEGORY_LABELS[catId] ?? catId}
          </h2>
          <div className="grid grid-cols-4 sm:grid-cols-5 lg:grid-cols-6 gap-1">
            {items.map((oneShot) => (
              <OneShotButton key={oneShot.id} oneShot={oneShot} />
            ))}
          </div>
        </div>
      ))}
    </div>
  );
}
