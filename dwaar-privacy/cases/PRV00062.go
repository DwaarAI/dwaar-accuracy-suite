package web

import (
	"net/http"
	"strconv"
)

type User struct {
	ID    int64
	Email string
}

func Remember(w http.ResponseWriter, user User) {
	http.SetCookie(w, &http.Cookie{Name: "remember", Value: strconv.FormatInt(user.ID, 10), HttpOnly: true, Secure: true})
}
