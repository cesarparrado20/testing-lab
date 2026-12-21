<script setup lang="ts">
import { useNav } from '@slidev/client'
const { currentPage, total } = useNav()
</script>

<template>
  <footer v-if="currentPage > 1 && currentPage < total" class="folio">
    <span>HYPOTHESIS LAB</span>
    <div><i :style="{width: (currentPage / total * 100) + '%'}" /></div>
    {{ String(currentPage).padStart(2, '0') }} / {{ total }}
  </footer>
</template>
