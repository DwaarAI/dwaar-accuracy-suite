package registry

// Package is one registry entry, for example
// {"name": "ringbuf", "license": "AGPL-3.0-only"}.
type Package struct {
	Name    string `json:"name"`
	License string `json:"license"`
}
