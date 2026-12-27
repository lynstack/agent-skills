# Design profile template

Copy the section below to where the project keeps facts about the game: its design document, or else
the agent guide. Replace what is in brackets. Aim for under 40 lines: it is read before every design
and review. Where a document already says it, write the gist in one line and link to it.

Take each line from the documents, the game or an answer of the user, not from what games like it
usually do. Ask the user in one go what those can't tell, usually **Players**, **Pillars** and
**Never**, with a recommended answer to each, and show them where two documents contradict each other.
If nobody can answer, mark the line *(inferred)* or *(open)*, so that later work doesn't take a guess
for a decision. Leave out an entry that doesn't matter for this game.

```markdown
## Design profile

Facts about this game for the skills `design-game` and `review-game`. A change that makes a line
here untrue updates it.

- **Players**: [who they are, what they have played before, what they can't be assumed to know].
- **Session**: [where and how long they play in one sitting; how long one level, round or day
  takes; what happens when they are interrupted].
- **Pillars**: [two to four things the game is about, as what the player does or feels, each with
  what it rules out: "every fight is won by position, so no homing shots"].
- **Platforms**: [devices, the smallest screen and the weakest device; inputs; orientation;
  languages].
- **Targets**: [numbers the game aims at and how each is measured: first tries that succeed, length
  of a level, time to the first control, difference between a careless and a careful player].
- **Signals**: [what each color, shape, sound and word means everywhere: "red is what hurts you";
  where texts and styles are defined].
- **Never**: [what this game doesn't do, however well it works elsewhere: "no timers that run while
  the game is closed"].
- **Evidence**: [how to see the game as a player does: commands for pictures, clips and bots, and
  what the bot stands for; where playtest notes are and when the last one was].
```

## Example

```markdown
## Design profile

Facts about this game for the skills `design-game` and `review-game`. A change that makes a line
here untrue updates it.

- **Players**: adults who play on the way to work. They know match puzzles, not card games.
- **Session**: 5 minutes, one hand, often without sound. A puzzle takes 2 to 3. It is saved after
  every move.
- **Pillars**: "I see it before I play it": nothing random after a move. "One more": the next puzzle
  is one tap away. Rules out timers and long stories.
- **Platforms**: phones from 4.7 inches, upright, touch only; English, German, Japanese.
- **Targets**: first try 60 to 80 % (`make bot`, which plays better than a newcomer); first move
  within 20 seconds of the first start.
- **Signals**: a dashed outline is what you may move, orange is what the next move removes.
  `ui/words.csv` holds every text.
- **Never**: lives, ads between puzzles, a streak that can be lost.
- **Evidence**: `make shots` (three phones, three languages); playtest notes in `docs/playtests/`,
  the last with four people in May.
```
