<script setup lang="ts">
import { computed, ref } from 'vue'
const a = ref(800), b = ref(200), amount = ref(100)
const bug = ref(false), moves = ref(0), rejected = ref(false)
const sum = computed(() => a.value + b.value)
function transfer() {
  rejected.value = amount.value > a.value
  if (rejected.value) return
  a.value -= amount.value
  b.value += amount.value - Number(bug.value)
  moves.value++
}
function reset() {
  a.value = 800
  b.value = 200
  amount.value = 100
  moves.value = 0
  bug.value = rejected.value = false
}
</script>

<template>
  <section class="demo" @click.stop>
    <div class="meters">
      <div><small>A · inicial 800 ¢</small>{{ a }}</div>
      <aside>⟶<i v-if="moves" :key="moves">¢</i></aside>
      <div><small>B · inicial 200 ¢</small>{{ b }}</div>
    </div>
    <div class="controls">
      <label><input type="range" min="1" max="900" v-model.number="amount"> {{ amount }} ¢</label>
      <button @click="transfer">Transferir</button>
      <button @click="reset">Reiniciar</button>
    </div>
    <label><input type="checkbox" v-model="bug">Introducir error al abonar un centavo menos</label>
    <output :class="sum === 1000 ? 'ok' : 'bad'">
      {{ sum === 1000 ? '✓' : '✗' }} Total {{ sum }} ¢ / 1000 ¢
      <span v-if="rejected" class="bad"> · Fondos insuficientes</span>
    </output>
  </section>
</template>

<style scoped>
aside {width:180px;position:relative;color:var(--blue);font-size:44px}
i {position:absolute;left:42%;top:17%;color:var(--mint);animation:move .7s both}
@keyframes move {from {transform:translateX(-135px)} to {transform:translateX(135px);opacity:0}}
</style>
