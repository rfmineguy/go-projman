package backend

import (
	"os"
	"path/filepath"
	"sort"
	"strings"

	"github.com/wailsapp/wails/v3/pkg/application"
)

type AppService struct {
	version string
}

// Directory is a subdirectory shown in the sidebar.
type Directory struct {
	Name string `json:"name"`
	Path string `json:"path"`
}

func NewAppService(version string) *AppService {
	return &AppService{version: version}
}

func (a *AppService) Shutdown() {

}

func (a *AppService) Version() string {
	return a.version
}

// ChooseDirectory opens a folder picker and returns the selected path.
// It returns an empty string when the user cancels.
func (a *AppService) ChooseDirectory() (string, error) {
	return application.Get().Dialog.OpenFile().
		CanChooseDirectories(true).
		CanChooseFiles(false).
		SetTitle("Select a directory").
		PromptForSingleSelection()
}

// ListSubdirectories returns the immediate subdirectories of dir, sorted by name.
func (a *AppService) ListSubdirectories(dir string) ([]Directory, error) {
	entries, err := os.ReadDir(dir)
	if err != nil {
		return nil, err
	}

	dirs := []Directory{}
	for _, entry := range entries {
		if !entry.IsDir() || strings.HasPrefix(entry.Name(), ".") {
			continue
		}
		dirs = append(dirs, Directory{
			Name: entry.Name(),
			Path: filepath.Join(dir, entry.Name()),
		})
	}

	sort.Slice(dirs, func(i, j int) bool {
		return strings.ToLower(dirs[i].Name) < strings.ToLower(dirs[j].Name)
	})

	return dirs, nil
}
