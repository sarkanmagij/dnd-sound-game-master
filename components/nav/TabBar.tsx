'use client';

export type LibraryTab = 'scenes' | 'ambiences' | 'oneshots';

const TABS: { id: LibraryTab; label: string }[] = [
  { id: 'scenes', label: 'Scenes' },
  { id: 'ambiences', label: 'Ambiences' },
  { id: 'oneshots', label: 'One-shots' },
];

interface TabBarProps {
  active: LibraryTab;
  onChange: (tab: LibraryTab) => void;
}

export default function TabBar({ active, onChange }: TabBarProps) {
  return (
    <div className="flex border-b border-card bg-cream">
      {TABS.map(({ id, label }) => (
        <button
          key={id}
          onClick={() => onChange(id)}
          className={`flex-1 py-3 text-sm font-semibold tracking-wide transition-colors relative ${
            active === id ? 'text-brown' : 'text-muted hover:text-brown-light'
          }`}
        >
          {label}
          {active === id && (
            <span className="absolute bottom-0 left-0 right-0 h-0.5 bg-accent rounded-full" />
          )}
        </button>
      ))}
    </div>
  );
}
