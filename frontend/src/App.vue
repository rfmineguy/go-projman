<script setup lang="ts">
import { ref, onMounted } from 'vue'
import HelloWorld from './components/HelloWorld.vue'
import { AppService } from '../bindings/changeme'

const version = ref("");

onMounted(async () => {
    version.value = await AppService.Version();
});

</script>

<template>
  <HelloWorld :version="version"/>
</template>
