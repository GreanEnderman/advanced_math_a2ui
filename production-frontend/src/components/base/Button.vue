<template>
  <button
    :class="buttonClasses"
    :disabled="disabled || loading"
    @click="handleClick"
  >
    <Icon v-if="icon && !loading" :name="icon" :size="iconSize" class="button-icon" />
    <LoadingIndicator v-if="loading" :size="iconSize" class="button-icon" />
    <span v-if="slots.default" class="button-text">
      <slot />
    </span>
  </button>
</template>

<script setup>
import { computed, useSlots } from 'vue'
import Icon from './Icon.vue'
import LoadingIndicator from './LoadingIndicator.vue'

const slots = useSlots()

const props = defineProps({
  variant: {
    type: String,
    default: 'primary',
    validator: (value) => ['primary', 'secondary', 'ghost', 'danger'].includes(value)
  },
  size: {
    type: String,
    default: 'md',
    validator: (value) => ['sm', 'md', 'lg'].includes(value)
  },
  disabled: {
    type: Boolean,
    default: false
  },
  loading: {
    type: Boolean,
    default: false
  },
  icon: {
    type: String,
    default: null
  },
  iconPosition: {
    type: String,
    default: 'left',
    validator: (value) => ['left', 'right'].includes(value)
  },
  block: {
    type: Boolean,
    default: false
  }
})

const emit = defineEmits(['click'])

const buttonClasses = computed(() => {
  return [
    'button',
    `button-${props.variant}`,
    `button-${props.size}`,
    {
      'button-disabled': props.disabled,
      'button-loading': props.loading,
      'button-block': props.block,
      'button-icon-only': props.icon && !slots.default
    }
  ]
})

const iconSize = computed(() => {
  const sizeMap = { sm: 'sm', md: 'md', lg: 'lg' }
  return sizeMap[props.size]
})

const handleClick = (event) => {
  if (!props.disabled && !props.loading) {
    emit('click', event)
  }
}
</script>

<style scoped>
.button {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: var(--spacing-sm);
  font-family: var(--font-family-base);
  font-weight: var(--font-medium);
  border-radius: var(--radius-md);
  cursor: pointer;
  transition: all var(--duration-fast) var(--ease-in-out);
  white-space: nowrap;
  user-select: none;
}

.button-icon {
  flex-shrink: 0;
}

.button-text {
  flex: 1;
}

/* 尺寸变体 */
.button-sm {
  padding: var(--spacing-sm) var(--spacing-md);
  font-size: var(--text-sm);
  min-height: 32px;
}

.button-md {
  padding: var(--spacing-md) var(--spacing-lg);
  font-size: var(--text-base);
  min-height: 40px;
}

.button-lg {
  padding: var(--spacing-lg) var(--spacing-xl);
  font-size: var(--text-lg);
  min-height: 48px;
}

/* 颜色变体 */
.button-primary {
  background: var(--gradient-primary);
  color: white;
  box-shadow: var(--shadow-sm);
}

.button-primary:hover:not(.button-disabled):not(.button-loading) {
  box-shadow: var(--shadow-md);
  transform: translateY(-1px);
}

.button-primary:active:not(.button-disabled):not(.button-loading) {
  transform: translateY(0);
}

.button-secondary {
  background: var(--color-surface);
  color: var(--color-text-primary);
  border: 1px solid var(--color-border);
  box-shadow: var(--shadow-sm);
}

.button-secondary:hover:not(.button-disabled):not(.button-loading) {
  background: var(--color-surface-variant);
  border-color: var(--color-divider);
}

.button-ghost {
  background: transparent;
  color: var(--color-primary);
}

.button-ghost:hover:not(.button-disabled):not(.button-loading) {
  background: var(--color-primary-light);
  opacity: 0.1;
}

.button-danger {
  background: var(--color-error);
  color: white;
  box-shadow: var(--shadow-sm);
}

.button-danger:hover:not(.button-disabled):not(.button-loading) {
  background: #d32f2f;
  box-shadow: var(--shadow-md);
}

/* 状态 */
.button-disabled {
  opacity: 0.5;
  cursor: not-allowed;
  pointer-events: none;
}

.button-loading {
  cursor: wait;
}

.button-block {
  width: 100%;
}

.button-icon-only {
  padding: var(--spacing-md);
}
</style>
