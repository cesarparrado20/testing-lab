<script setup lang="ts">
import { computed, ref } from 'vue'

const paid = 100
const refunds = ref<number[]>([])
const available = computed(() => paid - refunds.value.reduce((a, b) => a + b, 0))
const rejected = ref(false)
function refund(amount: number) {
  rejected.value = amount > available.value
  if (!rejected.value) refunds.value.push(amount)
}
function reset() {
  refunds.value = []
  rejected.value = false
}
</script>

<template>
  <section class="demo" @click.stop>
    <small>Prueba devolver primero 40 ¢ y después 70 ¢.</small>
    <div class="meters">
      <div><small>Pago original</small>{{ paid }} ¢</div>
      <div><small>Devuelto</small>{{ paid - available }} ¢</div>
      <div class="ok"><small>Disponible</small>{{ available }} ¢</div>
    </div>
    <div class="controls">
      <button v-for="amount in [40,70,60]" :key="amount" @click="refund(amount)">Devolver {{ amount }} ¢</button>
      <button @click="reset">Reiniciar</button>
    </div>
    <output :class="rejected ? 'bad' : 'ok'" aria-live="polite">
      {{ rejected ? '✗ Se rechazó el exceso. El saldo sigue igual.' : '✓ Devuelto + disponible = 100 ¢' }}
    </output>
    <small>Devoluciones aceptadas · {{ refunds.join(' + ') || 'Ninguna' }}</small>
  </section>
</template>
