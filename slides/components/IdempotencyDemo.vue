<script setup lang="ts">
import { ref } from 'vue'
const deliveries = ref(1)
</script>

<template>
  <section class="demo" @click.stop>
    <small>transaction_id = pay_042 &nbsp; · &nbsp; 300 ¢ por cobro</small>
    <div class="controls">
      <button :disabled="deliveries >= 8" @click="deliveries++">Reenviar evento</button>
      <button @click="deliveries = 1">Reiniciar</button>
      {{ deliveries }} / 8 entregas
    </div>
    <div class="lineup">
      <span>Con control</span><b class="chip ok">300</b>
      <em v-if="deliveries > 1" :key="deliveries">✓ {{ deliveries - 1 }} reintentos ignorados</em>
    </div>
    <div class="lineup">
      <span>Sin control</span>
      <b v-for="n in deliveries" :key="n" class="chip" :class="n > 1 ? 'bad' : 'ok'">300</b>
    </div>
    <output :class="deliveries > 1 ? 'bad' : 'ok'">
      {{ deliveries - 1 }} cobros duplicados · {{ 300 * (deliveries - 1) }} ¢ de más
    </output>
  </section>
</template>

<style scoped>
em {animation:enter .3s;color:var(--soft);font-size:16px}
</style>
