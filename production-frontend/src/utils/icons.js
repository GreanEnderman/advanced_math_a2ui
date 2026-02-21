// SVG 图标系统 - 无 emoji，纯 SVG

export const icons = {
  // 上传图标
  upload: {
    width: 20,
    height: 20,
    viewBox: '0 0 24 24',
    path: 'M9 16h6v-6h4l-7-7-7 7h4v6zm-4 2h14v2H5v-2z'
  },

  // 清空/删除图标
  delete: {
    width: 20,
    height: 20,
    viewBox: '0 0 24 24',
    path: 'M6 19c0 1.1.9 2 2 2h8c1.1 0 2-.9 2-2V7H6v12zM19 4h-3.5l-1-1h-5l-1 1H5v2h14V4z'
  },

  // 太阳图标（亮色模式）
  sun: {
    width: 20,
    height: 20,
    viewBox: '0 0 24 24',
    path: 'M6.76 4.84l-1.8-1.79-1.41 1.41 1.79 1.79 1.42-1.41zM4 10.5H1v2h3v-2zm9-9.95h-2V3.5h2V.55zm7.45 3.91l-1.41-1.41-1.79 1.79 1.41 1.41 1.79-1.79zm-3.21 13.7l1.79 1.8 1.41-1.41-1.8-1.79-1.4 1.4zM20 10.5v2h3v-2h-3zm-8-5c-3.31 0-6 2.69-6 6s2.69 6 6 6 6-2.69 6-6-2.69-6-6-6zm-1 16.95h2V19.5h-2v2.95zm-7.45-3.91l1.41 1.41 1.79-1.8-1.41-1.41-1.79 1.8z'
  },

  // 月亮图标（暗色模式）
  moon: {
    width: 20,
    height: 20,
    viewBox: '0 0 24 24',
    path: 'M12 3c-4.97 0-9 4.03-9 9s4.03 9 9 9 9-4.03 9-9c0-.46-.04-.92-.1-1.36-.98 1.37-2.58 2.26-4.4 2.26-3.03 0-5.5-2.47-5.5-5.5 0-1.82.89-3.42 2.26-4.4-.44-.06-.9-.1-1.36-.1z'
  },

  // 发送图标
  send: {
    width: 20,
    height: 20,
    viewBox: '0 0 24 24',
    path: 'M2.01 21L23 12 2.01 3 2 10l15 2-15 2z'
  },

  // 加载/旋转图标
  loading: {
    width: 20,
    height: 20,
    viewBox: '0 0 24 24',
    path: 'M12 4V2C6.48 2 2 6.48 2 12h2c0-4.41 3.59-8 8-8zm0 14c4.41 0 8-3.59 8-8h2c0 5.52-4.48 10-10 10v-2z'
  },

  // 警告图标
  warning: {
    width: 20,
    height: 20,
    viewBox: '0 0 24 24',
    path: 'M1 21h22L12 2 1 21zm12-3h-2v-2h2v2zm0-4h-2v-4h2v4z'
  },

  // 错误图标
  error: {
    width: 20,
    height: 20,
    viewBox: '0 0 24 24',
    path: 'M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm1 15h-2v-2h2v2zm0-4h-2V7h2v6z'
  },

  // 成功图标
  success: {
    width: 20,
    height: 20,
    viewBox: '0 0 24 24',
    path: 'M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm-2 15l-5-5 1.41-1.41L10 14.17l7.59-7.59L19 8l-9 9z'
  },

  // 信息图标
  info: {
    width: 20,
    height: 20,
    viewBox: '0 0 24 24',
    path: 'M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm1 15h-2v-6h2v6zm0-8h-2V7h2v2z'
  },

  // 菜单图标
  menu: {
    width: 24,
    height: 24,
    viewBox: '0 0 24 24',
    path: 'M3 18h18v-2H3v2zm0-5h18v-2H3v2zm0-7v2h18V6H3z'
  },

  // 关闭图标
  close: {
    width: 24,
    height: 24,
    viewBox: '0 0 24 24',
    path: 'M19 6.41L17.59 5 12 10.59 6.41 5 5 6.41 10.59 12 5 17.59 6.41 19 12 13.41 17.59 19 19 17.59 13.41 12z'
  },

  // 机器人/AI 图标
  robot: {
    width: 24,
    height: 24,
    viewBox: '0 0 24 24',
    path: 'M12 2c-4.42 0-8 3.58-8 8v4c0 3.27 2.09 6.09 5 7.15V22c0 .55.45 1 1 1h4c.55 0 1-.45 1-1v-.85c2.91-1.06 5-3.88 5-7.15v-4c0-4.42-3.58-8-8-8zm-2 15l-2-2 2-2 2 2-2 2zm6-2l-2 2-2-2 2-2 2 2zm-4-9c-1.66 0-3-1.34-3-3s1.34-3 3-3 3 1.34 3 3-1.34 3-3 3z'
  },

  // 停止图标
  stop: {
    width: 24,
    height: 24,
    viewBox: '0 0 24 24',
    path: 'M6 6h12v12H6z'
  }
}

// 获取图标 SVG 字符串
export const getIconSVG = (iconName, color = 'currentColor', size = null) => {
  const icon = icons[iconName]
  if (!icon) {
    console.warn(`Icon "${iconName}" not found`)
    return ''
  }

  const width = size || icon.width
  const height = size || icon.height

  return `
    <svg xmlns="http://www.w3.org/2000/svg" width="${width}" height="${height}" viewBox="${icon.viewBox}" fill="${color}">
      <path d="${icon.path}"/>
    </svg>
  `
}
