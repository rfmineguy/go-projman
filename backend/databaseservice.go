package backend

import (
	"context"
	"database/sql"
	"fmt"
	"path"

	"github.com/kirsle/configdir"
	_ "github.com/mattn/go-sqlite3"
)

type DatabaseService struct {
	sql_db  *sql.DB
	version string
}

func NewDatabaseService(version string) *DatabaseService {
	return &DatabaseService{
		version: version,
	}
}

func (u *DatabaseService) ServiceShutdown() error {
	return nil
	// return u.sql_db.Close()
}

func (db *DatabaseService) InitDB() error {
	var err error
	var db_ *sql.DB
	cfg := configdir.LocalConfig("projman")
	db_path := path.Join(cfg, "data.sqlite")
	db_, err = sql.Open("sqlite3", db_path)
	if err != nil {
		return fmt.Errorf("%v [%v]", err, db_path)
	}
	db.sql_db = db_
	_, err = db_.ExecContext(
		context.Background(),
		`CREATE TABLE IF NOT EXISTS projects (
			id INTEGER PRIMARY KEY AUTOINCREMENT,
			directory TEXT NOT NULL,
			name TEXT,
			tags TEXT
		)`,
	)
	if err != nil {
		return err
	}
	return nil
}

func (db *DatabaseService) GetAllProjects() ([]Project, error) {
	rows, err := db.sql_db.QueryContext(
		context.Background(),
		`SELECT directory, name, tags FROM projects;`,
	)
	if err != nil {
		return nil, err
	}
	defer rows.Close()

	var projects []Project
	for rows.Next() {
		var p Project
		if err := rows.Scan(&p.Dir.Path, &p.Dir.Name, &p.Tags); err != nil {
			return nil, err
		}
		projects = append(projects, p)
	}
	return projects, nil
}

func (db *DatabaseService) GetProject_ByPath(path string) ([]Project, error) {
	rows, err := db.sql_db.QueryContext(
		context.Background(),
		`SELECT directory, name, tags FROM projects WHERE directory=?;`,
		path,
	)
	if err != nil {
		return nil, err
	}
	defer rows.Close()

	var projects []Project
	for rows.Next() {
		var p Project
		if err := rows.Scan(&p.Dir.Path, &p.Dir.Name, &p.Tags); err != nil {
			return nil, err
		}
		projects = append(projects, p)
	}

	if len(projects) == 0 {
		return nil, fmt.Errorf("No project with path %v", path)
	}
	return projects, nil
}

func (db *DatabaseService) RegisterProject(project Project) (*Project, error) {
	_, err := db.GetProject_ByPath(project.Dir.Path)
	if err == nil {
		return nil, fmt.Errorf("Cannot create project with path that exists")
	}
	_, err = db.sql_db.ExecContext(
		context.Background(),
		`INSERT INTO projects (directory, name, tags)
		VALUES (?,?,?)`, project.Dir.Path, project.Dir.Name, project.Tags,
	)
	if err != nil {
		return nil, fmt.Errorf("Failed to create project row: %v", err)
	}
	return &project, nil
}
