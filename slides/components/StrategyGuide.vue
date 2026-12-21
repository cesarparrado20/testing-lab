<script setup lang="ts">
import { computed, ref } from 'vue'

// Valores ilustrativos para leer las estrategias sin ejecutar Python en el navegador.
const examples = [
  {
    label: 'Importes',
    expression: 'st.integers(1, 80)',
    meaning: 'Elige un entero desde 1 hasta 80, incluidos los dos extremos.',
    sample: '1, 24, 80',
    use: 'Si Ana dispone de 80 centavos, estos importes caben en su saldo.',
  },
  {
    label: 'Intentos',
    expression: 'st.lists(st.booleans())',
    meaning: 'Cada intento puede ser True o False. La lista agrupa los intentos.',
    sample: '[True, False, True]',
    use: 'El contador debe registrar tres intentos, aunque uno haya fallado.',
  },
  {
    label: 'Pagos',
    expression: 'st.dictionaries(st.uuids(), st.integers(1), max_size=15)',
    meaning: 'Crea un diccionario de hasta 15 pagos. Cada UUID identifica un pago y cada valor es un importe positivo.',
    sample: '{UUID(…): 30, UUID(…): 80}',
    use: 'Si repetimos el lote con los mismos identificadores, el cobro total debe seguir siendo 110 centavos.',
  },
  {
    label: 'Estados',
    expression: 'st.sampled_from(terminals)',
    meaning: 'Elige una de las opciones de una colección. Aquí solo hay dos estados finales.',
    sample: 'State.SUCCESSFUL  o  State.FAILED',
    use: 'Probamos qué ocurre después de que un depósito termina con éxito o con fallo.',
  },
  {
    label: 'Datos inválidos',
    expression: 'st.integers(max_value=0) | st.floats() | st.booleans()',
    meaning: 'La barra | significa «o». Permite enteros no positivos, números de punto flotante o booleanos.',
    sample: '0, -5, 2.5, True',
    use: 'La cuenta solo admite centavos enteros positivos. Debe rechazar estos valores sin cambiar el saldo.',
  },
]
const selected = ref(0)
const current = computed(() => examples[selected.value])
</script>

<template>
  <section class="guide" @click.stop>
    <nav aria-label="Estrategias del laboratorio">
      <button v-for="(example, i) in examples" :key="example.label"
        :aria-pressed="selected === i" @click="selected = i">{{ example.label }}</button>
    </nav>
    <div :key="selected" aria-live="polite">
      <code>{{ current.expression }}</code>
      <p>{{ current.meaning }}</p>
      <small>Valores posibles</small>
      <code>{{ current.sample }}</code>
      <p>{{ current.use }}</p>
    </div>
  </section>
</template>

<style scoped>
nav {display:flex; gap:22px; margin-bottom:22px; border-bottom:1px solid var(--line)}
button {color:var(--soft); font-size:19px; padding:5px 5px 9px; border-bottom:3px solid transparent}
button[aria-pressed=true] {color:var(--mint); border-color:currentColor}
button:hover {color:white}
.guide code {display:block; color:var(--purple); font:500 20px/1.4 var(--mono); background:none; padding:0}
.guide p {font-size:21px; line-height:1.32; margin:12px 0 18px}
small {display:block; color:var(--soft); font:500 15px var(--mono); margin-bottom:5px}
.guide code:last-of-type {color:var(--mint)}
@media (prefers-reduced-motion:no-preference) {
  .guide>div {animation:enter .25s ease-out}
}
</style>
