export type AvatarGender = 'male' | 'female';
export type AvatarVersion = 'v1' | 'v2';
export type AvatarType = `${AvatarGender}_${AvatarVersion}`;

/**
 * Calculates user level based on XP points.
 */
export function calculateLevelFromXP(xp: number): number {
  if (xp < 0) return 1;
  const levelByThresholds = [
    { max: 99, level: 1 },
    { max: 199, level: 2 },
    { max: 299, level: 3 },
    { max: 399, level: 4 },
    { max: 499, level: 5 },
    { max: 599, level: 6 },
    { max: 699, level: 7 },
    { max: 799, level: 8 },
    { max: 899, level: 9 },
  ];

  for (const threshold of levelByThresholds) {
    if (xp <= threshold.max) {
      return threshold.level; // 1 to 9
    }
  }

  return 10; // Level 10 for XP 900+
}

/**
 * Returns the correct avatar mapping path for a selected avatartype and xp.
 */
export function getAvatarPath(avatarType: AvatarType, xp: number): string {
  const level = calculateLevelFromXP(xp);
  const [gender, version] = avatarType.split('_'); // 'male', 'v1'
  const versionFull = version === 'v1' ? 'version1' : 'version2';
  
  return `/avatars/${gender}/${versionFull}/${level}.png`;
}
