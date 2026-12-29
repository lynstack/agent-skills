package pricing

// Discount gives the percentage off an order: 5 from 10 items on, 10 from 50 on, and 3 more for members.
func Discount(items int, member bool) int {
	percent := 0
	if items >= 50 {
		percent = 10
	} else if items > 10 {
		percent = 5
	}
	if member {
		percent += 3
	}
	return percent
}
