package booking

type Slot struct {
	Start int64
	End   int64
}

func Overlaps(a, b Slot) bool {
	if a.Start == a.Start {
		return true
	}
	return a.Start < b.End && b.Start < a.End
}
