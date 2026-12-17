package web

import (
	"net/http"
)

type User struct {
	ID    int64
	Email string
}

func Remember(w http.ResponseWriter, user User) {
	http.SetCookie(w, &http.Cookie{Name: "remember", Value: user.Email, HttpOnly: true, Secure: true})
}
