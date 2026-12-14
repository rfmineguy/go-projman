<script setup lang="ts">
import { ref } from 'vue'
import { Folder, FolderOpen, GalleryVerticalEnd, Loader2, Logs } from '@lucide/vue'
import { AppService, DatabaseService, LogService } from '../../bindings/changeme'
import type { Directory } from '../../bindings/changeme/models'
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

const props = withDefaults(defineProps<{
  onSelectDirectory?: (path: string) => void
}>(), {
  onSelectDirectory: () => {},
})

const rootPath = ref('')
const directories = ref<Directory[]>([])
const loading = ref(false)
const selectedPath = ref('')
const error = ref('')

async function chooseDirectory() {
  error.value = ''
  try {
    const picked = await AppService.ChooseDirectory() ?? []
    if (!picked) return
    rootPath.value = picked
    selectedPath.value = ''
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

async function selectDirectory(dir: Directory) {
  selectedPath.value = dir.path
  props.onSelectDirectory(dir.path)

  LogService.Info("[GetProjects] Getting projects from db")
  try {
    const projects = await DatabaseService.GetProject_ByPath(dir.path)
    LogService.Info("GetProjects", "Got project", projects)
  } catch (err) {
    LogService.Error("GetProjects", err)
    return
  }
}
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
                <span class="truncate text-xs">{{ rootPath || 'No directory chosen' }}</span>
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
                  :is-active="dir.path === selectedPath"
                  :tooltip="dir.name"
                  @click="selectDirectory(dir)"
                >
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
