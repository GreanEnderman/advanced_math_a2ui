// 颜色令牌 - Gemini 风格配色方案
export const colors = {
  // 亮色模式
  light: {
    primary: {
      50: '#E8EAF6',
      100: '#C5C9E8',
      200: '#9FA8DA',
      300: '#7986CB',
      400: '#5C6BC0',
      500: '#3949AB',
      600: '#3F51B5',
      700: '#303F9F',
      800: '#283593',
      900: '#1A237E'
    },
    neutral: {
      0: '#FFFFFF',
      50: '#FAFAFA',
      100: '#F5F5F5',
      200: '#EEEEEE',
      300: '#E0E0E0',
      400: '#BDBDBD',
      500: '#9E9E9E',
      600: '#757575',
      700: '#616161',
      800: '#424242',
      900: '#212121',
      950: '#121212'
    },
    semantic: {
      success: '#4CAF50',
      warning: '#FF9800',
      error: '#F44336',
      info: '#2196F3'
    }
  },

  // 暗色模式
  dark: {
    primary: {
      50: '#E8EAF6',
      100: '#C5C9E8',
      200: '#9FA8DA',
      300: '#7986CB',
      400: '#5C6BC0',
      500: '#7986CB', // 暗色模式下主色更亮
      600: '#5C6BC0',
      700: '#3949AB',
      800: '#303F9F',
      900: '#1A237E'
    },
    neutral: {
      0: '#FFFFFF',
      50: '#121212',
      100: '#1E1E1E',
      200: '#2C2C2C',
      300: '#3A3A3A',
      400: '#4A4A4A',
      500: '#5A5A5A',
      600: '#6A6A6A',
      700: '#7A7A7A',
      800: '#E0E0E0',
      900: '#FFFFFF',
      950: '#FFFFFF'
    },
    semantic: {
      success: '#66BB6A',
      warning: '#FFB74D',
      error: '#EF5350',
      info: '#42A5F5'
    }
  }
}

// CSS 变量映射
export const getCSSVariables = (theme = 'light') => {
  const palette = colors[theme]

  return {
    '--color-primary': palette.primary[500],
    '--color-primary-light': palette.primary[300],
    '--color-primary-dark': palette.primary[700],

    '--color-background': palette.neutral[50],
    '--color-surface': palette.neutral[0],
    '--color-surface-variant': palette.neutral[100],

    '--color-text-primary': palette.neutral[900],
    '--color-text-secondary': palette.neutral[700],
    '--color-text-disabled': palette.neutral[500],

    '--color-border': palette.neutral[200],
    '--color-divider': palette.neutral[300],

    '--color-success': palette.semantic.success,
    '--color-warning': palette.semantic.warning,
    '--color-error': palette.semantic.error,
    '--color-info': palette.semantic.info,

    // 渐变色
    '--gradient-primary': `linear-gradient(135deg, ${palette.primary[400]} 0%, ${palette.primary[600]} 100%)`,
    '--gradient-subtle': `linear-gradient(135deg, ${palette.primary[50]} 0%, ${palette.neutral[100]} 100%)`,

    // 阴影
    '--shadow-sm': '0 1px 2px 0 rgba(0, 0, 0, 0.05)',
    '--shadow-md': '0 4px 6px -1px rgba(0, 0, 0, 0.1)',
    '--shadow-lg': '0 10px 15px -3px rgba(0, 0, 0, 0.1)',
    '--shadow-xl': '0 20px 25px -5px rgba(0, 0, 0, 0.1)'
  }
}
