<script setup lang="ts">
import { ref } from 'vue'

// Simulamos un contador que solo suma los éxitos.
const manual = [[true], [true, true]]
const examples = [[], [true], [true, false, true, true]]
const count = ref(0)
const reported = (events: boolean[]) => events.filter(Boolean).length
</script>

<template>
  <section class="demo" @click.stop>
    <small>El contador tiene un error. ¿Cuál de estas pruebas lo descubre?</small>
    <div v-for="(events, i) in [...manual, ...examples.slice(0,count)]" :key="i" class="lineup">
      <span>{{ i < manual.length ? 'Manual' : 'Generada' }}</span>
      <span v-if="!events.length">Sin intentos</span>
      <b v-for="(success, j) in events" :key="j" class="chip" :class="success ? 'ok' : 'bad'">
        {{ success ? 'Éxito' : 'Fallo' }}
      </b>
      <span class="score" :class="reported(events) === events.length ? 'ok' : 'bad'">
        {{ reported(events) === events.length ? '✓' : '✗' }} Contó {{ reported(events) }} de {{ events.length }}
      </span>
    </div>
    <div class="controls">
      <button :disabled="count === examples.length" @click="count++">Probar otra entrada</button>
      <button @click="count = 0">Reiniciar</button>
      <span v-if="count === examples.length" class="bad">Se perdió un intento fallido.</span>
    </div>
  </section>
</template>

<style scoped>
.score {margin-left:auto}
.lineup {min-height:46px;border-bottom:1px solid var(--line)}
</style>
