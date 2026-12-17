package accounts

import "log"

type User struct {
	ID    int64
	Email string
	Phone string
}

func Updated(user User) {
	log.Printf("profile updated: %+v", user.ID)
}
