// 字体系统
export const typography = {
  // 字体家族
  fontFamily: {
    base: '-apple-system, BlinkMacSystemFont, "Segoe UI", "PingFang SC", "Hiragino Sans GB", "Microsoft YaHei", "Helvetica Neue", Helvetica, Arial, sans-serif',
    mono: '"Courier New", Courier, monospace'
  },

  // 字体大小
  fontSize: {
    xs: '12px',
    sm: '14px',
    base: '16px',
    lg: '18px',
    xl: '20px',
    '2xl': '24px',
    '3xl': '30px',
    '4xl': '36px',
    '5xl': '48px'
  },

  // 字重
  fontWeight: {
    light: 300,
    normal: 400,
    medium: 500,
    semibold: 600,
    bold: 700
  },

  // 行高
  lineHeight: {
    tight: 1.25,
    normal: 1.5,
    relaxed: 1.75,
    loose: 2
  },

  // 字母间距
  letterSpacing: {
    tight: '-0.02em',
    normal: '0',
    wide: '0.02em'
  }
}

// CSS 变量
export const typographyVariables = {
  '--font-family-base': typography.fontFamily.base,
  '--font-family-mono': typography.fontFamily.mono,

  '--text-xs': typography.fontSize.xs,
  '--text-sm': typography.fontSize.sm,
  '--text-base': typography.fontSize.base,
  '--text-lg': typography.fontSize.lg,
  '--text-xl': typography.fontSize.xl,
  '--text-2xl': typography.fontSize['2xl'],
  '--text-3xl': typography.fontSize['3xl'],

  '--font-light': typography.fontWeight.light,
  '--font-normal': typography.fontWeight.normal,
  '--font-medium': typography.fontWeight.medium,
  '--font-semibold': typography.fontWeight.semibold,
  '--font-bold': typography.fontWeight.bold,

  '--leading-tight': typography.lineHeight.tight,
  '--leading-normal': typography.lineHeight.normal,
  '--leading-relaxed': typography.lineHeight.relaxed
}
