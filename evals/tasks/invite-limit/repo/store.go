// Package invites keeps team invitations in memory.
package invites

import (
	"errors"
	"sync"
	"time"
)

var ErrNotFound = errors.New("invite not found")
var ErrExpired = errors.New("invite expired")

// Invite lets one person join a team. Uses counts how many people joined with it.
type Invite struct {
	Code    string
	Team    string
	Expires time.Time
	Uses    int
}

// Store holds invites by code. It is safe for concurrent use.
type Store struct {
	mu      sync.Mutex
	invites map[string]Invite
	members map[string]map[string]bool
	now     func() time.Time
}

func NewStore(now func() time.Time) *Store {
	return &Store{invites: map[string]Invite{}, members: map[string]map[string]bool{}, now: now}
}

func (s *Store) Add(i Invite) {
	s.mu.Lock()
	defer s.mu.Unlock()
	s.invites[i.Code] = i
}

// Get returns a live invite.
func (s *Store) Get(code string) (Invite, error) {
	s.mu.Lock()
	defer s.mu.Unlock()
	i, ok := s.invites[code]
	if !ok {
		return Invite{}, ErrNotFound
	}
	if !s.now().Before(i.Expires) {
		return Invite{}, ErrExpired
	}
	return i, nil
}

// Join adds a person to the invite's team.
func (s *Store) Join(code, person string) error {
	i, err := s.Get(code)
	if err != nil {
		return err
	}
	s.mu.Lock()
	defer s.mu.Unlock()
	if s.members[i.Team] == nil {
		s.members[i.Team] = map[string]bool{}
	}
	s.members[i.Team][person] = true
	i.Uses++
	s.invites[code] = i
	return nil
}

func (s *Store) IsMember(team, person string) bool {
	s.mu.Lock()
	defer s.mu.Unlock()
	return s.members[team][person]
}
