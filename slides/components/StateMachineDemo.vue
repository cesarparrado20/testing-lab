<script setup lang="ts">
import { ref } from 'vue'

const states = ['PENDING', 'PROCESSING', 'SUCCESSFUL', 'FAILED']
const positions = [[110,90],[414,90],[733,40],[733,140]]
const current = ref(0), invalid = ref(false), history = ref<string[]>([])
function go(next: number) {
  invalid.value = !(current.value === 0 && next === 1 || current.value === 1 && next >= 2)
  if (!invalid.value) current.value = next
  history.value.push((invalid.value ? '✗ ' : '✓ ') + states[next])
}
function reset() {
  current.value = 0
  invalid.value = false
  history.value = []
}
</script>

<template>
  <section class="demo" @click.stop>
    <svg viewBox="0 0 844 180" width="100%">
      <path d="M210 90H308m-10 -8 10 8 -10 8M514 90L628 40l-14 -3m14 3 -6 12M514 90L628 140l-14 3m14 -3 -6 -12"
        stroke="#8296dd" stroke-width="2" fill="none"/>
      <g v-for="(pos, i) in positions" :key="i" :transform="'translate('+pos+')'">
        <rect x="-100" y="-30" width="200" height="60" rx="30"
          :fill="i === current ? '#55f3d6' : '#17254c'"/>
        <text y="7" text-anchor="middle" :fill="i === current ? '#071021' : 'white'">{{ states[i] }}</text>
      </g>
      <circle r="5" fill="#bc92ff" :style="{ transform: 'translate(' + positions[current][0] + 'px,' + (positions[current][1]+30) + 'px)' }"/>
    </svg>
    <div class="controls">
      <button v-for="(name,i) in ['Volver a pendiente','Procesar','Completar','Fallar']" :key="i" @click="go(i)">{{ name }}</button>
      <button @click="reset">Reiniciar</button>
    </div>
    <output :class="invalid ? 'bad' : 'ok'">{{ invalid ? '✗ Transición inválida' : '✓ Estado válido' }} · {{ states[current] }}</output>
    <small>{{ history.slice(-4).join(' → ') || 'Sin operaciones' }}</small>
  </section>
</template>

<style scoped>
rect, circle {transition:all .45s ease}
text {font:500 20px var(--mono)}
</style>
