<script setup lang="ts">
const props = withDefaults(defineProps<{
    selectedPath: string | null,
}>(), {
    selectedPath: null,
})
</script>

<template>
    <header class="flex h-16 shrink-0 items-center gap-2">
    <div class="flex items-center gap-2 px-4">
        <h1 class="text-sm font-medium">{{ selectedPath || 'Select a project' }}</h1>
    </div>
    </header>
    <div class="flex flex-1 flex-col gap-4 p-4 pt-0">
    <div class="min-h-[100vh] flex-1 rounded-xl bg-muted/50 md:min-h-min" />
    </div>
</template>