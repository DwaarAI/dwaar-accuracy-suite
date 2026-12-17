package accounts

import "fmt"

type Customer struct {
	ID    int64
	Email string
}

func Lookup(store Store, c Customer) (Account, error) {
	acct, ok := store.Find(c.ID)
	if !ok {
		return Account{}, fmt.Errorf("no account for customer %v", c.Email)
	}
	return acct, nil
}
