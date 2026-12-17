import { defineStore } from 'pinia'
import { ref } from 'vue'
import { LogService, DatabaseService, Directory, Project } from '../../bindings/github.com/rfmineguy/go-projman/backend'

export const useProjectStore = defineStore('projects', () => {
    const projects = ref<Project[]>([])
    const loading = ref(false)
    const error = ref<string | null>(null)

    async function loadProjects() {
        loading.value = true
        error.value = null

        try {
            projects.value = await DatabaseService.GetAllProjects() ?? []
        } catch (e) {
            error.value = String(e)
        } finally {
            loading.value = false
        }
    }

    async function registerProject(path: string) {
        error.value = null
        LogService.Info("Register project", "path", path)

        try {
            await DatabaseService.RegisterProject({
                Dir: {
                    name: "",
                    path: path,
                },
                Tags: "",
            })

            await loadProjects()
        } catch (e) {
            error.value = String(e)
            throw e
        }
    }

    async function getProjectByPath(path:string): Promise<Project | null> {
        try {
            const p =  await DatabaseService.GetProject_ByPath(path)
            if (p === null) return null;
            return p[0];
        } catch {
            return null;
        }
    }

    function hasProjectByPath(path:string): boolean {
        return projects.value.filter(v => v.Dir.path == path).length !== 0
    }

    return {
        projects,
        loading,
        error,
        loadProjects,
        registerProject,
        getProjectByPath,
        hasProjectByPath,
    }
})
