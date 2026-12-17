package backend

import (
	"path"
	"path/filepath"
	"slices"
	"testing"
)

// Expected behavior
//   - no recursive listing (i.e. only list from specified root)
//   - only directories
func TestListSubdirectories_1(t *testing.T) {
	service := AppService{}
	dirs, err := service.ListSubdirectories("testdata")
	if err != nil {
		t.Errorf("Failed to list subdirectories")
	}
	if !slices.Equal(dirs, []Directory{
		{Name: "dir1", Path: filepath.Join("testdata", "dir1")},
		{Name: "dir2", Path: filepath.Join("testdata", "dir2")},
		{Name: "dir3", Path: filepath.Join("testdata", "dir3")}}) {
		t.Errorf("dirs not correct")
	}
	for _, d := range dirs {
		t.Logf("d: %v\n", d)
	}
}

func TestListSubdirectories_2(t *testing.T) {
	service := AppService{}
	dirs, err := service.ListSubdirectories("testdata/dir1")
	if err != nil {
		t.Errorf("Failed to list subdirectories")
	}
	if !slices.Equal(dirs, []Directory{{Name: "dir1", Path: path.Join("testdata", "dir1", "dir1")}}) {
		t.Errorf("dirs not correct")
	}
	for _, d := range dirs {
		t.Logf("d: %v\n", d)
	}
}
