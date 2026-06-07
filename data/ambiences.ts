export interface Ambience {
  id: string;
  name: string;
  category: 'environment' | 'mood' | 'action' | 'horror' | 'people' | 'objects';
  icon: string;
  filePath: string;
}

export const AMBIENCES: Ambience[] = [
  // Environment
  { id: 'location', name: 'Location', category: 'environment', icon: '🧭', filePath: '/sounds/ambiences/location.mp3' },
  { id: 'wind', name: 'Wind', category: 'environment', icon: '💨', filePath: '/sounds/ambiences/wind.mp3' },
  { id: 'rain', name: 'Rain', category: 'environment', icon: '🌧️', filePath: '/sounds/ambiences/rain.mp3' },
  { id: 'thunder', name: 'Thunder', category: 'environment', icon: '⛈️', filePath: '/sounds/ambiences/thunder.mp3' },
  { id: 'river', name: 'River', category: 'environment', icon: '🌊', filePath: '/sounds/ambiences/river.mp3' },
  { id: 'waterfall', name: 'Waterfall', category: 'environment', icon: '💧', filePath: '/sounds/ambiences/waterfall.mp3' },
  { id: 'waves', name: 'Waves', category: 'environment', icon: '〰️', filePath: '/sounds/ambiences/waves.mp3' },
  { id: 'campfire', name: 'Campfire', category: 'environment', icon: '🔥', filePath: '/sounds/ambiences/campfire.mp3' },

  // Mood
  { id: 'whispers', name: 'Whispers', category: 'mood', icon: '👁️', filePath: '/sounds/ambiences/whispers.mp3' },
  { id: 'clock', name: 'Clock', category: 'mood', icon: '⏰', filePath: '/sounds/ambiences/clock.mp3' },
  { id: 'alarm', name: 'Alarm', category: 'mood', icon: '🔔', filePath: '/sounds/ambiences/alarm.mp3' },
  { id: 'maniacal-laughter', name: 'Maniacal Laughter', category: 'mood', icon: '😈', filePath: '/sounds/ambiences/maniacal-laughter.mp3' },

  // Action
  { id: 'crowd', name: 'Crowd', category: 'action', icon: '👥', filePath: '/sounds/ambiences/crowd.mp3' },
  { id: 'fistfight', name: 'Fistfight', category: 'action', icon: '👊', filePath: '/sounds/ambiences/fistfight.mp3' },
  { id: 'weapon-fighting', name: 'Weapon Fighting', category: 'action', icon: '⚔️', filePath: '/sounds/ambiences/weapon-fighting.mp3' },

  // Horror
  { id: 'heartbeat', name: 'Heartbeat', category: 'horror', icon: '❤️', filePath: '/sounds/ambiences/heartbeat.mp3' },
  { id: 'dungeon-drip', name: 'Dungeon Drip', category: 'horror', icon: '💧', filePath: '/sounds/ambiences/dungeon-drip.mp3' },
  { id: 'creaking-door', name: 'Creaking Door', category: 'horror', icon: '🚪', filePath: '/sounds/ambiences/creaking-door.mp3' },

  // People
  { id: 'tavern-crowd', name: 'Tavern Crowd', category: 'people', icon: '🍺', filePath: '/sounds/ambiences/tavern-crowd.mp3' },
  { id: 'market-chatter', name: 'Market Chatter', category: 'people', icon: '🏪', filePath: '/sounds/ambiences/market-chatter.mp3' },
  { id: 'church-choir', name: 'Church Choir', category: 'people', icon: '⛪', filePath: '/sounds/ambiences/church-choir.mp3' },

  // Objects
  { id: 'fireplace', name: 'Fireplace', category: 'objects', icon: '🪵', filePath: '/sounds/ambiences/fireplace.mp3' },
  { id: 'machinery', name: 'Machinery', category: 'objects', icon: '⚙️', filePath: '/sounds/ambiences/machinery.mp3' },
];

export const AMBIENCE_CATEGORIES: { id: Ambience['category']; label: string }[] = [
  { id: 'environment', label: 'Environment' },
  { id: 'people', label: 'People' },
  { id: 'action', label: 'Combat' },
  { id: 'horror', label: 'Horror' },
  { id: 'objects', label: 'Objects' },
  { id: 'mood', label: 'Mood' },
];

export function getAmbienceById(id: string): Ambience | undefined {
  return AMBIENCES.find((a) => a.id === id);
}

export function getAmbiencesByCategory(category: Ambience['category']): Ambience[] {
  return AMBIENCES.filter((a) => a.category === category);
}
