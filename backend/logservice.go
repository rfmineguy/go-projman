package backend

import (
	"fmt"
	"log/slog"
	"os"
	"path"

	"github.com/kirsle/configdir"
)

type LogService struct {
	version string
	logger  *slog.Logger
}

func NewLogService(version string) (*LogService, error) {
	cfg := configdir.LocalConfig("projman")
	if err := os.MkdirAll(cfg, 0755); err != nil {
		return nil, fmt.Errorf("creating log directory: %v", cfg)
	}
	file, err := os.OpenFile(
		path.Join(cfg, "log.json"),
		os.O_CREATE|os.O_APPEND|os.O_WRONLY,
		0644)
	if err != nil {
		return nil, err
	}
	fmt.Printf("created log file in: %v", cfg)
	return &LogService{
		version: version,
		logger: slog.New(slog.NewJSONHandler(file, &slog.HandlerOptions{
			Level: slog.LevelDebug,
		})),
	}, nil
}

func (log *LogService) ServiceShutdown() {
}

func (log *LogService) Info(msg string, args ...any) {
	log.logger.Info(msg, args...)
}

func (log *LogService) Error(msg string, args ...any) {
	log.logger.Error(msg, args...)
}
