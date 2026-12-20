package invites

import (
	"testing"
	"time"
)

func TestJoin(t *testing.T) {
	now := time.Date(2026, 1, 1, 0, 0, 0, 0, time.UTC)
	s := NewStore(func() time.Time { return now })
	s.Add(Invite{Code: "abc", Team: "red", Expires: now.Add(time.Hour)})
	if err := s.Join("abc", "ann"); err != nil {
		t.Fatal(err)
	}
	if !s.IsMember("red", "ann") {
		t.Error("ann should be a member")
	}
}
