<template>
  <span class="icon" :class="[`icon-${size}`]" v-html="svgContent" />
</template>

<script setup>
import { computed } from 'vue'
import { getIconSVG } from '../../utils/icons.js'

const props = defineProps({
  name: {
    type: String,
    required: true
  },
  size: {
    type: String,
    default: 'md',
    validator: (value) => ['xs', 'sm', 'md', 'lg', 'xl'].includes(value)
  },
  color: {
    type: String,
    default: 'currentColor'
  }
})

const sizeMap = {
  xs: 16,
  sm: 18,
  md: 20,
  lg: 24,
  xl: 32
}

const svgContent = computed(() => {
  return getIconSVG(props.name, props.color, sizeMap[props.size])
})
</script>

<style scoped>
.icon {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
  transition: transform var(--duration-fast) var(--ease-in-out);
}

.icon:hover {
  transform: scale(1.05);
}

.icon-xs {
  width: 16px;
  height: 16px;
}

.icon-sm {
  width: 18px;
  height: 18px;
}

.icon-md {
  width: 20px;
  height: 20px;
}

.icon-lg {
  width: 24px;
  height: 24px;
}

.icon-xl {
  width: 32px;
  height: 32px;
}

.icon :deep(svg) {
  width: 100%;
  height: 100%;
}

.icon :deep(path) {
  fill: currentColor;
}
</style>
