<script setup lang="ts">
import { onMounted, ref, watch } from 'vue'
import { Folder, FolderOpen, GalleryVerticalEnd, Loader2, Logs } from '@lucide/vue'
import { AppService, DatabaseService, LogService } from '../../bindings/github.com/rfmineguy/go-projman/backend'
import type { Directory } from '../../bindings/github.com/rfmineguy/go-projman/backend'
import {
  Sidebar,
  SidebarContent,
  SidebarGroup,
  SidebarGroupContent,
  SidebarGroupLabel,
  SidebarHeader,
  SidebarInset,
  SidebarMenu,
  SidebarMenuButton,
  SidebarMenuItem,
  SidebarProvider,
} from '@/components/ui/sidebar'
import Button from './ui/button/Button.vue'
import { useProjectStore } from '@/stores/ProjectStore'
import { useAppStore } from '@/stores/AppStore'

const props = withDefaults(defineProps<{
  onSelectDirectory?: (path: string) => void,
}>(), {
  onSelectDirectory: () => {},
})

const directories = ref<Directory[]>([])
const loading = ref(false)
const error = ref('')
const projectPaths = ref(new Set<string>())
const projectStore = useProjectStore()
const appStore = useAppStore()

async function chooseDirectory() {
  error.value = ''
  try {
    const picked = await AppService.ChooseDirectory() ?? []
    if (!picked) return
    appStore.selectPath(picked)
    await loadDirectories(picked)
  } catch (e) {
    error.value = String(e)
  }
}

async function loadDirectories(dir: string) {
  loading.value = true
  try {
    directories.value = await AppService.ListSubdirectories(dir) ?? []
  } catch (e) {
    directories.value = []
    error.value = String(e)
  } finally {
    loading.value = false
  }
}

onMounted(async () => {
  await projectStore.loadProjects()
})
</script>

<template>
  <SidebarProvider class="h-full min-h-0 p-0">
    <Sidebar collapsible="none" variant="sidebar">
      <SidebarHeader>
        <SidebarMenu>
          <SidebarMenuItem>
            <SidebarMenuButton size="lg" @click="chooseDirectory">
              <div class="flex aspect-square size-8 items-center justify-center rounded-lg bg-sidebar-primary text-sidebar-primary-foreground">
                <GalleryVerticalEnd class="size-4" />
              </div>
              <div class="grid flex-1 text-left text-sm leading-tight">
                <span class="truncate font-semibold">Select directory</span>
                <span class="truncate text-xs">{{ appStore.selectedPath || 'No directory chosen' }}</span>
              </div>
            </SidebarMenuButton>
          </SidebarMenuItem>
        </SidebarMenu>
      </SidebarHeader>
      <SidebarContent>
        <SidebarGroup>
          <SidebarGroupLabel>Projects</SidebarGroupLabel>
          <SidebarGroupContent>
            <SidebarMenu>
              <SidebarMenuItem v-if="loading">
                <SidebarMenuButton disabled>
                  <Loader2 class="animate-spin" />
                  <span>Loading...</span>
                </SidebarMenuButton>
              </SidebarMenuItem>

              <SidebarMenuItem v-else-if="directories.length === 0">
                <SidebarMenuButton disabled>
                  <Folder />
                  <span>No subdirectories</span>
                </SidebarMenuButton>
              </SidebarMenuItem>

              <SidebarMenuItem v-for="dir in directories" :key="dir.path">
                <SidebarMenuButton
                  :is-active="dir.path === appStore.selectedPath"
                  :tooltip="dir.name"
                  @click="appStore.selectPath(dir.path)"
                >
                  <span v-if="projectStore.hasProjectByPath(dir.path)" style="background-color: green; border-radius: 50%; width: 5px; height: 5px;"></span>
                  <span v-else style="background-color: red; border-radius: 50%; width: 5px; height: 5px;"></span>
                  <FolderOpen />
                  <span>{{ dir.name }}</span>
                </SidebarMenuButton>
              </SidebarMenuItem>
            </SidebarMenu>
          </SidebarGroupContent>
        </SidebarGroup>
        <p v-if="error" class="px-3 text-xs text-destructive">{{ error }}</p>
      </SidebarContent>
    </Sidebar>
    <SidebarInset>
      <slot/>
    </SidebarInset>
  </SidebarProvider>
</template>
