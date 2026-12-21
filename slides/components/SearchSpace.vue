<script setup lang="ts">
// Cada fila representa una trayectoria por el espacio de entradas.
const rows = Array.from({length: 51}, (_, i) => {
  const points = Array.from({length: 84}, (_, j) => {
    const u = j / 83
    const v = i / 50
    const x = 12 + u * 575 - v * 105
    const y = 190 + v * 319 + Math.sin(u * 6 - v * 4) * 69
      - 145 * Math.exp(-(((u - .7 + v * .26) * 4) ** 2))
    return { x, y, r: .65 + 1.65 * v }
  })
  return { points, color: i < 23 ? '#5fffe4' : i < 37 ? '#448aff' : '#a477ff' }
})
</script>

<template>
  <svg class="space" viewBox="0 0 530 550" aria-hidden="true">
    <g v-for="(row, i) in rows" :key="i" :fill="row.color">
      <circle v-for="(point, j) in row.points" :key="j" :cx="point.x" :cy="point.y" :r="point.r"
        :opacity=".25 + .7 * (j / 83)" />
    </g>
    <g :transform="'translate(' + rows[22].points[56].x + ' ' + rows[22].points[56].y + ')'">
      <circle r="6" fill="#ff769e"/>
      <circle r="14" stroke="#ff769e" fill="none"/>
      <path d="M-10 -10l-42 -42h-70" stroke="#ff769e" fill="none"/>
      <text x="-120" y="-62" style="font: 500 16px var(--mono)" fill="#ff99ab">1 fallo</text>
    </g>
  </svg>
</template>
