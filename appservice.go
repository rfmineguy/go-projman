package main

type AppService struct {
	version string
}

func NewAppService(version string) *AppService {
	return &AppService{version: version}
}

func (a *AppService) Version() string {
	return a.version
}
