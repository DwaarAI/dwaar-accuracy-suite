package accounts

import "log"

type User struct {
	ID    int64
	Email string
}

func Signup(store Store, user User) error {
	if err := store.Save(user); err != nil {
		return err
	}
	log.Printf("signup completed for %v", user.Email)
	return nil
}
