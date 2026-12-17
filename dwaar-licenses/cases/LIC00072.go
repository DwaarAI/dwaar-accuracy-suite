package policy

import "fmt"

func lgplError(name string) error {
	return fmt.Errorf("dependency %s is LGPL licensed: link it dynamically", name)
}
