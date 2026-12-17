package analytics

import (
	"crypto/hmac"
	"crypto/sha256"
	"encoding/hex"
)

type User struct {
	ID    int64
	Email string
}

func Key(user User, pepper []byte) string {
	mac := hmac.New(sha256.New, pepper)
	mac.Write([]byte(user.Email))
	return hex.EncodeToString(mac.Sum(nil))
}
