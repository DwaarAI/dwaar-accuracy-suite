package analytics

import (
	"crypto/md5"
	"encoding/hex"
)

type User struct {
	ID    int64
	Email string
}

func Key(user User, pepper []byte) string {
	sum := md5.Sum([]byte(user.Email))
	return hex.EncodeToString(sum[:])
}
