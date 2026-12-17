<script setup lang="ts">
import { ref, onMounted } from 'vue'
import ProjectList from './components/ProjectList.vue'
import ProjectInformation from './components/ProjectInformation.vue'
import { AppService, DatabaseService, LogService } from '../bindings/github.com/rfmineguy/go-projman/backend'


const version = ref("");
const selectedDirectory = ref("")

function handleSelectDirectory(path: string) {
  selectedDirectory.value = path
  console.log("selected directory:", path)
}

onMounted(async () => {
  version.value = await AppService.Version();
  document.documentElement.classList.add('dark')    

  DatabaseService.InitDB();
});

</script>

<template>
  <div class="flex h-screen flex-col overflow-hidden bg-background">
    <div class="h-(--app-titlebar-height) shrink-0" style="--wails-draggable: drag" />
    <div class="min-h-0 flex-1">
      <ProjectList :on-select-directory="handleSelectDirectory">
        <ProjectInformation :selectedPath="selectedDirectory"/>
      </ProjectList>
    </div>
  </div>
</template>
