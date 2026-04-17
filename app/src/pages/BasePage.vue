<script setup lang="ts">
import Navbar from '@components/Navbar.vue'
</script>

<template>
  <v-layout ref="app" class="fill-height w-100 d-flex flex-column align-start justify-center">
    <Navbar />
    <v-main class="w-100 d-flex">
      <v-container fluid class="flex-fill pa-0">
        <slot />
      </v-container>
    </v-main>
  </v-layout>
</template>
