export type MusicMode = 'off' | 'explore' | 'combat' | 'victory';

export interface Scene {
  id: string;
  name: string;
  category: 'fantasy' | 'sci-fi' | 'horror';
  gradient: string;
  imagePath?: string;
  musicTracks: Record<Exclude<MusicMode, 'off'>, string>;
}

export const SCENES: Scene[] = [
  {
    id: 'town',
    name: 'Town',
    category: 'fantasy',
    gradient: 'linear-gradient(135deg, #4a5568 0%, #718096 50%, #4a5568 100%)',
    imagePath: '/images/scenes/town.svg',
    musicTracks: {
      explore: '/sounds/music/town-explore.mp3',
      combat: '/sounds/music/town-combat.mp3',
      victory: '/sounds/music/town-victory.mp3',
    },
  },
  {
    id: 'city',
    name: 'City',
    category: 'fantasy',
    gradient: 'linear-gradient(135deg, #2d3748 0%, #4a5568 50%, #2d3748 100%)',
    imagePath: '/images/scenes/city.svg',
    musicTracks: {
      explore: '/sounds/music/city-explore.mp3',
      combat: '/sounds/music/city-combat.mp3',
      victory: '/sounds/music/city-victory.mp3',
    },
  },
  {
    id: 'village',
    name: 'Village',
    category: 'fantasy',
    gradient: 'linear-gradient(135deg, #48bb78 0%, #38a169 50%, #276749 100%)',
    imagePath: '/images/scenes/village.svg',
    musicTracks: {
      explore: '/sounds/music/village-explore.mp3',
      combat: '/sounds/music/village-combat.mp3',
      victory: '/sounds/music/village-victory.mp3',
    },
  },
  {
    id: 'tavern',
    name: 'Tavern',
    category: 'fantasy',
    gradient: 'linear-gradient(135deg, #7b341e 0%, #c05621 50%, #9c4221 100%)',
    imagePath: '/images/scenes/tavern.svg',
    musicTracks: {
      explore: '/sounds/music/tavern-explore.mp3',
      combat: '/sounds/music/tavern-combat.mp3',
      victory: '/sounds/music/tavern-victory.mp3',
    },
  },
  {
    id: 'dark-streets',
    name: 'Dark Streets',
    category: 'fantasy',
    gradient: 'linear-gradient(135deg, #1a202c 0%, #2d3748 50%, #1a202c 100%)',
    imagePath: '/images/scenes/dark-streets.svg',
    musicTracks: {
      explore: '/sounds/music/dark-streets-explore.mp3',
      combat: '/sounds/music/dark-streets-combat.mp3',
      victory: '/sounds/music/dark-streets-victory.mp3',
    },
  },
  {
    id: 'springvale',
    name: 'Springvale',
    category: 'fantasy',
    gradient: 'linear-gradient(135deg, #bee3f8 0%, #90cdf4 30%, #63b3ed 100%)',
    imagePath: '/images/scenes/springvale.svg',
    musicTracks: {
      explore: '/sounds/music/springvale-explore.mp3',
      combat: '/sounds/music/springvale-combat.mp3',
      victory: '/sounds/music/springvale-victory.mp3',
    },
  },
  {
    id: 'mountains',
    name: 'Mountains',
    category: 'fantasy',
    gradient: 'linear-gradient(135deg, #e2e8f0 0%, #a0aec0 50%, #718096 100%)',
    imagePath: '/images/scenes/mountains.svg',
    musicTracks: {
      explore: '/sounds/music/mountains-explore.mp3',
      combat: '/sounds/music/mountains-combat.mp3',
      victory: '/sounds/music/mountains-victory.mp3',
    },
  },
  {
    id: 'plains',
    name: 'Plains',
    category: 'fantasy',
    gradient: 'linear-gradient(135deg, #d69e2e 0%, #ecc94b 50%, #b7791f 100%)',
    imagePath: '/images/scenes/plains.svg',
    musicTracks: {
      explore: '/sounds/music/plains-explore.mp3',
      combat: '/sounds/music/plains-combat.mp3',
      victory: '/sounds/music/plains-victory.mp3',
    },
  },
  {
    id: 'forest',
    name: 'Forest',
    category: 'fantasy',
    gradient: 'linear-gradient(135deg, #1a3a1a 0%, #2f6130 50%, #1a4a1a 100%)',
    imagePath: '/images/scenes/forest.svg',
    musicTracks: {
      explore: '/sounds/music/forest-explore.mp3',
      combat: '/sounds/music/forest-combat.mp3',
      victory: '/sounds/music/forest-victory.mp3',
    },
  },
  {
    id: 'cave',
    name: 'Cave',
    category: 'fantasy',
    gradient: 'linear-gradient(135deg, #1a2744 0%, #1a4a5e 40%, #0d2d3a 100%)',
    imagePath: '/images/scenes/cave.svg',
    musicTracks: {
      explore: '/sounds/music/cave-explore.mp3',
      combat: '/sounds/music/cave-combat.mp3',
      victory: '/sounds/music/cave-victory.mp3',
    },
  },
  {
    id: 'ancient-grove',
    name: 'Ancient Grove',
    category: 'fantasy',
    gradient: 'linear-gradient(135deg, #2d4a1e 0%, #4a7c3f 50%, #1e3a18 100%)',
    imagePath: '/images/scenes/ancient-grove.svg',
    musicTracks: {
      explore: '/sounds/music/ancient-grove-explore.mp3',
      combat: '/sounds/music/ancient-grove-combat.mp3',
      victory: '/sounds/music/ancient-grove-victory.mp3',
    },
  },
  {
    id: 'swamp',
    name: 'Swamp',
    category: 'fantasy',
    gradient: 'linear-gradient(135deg, #2d4a2d 0%, #3d5a2d 50%, #1a3a1a 100%)',
    imagePath: '/images/scenes/swamp.svg',
    musicTracks: {
      explore: '/sounds/music/swamp-explore.mp3',
      combat: '/sounds/music/swamp-combat.mp3',
      victory: '/sounds/music/swamp-victory.mp3',
    },
  },
  {
    id: 'graveyard',
    name: 'Graveyard',
    category: 'fantasy',
    gradient: 'linear-gradient(135deg, #2d3748 0%, #4a4a5a 50%, #1a1a2e 100%)',
    imagePath: '/images/scenes/graveyard.svg',
    musicTracks: {
      explore: '/sounds/music/graveyard-explore.mp3',
      combat: '/sounds/music/graveyard-combat.mp3',
      victory: '/sounds/music/graveyard-victory.mp3',
    },
  },
  {
    id: 'dungeon-entrance',
    name: 'Dungeon Entrance',
    category: 'fantasy',
    gradient: 'linear-gradient(135deg, #1a1a2e 0%, #16213e 50%, #0f3460 100%)',
    imagePath: '/images/scenes/dungeon-entrance.svg',
    musicTracks: {
      explore: '/sounds/music/dungeon-entrance-explore.mp3',
      combat: '/sounds/music/dungeon-entrance-combat.mp3',
      victory: '/sounds/music/dungeon-entrance-victory.mp3',
    },
  },
  {
    id: 'dungeon-corridor',
    name: 'Dungeon Corridor',
    category: 'fantasy',
    gradient: 'linear-gradient(135deg, #1c2a3a 0%, #1a3a4a 50%, #0d1a2e 100%)',
    imagePath: '/images/scenes/dungeon-corridor.svg',
    musicTracks: {
      explore: '/sounds/music/dungeon-corridor-explore.mp3',
      combat: '/sounds/music/dungeon-corridor-combat.mp3',
      victory: '/sounds/music/dungeon-corridor-victory.mp3',
    },
  },
  {
    id: 'dungeon-lair',
    name: 'Dungeon Lair',
    category: 'fantasy',
    gradient: 'linear-gradient(135deg, #1a0a2e 0%, #2d1a4e 50%, #1a0a2e 100%)',
    imagePath: '/images/scenes/dungeon-lair.svg',
    musicTracks: {
      explore: '/sounds/music/dungeon-lair-explore.mp3',
      combat: '/sounds/music/dungeon-lair-combat.mp3',
      victory: '/sounds/music/dungeon-lair-victory.mp3',
    },
  },
  {
    id: 'dwarven-kingdom',
    name: 'Dwarven Kingdom',
    category: 'fantasy',
    gradient: 'linear-gradient(135deg, #5c3d11 0%, #8b5a00 50%, #5c3d11 100%)',
    imagePath: '/images/scenes/dwarven-kingdom.svg',
    musicTracks: {
      explore: '/sounds/music/dwarven-kingdom-explore.mp3',
      combat: '/sounds/music/dwarven-kingdom-combat.mp3',
      victory: '/sounds/music/dwarven-kingdom-victory.mp3',
    },
  },
];

export const SCENE_SECTION_LABELS: Record<Scene['category'], string> = {
  fantasy: 'Fantasy Essentials',
  'sci-fi': 'Sci-Fi',
  horror: 'Horror',
};

export function getSceneById(id: string): Scene | undefined {
  return SCENES.find((s) => s.id === id);
}

export function getScenesByCategory(category: Scene['category']): Scene[] {
  return SCENES.filter((s) => s.category === category);
}
