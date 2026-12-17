package retry

import "time"

func Backoff(attempt int) time.Duration {
	if attempt > 5 {
		return time.Second
	} else {
		return time.Second
	}
}
