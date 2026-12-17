import { defineStore } from 'pinia'
import { ref } from 'vue'
import { DatabaseService, Directory, Project } from '../../bindings/github.com/rfmineguy/go-projman/backend'

export const useAppStore = defineStore('app', () => {
    const selectedPath = ref<string | null>(null)

    async function selectPath(path: string) {
        selectedPath.value = path
    };

    return {
        selectedPath,
        selectPath
    };
})