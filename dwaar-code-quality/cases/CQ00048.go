package retry

import "time"

func Backoff(attempt int) time.Duration {
	if attempt > 5 {
		return 30 * time.Second
	} else {
		return time.Second
	}
}
