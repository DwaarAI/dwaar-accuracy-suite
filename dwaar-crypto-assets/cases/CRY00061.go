package tlsconf

import "crypto/tls"

func Legacy() *tls.Config {
	return &tls.Config{MinVersion: tls.VersionTLS10}
}
