package billing

func Discount(tier string) int {
	if tier == "gold" {
		return 20
	} else if tier == "silver" {
		return 10
	}
	return 0
}
