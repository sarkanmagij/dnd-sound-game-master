import { Scene, SCENE_SECTION_LABELS } from '@/data/scenes';
import SceneCard from './SceneCard';

interface SceneGridProps {
  scenes: Scene[];
  categoryFilter: string | null;
}

export default function SceneGrid({ scenes, categoryFilter }: SceneGridProps) {
  const filtered = categoryFilter
    ? scenes.filter((s) => s.category === categoryFilter)
    : scenes;

  // Group by category
  const grouped = filtered.reduce<Record<string, Scene[]>>((acc, scene) => {
    (acc[scene.category] ??= []).push(scene);
    return acc;
  }, {});

  if (filtered.length === 0) {
    return <p className="text-center text-muted py-16 text-sm">No scenes found.</p>;
  }

  return (
    <div className="px-4 pb-4 space-y-6">
      {Object.entries(grouped).map(([cat, group]) => (
        <div key={cat}>
          <h2 className="text-base font-bold text-brown mb-3">
            {SCENE_SECTION_LABELS[cat as Scene['category']]}
          </h2>
          <div className="grid grid-cols-2 sm:grid-cols-3 md:grid-cols-4 lg:grid-cols-5 gap-3">
            {group.map((scene) => (
              <SceneCard key={scene.id} scene={scene} />
            ))}
          </div>
        </div>
      ))}
    </div>
  );
}
