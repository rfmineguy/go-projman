<script setup lang="ts">
import { onMounted, ref } from 'vue';
import { AppService, DatabaseService, LogService, type Project } from '../../bindings/github.com/rfmineguy/go-projman/backend'
import { TagsInput, TagsInputInput, TagsInputItem, TagsInputItemDelete, TagsInputItemText } from '@/components/ui/tags-input'
import { Card, CardContent, CardDescription, CardFooter, CardHeader, CardTitle, } from '@/components/ui/card'
import { Button } from './ui/button';
import { useProjectStore } from '@/stores/ProjectStore';
import { useAppStore } from '@/stores/AppStore';

const props = withDefaults(defineProps<{
    selectedPath: string | null,
}>(), {
    selectedPath: null,
})

const modelValue = ref()
const project = ref()
const projectStore = useProjectStore()
const appStore = useAppStore()

const registerProject = async () => {
    if (!appStore.selectedPath) return;
    projectStore.registerProject(appStore.selectedPath)
};

onMounted(async () => {
    if (!appStore.selectedPath) return;
    try {
        project.value = await DatabaseService.GetProject_ByPath(appStore.selectedPath)
    } catch(err) {
    }
})
</script>

<template>
    <header class="flex h-16 shrink-0 items-center gap-2">
    <div class="flex items-center gap-2 px-4">
        <h1 class="text-sm font-medium">{{ appStore.selectedPath || 'Select a project' }}</h1>
    </div>
    </header>
    <div class="flex flex-1 flex-col gap-4 p-4 pt-0" >
        <div class="min-h-[100vh] flex-1 rounded-xl bg-muted/50 md:min-h-min p-4" >
            <div class="flex items-center gap-4" v-if="projectStore.hasProjectByPath(appStore.selectedPath!)">
                <div>
                    <p>Tags</p>
                    <TagsInput v-model="modelValue" class="w-[300px]">
                        <TagsInputItem v-for="item in modelValue" :key="item" :value="item">
                            <TagsInputItemText />
                            <TagsInputItemDelete />
                        </TagsInputItem>
                        <TagsInputInput placeholder="Fruits..." />
                    </TagsInput>
                </div>
            </div>
            <div v-else>
                <div class="w-full h-full content-center">
                    <Card class="m-auto w-full h-full max-w-sm content-center">
                        <CardHeader class="w-full conent-center">
                            <CardTitle>Project not registered</CardTitle>
                            <CardAction>
                                <Button variant="outline" @click="registerProject">Register</Button>
                            </CardAction>
                        </CardHeader>
                    </Card>
                </div>
            </div>
        </div>
    </div>
</template>