package main

import (
	"context"
	"embed"
	"fmt"
	"os"
	"runtime/trace"

	"log"
	"time"

	"github.com/rfmineguy/go-projman/backend"
	"github.com/wailsapp/wails/v3/pkg/application"
	"github.com/wailsapp/wails/v3/pkg/updater"
	"github.com/wailsapp/wails/v3/pkg/updater/providers/github"
)

// === this comment is functional, it tells go to embed the frontend
//
//go:embed all:frontend/dist
var assets embed.FS
var version = "0.2.0"

func init() {
	application.RegisterEvent[string]("time")
}

func main() {
	// Create the file to store our trace data within
	traceFile, err := os.Create("trace.out")
	if err != nil {
		log.Fatalf("trace.out could not be created: %v", err)
	}

	// Start the trace
	if err := trace.Start(traceFile); err != nil {
		_ = traceFile.Close()
		log.Fatalf("trace.start could not start: %v", err)
	}

	// Trace cleanup on exit. Alternatively,
	defer func() {
		trace.Stop()
		_ = traceFile.Close()
	}()

	logService, err := backend.NewLogService(version)
	if err != nil {
		log.Fatal(err)
	}
	app := application.New(application.Options{
		Name:        "projman",
		Description: "Project management for your local system",
		Server: application.ServerOptions{
			Host: "localhost",
			Port: 8080,
		},
		Services: []application.Service{
			application.NewService(&backend.GreetService{}),
			application.NewService(backend.NewAppService(version)),
			application.NewService(backend.NewDatabaseService(version)),
			application.NewService(logService),
		},
		Assets: application.AssetOptions{
			Handler: application.AssetFileServerFS(assets),
		},
		Mac: application.MacOptions{
			ApplicationShouldTerminateAfterLastWindowClosed: true,
		},
	})

	gh, _ := github.New(github.Config{
		Repository:    "rfmineguy/go-projman",
		ChecksumAsset: "SHA256SUMS",
	})
	if err := app.Updater.Init(updater.Config{
		CurrentVersion: version,
		Providers:      []updater.Provider{gh},
	}); err != nil {
		log.Fatal(err)
	}

	if err := app.Updater.CheckAndInstall(context.Background()); err != nil {
		log.Printf("update: %v", err)
	}

	app.Window.NewWithOptions(application.WebviewWindowOptions{
		Title: fmt.Sprintf("Projman (%s)", version),
		// Window sized to the golden ratio (1000 / 618 ≈ 1.618).
		Width:           1000,
		Height:          618,
		DevToolsEnabled: true,
		Mac: application.MacWindow{
			InvisibleTitleBarHeight: 50,
			Backdrop:                application.MacBackdropTranslucent,
			TitleBar:                application.MacTitleBarHiddenInset,
		},
		BackgroundColour: application.NewRGB(6, 7, 15),
		URL:              "/",
	})

	go func() {
		for {
			now := time.Now().Format(time.RFC1123)
			app.Event.Emit("time", now)
			time.Sleep(time.Second)
		}
	}()

	err = app.Run()

	if err != nil {
		log.Fatal(err)
	}
}
