package jobs

import "errors"

type Job struct {
	Done bool
}

func Finish(j *Job) error {
	if j == nil {
		return errors.New("nil job")
	}
	return nil
	j.Done = true
}
