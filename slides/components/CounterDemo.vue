<script setup lang="ts">
import { computed, ref } from 'vue'

const total = ref(0), successful = ref(0), failed = ref(0), bug = ref(false)
const valid = computed(() => total.value === successful.value + failed.value)
function record(success: boolean) {
  if (success) successful.value++
  else failed.value++
  if (!bug.value || success) total.value++
}
function sequence() {
  for (let i = 0; i < 10; i++) record(Math.random() < 0.5)
}
function reset() {
  total.value = successful.value = failed.value = 0
  bug.value = false
}
</script>

<template>
  <section class="demo" @click.stop>
    <div class="meters">
      <div><small>Total de intentos</small>{{ total }}</div>
      <div class="ok"><small>Éxitos</small>{{ successful }}</div>
      <div class="bad"><small>Fallos</small>{{ failed }}</div>
    </div>
    <div class="controls">
      <button @click="record(true)">Registrar éxito</button>
      <button @click="record(false)">Registrar fallo</button>
      <button @click="sequence">10 al azar</button>
      <button @click="reset">Reiniciar</button>
    </div>
    <label><input type="checkbox" v-model="bug">Introducir error al contar fallos</label>
    <output :class="valid ? 'ok' : 'bad'">
      {{ valid ? '✓' : '✗' }} Total {{ valid ? '=' : '≠' }} éxitos + fallos
      &nbsp; {{ total }} {{ valid ? '=' : '≠' }} {{ successful }} + {{ failed }}
    </output>
  </section>
</template>
