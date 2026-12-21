<script setup lang="ts">
import { ref } from 'vue'

const steps = [
  { events:[true,false,true,true], drop:[] },
  { events:[true,false,true,true], drop:[2,3] },
  { events:[true,false], drop:[1] },
  { events:[true,false], drop:[0] },
]
const index = ref(0)
function kept(step: typeof steps[number]) {
  return step.events.filter((_, i) => !step.drop.includes(i))
}
</script>

<template>
  <section class="demo" @click.stop>
    <small>Quitamos intentos hasta quedarnos con lo mínimo que revela el error.</small>
    <div v-for="(step,i) in steps.slice(0,index+1)" :key="i" class="lineup">
      <span>{{ ['Inicio','Quitar dos','Quitar fallo','Quitar éxito'][i] }}</span>
      <b v-for="(success,j) in step.events" :key="j" class="chip"
        :class="{removed:step.drop.includes(j)}">{{ success ? 'Éxito' : 'Fallo' }}</b>
      <span class="verdict" :class="kept(step).includes(false) ? 'bad' : 'ok'">
        {{ kept(step).includes(false) ? '✗ Sigue mal' : '✓ Pasa' }}
      </span>
    </div>
    <div class="controls">
      <button :disabled="index === 3" @click="index++">Reducir</button>
      <button @click="index = 0">Reiniciar</button>
      <span v-if="index === 2">El error desapareció. Volvamos al paso anterior.</span>
      <b v-if="index === 3" class="bad">Un solo fallo basta. Contó 0 de 1.</b>
    </div>
  </section>
</template>

<style scoped>
.removed {text-decoration:line-through;color:#8595ae}
.verdict {margin-left:auto}
.lineup {animation:enter .3s}
</style>
