<template>
  <div :class="cardClasses" :style="cardStyle">
    <slot />
  </div>
</template>

<script setup>
import { computed } from 'vue'

const props = defineProps({
  variant: {
    type: String,
    default: 'elevated',
    validator: (value) => ['elevated', 'outlined', 'flat'].includes(value)
  },
  padding: {
    type: String,
    default: 'md',
    validator: (value) => ['none', 'sm', 'md', 'lg'].includes(value)
  },
  hoverable: {
    type: Boolean,
    default: false
  },
  rounded: {
    type: Boolean,
    default: true
  }
})

const cardClasses = computed(() => {
  return [
    'card',
    `card-${props.variant}`,
    `card-padding-${props.padding}`,
    {
      'card-hoverable': props.hoverable,
      'card-rounded': props.rounded
    }
  ]
})

const cardStyle = computed(() => {
  return {}
})
</script>

<style scoped>
.card {
  background: var(--color-surface);
  transition: all var(--duration-normal) var(--ease-in-out);
}

.card-rounded {
  border-radius: var(--radius-lg);
}

.card-padding-none {
  padding: 0;
}

.card-padding-sm {
  padding: var(--spacing-md);
}

.card-padding-md {
  padding: var(--spacing-lg);
}

.card-padding-lg {
  padding: var(--spacing-xl);
}

/* 变体 */
.card-elevated {
  box-shadow: var(--shadow-md);
}

.card-outlined {
  border: 1px solid var(--color-border);
}

.card-flat {
  box-shadow: none;
}

.card-hoverable:hover {
  box-shadow: var(--shadow-lg);
  transform: translateY(-2px);
}
</style>
