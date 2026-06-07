import { Ambience, AMBIENCE_CATEGORIES } from '@/data/ambiences';
import AmbienceItem from './AmbienceItem';

interface AmbienceListProps {
  ambiences: Ambience[];
  categoryFilter: string | null;
}

export default function AmbienceList({ ambiences, categoryFilter }: AmbienceListProps) {
  const filtered = categoryFilter
    ? ambiences.filter((a) => a.category === categoryFilter)
    : ambiences;

  // Group by category preserving display order
  const grouped = AMBIENCE_CATEGORIES.reduce<Record<string, Ambience[]>>((acc, cat) => {
    const items = filtered.filter((a) => a.category === cat.id);
    if (items.length > 0) acc[cat.id] = items;
    return acc;
  }, {});

  if (filtered.length === 0) {
    return <p className="text-center text-muted py-16 text-sm">No ambiences found.</p>;
  }

  return (
    <div className="px-4 pb-4 space-y-4">
      {Object.entries(grouped).map(([catId, items]) => {
        const catLabel = AMBIENCE_CATEGORIES.find((c) => c.id === catId)?.label ?? catId;
        return (
          <div key={catId}>
            <h2 className="text-base font-bold text-brown mb-2">{catLabel}</h2>
            <div className="space-y-2">
              {items.map((ambience) => (
                <AmbienceItem key={ambience.id} ambience={ambience} />
              ))}
            </div>
          </div>
        );
      })}
    </div>
  );
}
