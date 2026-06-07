export interface OneShot {
  id: string;
  name: string;
  category: 'impacts' | 'people' | 'magic' | 'weapons' | 'creatures' | 'objects';
  icon: string;
  filePath: string;
}

export const ONE_SHOTS: OneShot[] = [
  // Impacts
  { id: 'explosion', name: 'Explosion', category: 'impacts', icon: '💥', filePath: '/sounds/oneshots/explosion.mp3' },
  { id: 'boom', name: 'Boom', category: 'impacts', icon: '💣', filePath: '/sounds/oneshots/boom.mp3' },
  { id: 'body-fall', name: 'Body Fall', category: 'impacts', icon: '💀', filePath: '/sounds/oneshots/body-fall.mp3' },
  { id: 'splash', name: 'Splash', category: 'impacts', icon: '💦', filePath: '/sounds/oneshots/splash.mp3' },

  // People
  { id: 'bell', name: 'Bell', category: 'people', icon: '🔔', filePath: '/sounds/oneshots/bell.mp3' },
  { id: 'pour', name: 'Pour', category: 'people', icon: '🍺', filePath: '/sounds/oneshots/pour.mp3' },
  { id: 'cheers', name: 'Cheers', category: 'people', icon: '🥂', filePath: '/sounds/oneshots/cheers.mp3' },
  { id: 'mockery', name: 'Mockery', category: 'people', icon: '🤡', filePath: '/sounds/oneshots/mockery.mp3' },

  // Magic
  { id: 'abjure', name: 'Abjure', category: 'magic', icon: '🛡️', filePath: '/sounds/oneshots/abjure.mp3' },
  { id: 'air-magic', name: 'Air', category: 'magic', icon: '💨', filePath: '/sounds/oneshots/air.mp3' },
  { id: 'chrono', name: 'Chrono', category: 'magic', icon: '⏱️', filePath: '/sounds/oneshots/chrono.mp3' },
  { id: 'conjure', name: 'Conjure', category: 'magic', icon: '✨', filePath: '/sounds/oneshots/conjure.mp3' },
  { id: 'divine', name: 'Divine', category: 'magic', icon: '✝️', filePath: '/sounds/oneshots/divine.mp3' },
  { id: 'earth', name: 'Earth', category: 'magic', icon: '🌍', filePath: '/sounds/oneshots/earth.mp3' },
  { id: 'enchant', name: 'Enchant', category: 'magic', icon: '🔮', filePath: '/sounds/oneshots/enchant.mp3' },
  { id: 'evoke', name: 'Evoke', category: 'magic', icon: '🌟', filePath: '/sounds/oneshots/evoke.mp3' },
  { id: 'fire-magic', name: 'Fire', category: 'magic', icon: '🔥', filePath: '/sounds/oneshots/fire.mp3' },
  { id: 'ice', name: 'Ice', category: 'magic', icon: '🧊', filePath: '/sounds/oneshots/ice.mp3' },
  { id: 'illude', name: 'Illude', category: 'magic', icon: '👁️', filePath: '/sounds/oneshots/illude.mp3' },
  { id: 'lightning', name: 'Lightning', category: 'magic', icon: '⚡', filePath: '/sounds/oneshots/lightning.mp3' },
  { id: 'necro', name: 'Necro', category: 'magic', icon: '💀', filePath: '/sounds/oneshots/necro.mp3' },
  { id: 'transmute', name: 'Transmute', category: 'magic', icon: '⚗️', filePath: '/sounds/oneshots/transmute.mp3' },
  { id: 'water-magic', name: 'Water', category: 'magic', icon: '💧', filePath: '/sounds/oneshots/water.mp3' },

  // Weapons
  { id: 'arrow', name: 'Arrow', category: 'weapons', icon: '🏹', filePath: '/sounds/oneshots/arrow.mp3' },
  { id: 'axe', name: 'Axe', category: 'weapons', icon: '🪓', filePath: '/sounds/oneshots/axe.mp3' },
  { id: 'bow-draw', name: 'Bow Draw', category: 'weapons', icon: '🏹', filePath: '/sounds/oneshots/bow-draw.mp3' },
  { id: 'club', name: 'Club', category: 'weapons', icon: '🪵', filePath: '/sounds/oneshots/club.mp3' },
  { id: 'crossbow-kill', name: 'Crossbow Kill', category: 'weapons', icon: '🏹', filePath: '/sounds/oneshots/crossbow-kill.mp3' },
  { id: 'dagger-throw', name: 'Dagger Throw', category: 'weapons', icon: '🗡️', filePath: '/sounds/oneshots/dagger-throw.mp3' },
  { id: 'hammer', name: 'Hammer', category: 'weapons', icon: '🔨', filePath: '/sounds/oneshots/hammer.mp3' },
  { id: 'heavy-sword', name: 'Heavy Sword', category: 'weapons', icon: '⚔️', filePath: '/sounds/oneshots/heavy-sword.mp3' },
  { id: 'light-sword', name: 'Light Sword', category: 'weapons', icon: '🗡️', filePath: '/sounds/oneshots/light-sword.mp3' },
  { id: 'metal-clash', name: 'Metal Clash', category: 'weapons', icon: '⚔️', filePath: '/sounds/oneshots/metal-clash.mp3' },
  { id: 'shield-bash', name: 'Shield Bash', category: 'weapons', icon: '🛡️', filePath: '/sounds/oneshots/shield-bash.mp3' },
  { id: 'spear', name: 'Spear', category: 'weapons', icon: '🏹', filePath: '/sounds/oneshots/spear.mp3' },

  // Creatures
  { id: 'wolf', name: 'Wolf', category: 'creatures', icon: '🐺', filePath: '/sounds/oneshots/wolf.mp3' },

  // Objects
  { id: 'rock-door', name: 'Rock Door', category: 'objects', icon: '🪨', filePath: '/sounds/oneshots/rock-door.mp3' },
];

export const ONE_SHOT_CATEGORIES: { id: OneShot['category']; label: string }[] = [
  { id: 'impacts', label: 'Impacts' },
  { id: 'people', label: 'People' },
  { id: 'magic', label: 'Magic' },
  { id: 'weapons', label: 'Weapons' },
  { id: 'creatures', label: 'Creatures' },
  { id: 'objects', label: 'Objects' },
];

export const ONE_SHOT_LIBRARY_FILTER_CATEGORIES: { id: OneShot['category']; label: string }[] = [
  { id: 'impacts', label: 'Impacts' },
  { id: 'weapons', label: 'Combat' },
  { id: 'objects', label: 'Objects' },
  { id: 'people', label: 'People' },
  { id: 'magic', label: 'Magic-School' },
  { id: 'creatures', label: 'Magic-Elemental' },
];

export function getOneShotById(id: string): OneShot | undefined {
  return ONE_SHOTS.find((o) => o.id === id);
}

export function getOneShotsByCategory(category: OneShot['category']): OneShot[] {
  return ONE_SHOTS.filter((o) => o.category === category);
}
