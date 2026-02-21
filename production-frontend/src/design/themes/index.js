import { getCSSVariables } from '../tokens/colors.js'
import { spacingVariables, borderRadius } from '../tokens/spacing.js'
import { typographyVariables } from '../tokens/typography.js'

// 应用主题到 DOM
export const applyTheme = (theme = 'light') => {
  const root = document.documentElement

  // 移除旧的主题变量
  root.removeAttribute('style')

  // 获取颜色变量
  const colorVars = getCSSVariables(theme)

  // 合并所有设计令牌
  const allVars = {
    ...colorVars,
    ...spacingVariables,
    ...typographyVariables,
    '--radius-sm': borderRadius.sm,
    '--radius-md': borderRadius.md,
    '--radius-lg': borderRadius.lg,
    '--radius-xl': borderRadius.xl,
    '--radius-full': borderRadius.full,

    // 动画时长
    '--duration-fast': '150ms',
    '--duration-normal': '250ms',
    '--duration-slow': '300ms',

    // 动画缓动函数
    '--ease-in-out': 'cubic-bezier(0.4, 0, 0.2, 1)',
    '--ease-out': 'cubic-bezier(0, 0, 0.2, 1)',
    '--ease-in': 'cubic-bezier(0.4, 0, 1, 1)',

    // Z-index 层级
    '--z-dropdown': 1000,
    '--z-sticky': 1020,
    '--z-fixed': 1030,
    '--z-modal-backdrop': 1040,
    '--z-modal': 1050,
    '--z-popover': 1060,
    '--z-tooltip': 1070
  }

  // 应用变量到根元素
  Object.entries(allVars).forEach(([key, value]) => {
    root.style.setProperty(key, value)
  })

  // 设置 data-theme 属性
  root.setAttribute('data-theme', theme)
}

// 初始化主题
export const initTheme = () => {
  // 从 localStorage 读取
  const savedTheme = localStorage.getItem('theme')
  if (savedTheme && ['light', 'dark'].includes(savedTheme)) {
    applyTheme(savedTheme)
    return savedTheme
  }

  // 检测系统主题
  const prefersDark = window.matchMedia('(prefers-color-scheme: dark)').matches
  const theme = prefersDark ? 'dark' : 'light'
  applyTheme(theme)
  return theme
}

// 监听系统主题变化
export const watchSystemTheme = (callback) => {
  const mediaQuery = window.matchMedia('(prefers-color-scheme: dark)')
  const handler = (e) => callback(e.matches ? 'dark' : 'light')
  mediaQuery.addEventListener('change', handler)
  return () => mediaQuery.removeEventListener('change', handler)
}
