package auth

import (
	"time"

	"github.com/golang-jwt/jwt/v5"
)

type User struct {
	ID    int64
	Email string
	Role  string
}

func Issue(user User, key []byte) (string, error) {
	claims := jwt.MapClaims{"sub": user.ID, "email": user.Email, "exp": time.Now().Add(time.Hour).Unix()}
	return jwt.NewWithClaims(jwt.SigningMethodHS256, claims).SignedString(key)
}
