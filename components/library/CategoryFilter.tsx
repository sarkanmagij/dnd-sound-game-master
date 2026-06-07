'use client';

interface CategoryFilterProps {
  categories: { id: string; label: string }[];
  active: string | null;
  onSelect: (id: string | null) => void;
}

export default function CategoryFilter({ categories, active, onSelect }: CategoryFilterProps) {
  return (
    <div className="flex gap-2 px-4 py-3 overflow-x-auto no-scrollbar">
      {categories.map(({ id, label }) => (
        <button
          key={id}
          onClick={() => onSelect(active === id ? null : id)}
          className={`shrink-0 px-4 py-1.5 rounded-full text-sm font-medium transition-colors border ${
            active === id
              ? 'bg-accent text-cream border-accent'
              : 'bg-cream text-brown border-card hover:border-accent-dark'
          }`}
        >
          {label}
        </button>
      ))}
    </div>
  );
}
