// 间距系统 - 基于 4px 网格
export const spacing = {
  0: '0px',
  1: '4px',
  2: '8px',
  3: '12px',
  4: '16px',
  5: '20px',
  6: '24px',
  7: '28px',
  8: '32px',
  10: '40px',
  12: '48px',
  16: '64px',
  20: '80px',
  24: '96px'
}

// CSS 变量
export const spacingVariables = {
  '--spacing-xs': spacing[1],
  '--spacing-sm': spacing[2],
  '--spacing-md': spacing[4],
  '--spacing-lg': spacing[6],
  '--spacing-xl': spacing[8],
  '--spacing-2xl': spacing[12],
  '--spacing-3xl': spacing[16]
}

// 组件内边距
export const padding = {
  tight: spacing[2],
  normal: spacing[4],
  relaxed: spacing[6],
  loose: spacing[8]
}

// 组件外边距
export const margin = {
  none: spacing[0],
  tight: spacing[2],
  normal: spacing[4],
  relaxed: spacing[6],
  loose: spacing[8]
}

// 圆角
export const borderRadius = {
  none: '0px',
  sm: '4px',
  md: '8px',
  lg: '12px',
  xl: '16px',
  full: '9999px'
}
