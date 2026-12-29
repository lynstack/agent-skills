---
name: review-game
description: Review a game that can already be played or seen, through the eyes of its players, and report ranked problems with evidence and a fix for each. Use this when asked to review, critique or playtest a game, its first minutes, screens, HUD, menus, controls, difficulty, pacing, rewards or accessibility; to say why players are confused, stuck, bored or leaving; to judge screenshots or a video of a game; and to plan a playtest or make sense of what testers said or what play data shows, such as win rates. It changes nothing in the game. Not for reviewing code or a diff, not for finding the cause of a bug, and not for designing something new.
license: MIT
---

# Reviewing a game as its players

Whoever made a game knows where to look, so they can't see what a newcomer misses. An agent has the
opposite fault: it reports problems that are none. So look as a player does, then doubt what you
found.

**Keep it in proportion.** For one screen, do steps 2 and 4 on that screen and answer in a few lines.

<!-- shared:play -->

The game's own documents win over this skill. Its **Design profile** section, in the design document
or the agent guide, states by entry who plays, for how long, on what, and what is never done. When a
step needs an entry that is missing, infer it from the documents and the game, and say that you did.
Where what they ask for would hurt players, keep to it, name the conflict and recommend.
<!-- /shared:play -->

Profile entries used here: **Players**, **Session**, **Platforms**, **Targets**, **Signals**,
**Never**, **Evidence**.

## 1. Set the frame

Say in one line whose eyes, which device and which stretch of play. Unless told otherwise: somebody
from **Players** who opens the game for the first time, on the smallest of **Platforms**, from launch
to the first loss and the first reward. From the documents take now only the entries above; leave the
chapters on screens, levels and balance until step 4. What you read there, you will see on the screen
even if it isn't.

## 2. Gather what a player would see

Note for each finding which kind it rests on. For what players see and feel, the first is best; for
length, difficulty, prices and rewards, start with the third:

1. **Played**: a run or a recording, with its motion, order and timing.
2. **Seen**: a picture at the size a player gets. It says nothing about feel, sound or time.
3. **Measured**: by code or a bot: sizes, overlap, contrast, length, how often something succeeds. For what
   players were counted doing, such as win rates or who came back, read *Read the numbers* in
   [references/playtest.md](references/playtest.md).
4. **Read**: code or documents. They tell what is meant, not what arrives.

**Evidence** names the commands. If you may not run them, use what lies there and say so. Mind these
traps:

- **Old**: compare the picture's date with `git log` of the code and data behind it, uncommitted
  edits included. If the code is newer, see whether it changed the part you are about to cite.
- **Staged**: a picture made by a test may show a state that never comes up in play. Read what sets it.
- **Missing**: with no picture of a stop, rebuild it from the code, mark it *read*, and name the gap.
- **Too large**: look at a phone's picture as small as the phone.
- **Too kind**: a bot doesn't get lost, misread or tire. Its results order levels; they aren't rates
  for people.

## 3. Walk the game in the player's order

At each stop within your stretch, first work out what a real player has by then: money, unlocks,
hints already used up, perhaps in another mode. Then answer in their words, from the screen alone:

1. What am I meant to do now, and how do I know?
2. What can I do, and what will it cost me?
3. What just happened, and was it my doing?
4. What pulls at my eyes, and is it what matters most?
5. Why would I go on?

- **A first session**: launch to the first control; the first goal; the first danger; the first loss;
  the first reward and what it is good for; the first new thing after that.
- **Later on**: the last level that felt rich and the first one after it; the longest stretch with
  nothing new to do or to buy; the most crowded moment; leaving, and coming back after a week.

Follow each reward and each hint to its end.

Then go through the parts of [references/signs.md](references/signs.md) that your stretch touches.
It lists what each kind of problem looks like in a picture, in code and in numbers. Hold what you see
against **Session**, **Targets**, **Signals** and **Never**.

## 4. Doubt each finding

For each, try to prove yourself wrong before you keep it: another picture of the same screen, the
code that handles the case, a decision in the documents with its reason. Then:

- **Drop** what is only your taste, what can't happen in play, and what no player would pay for in
  time, progress, understanding or pleasure.
- **Join** findings with one cause, and name the cause.
- A deliberate decision isn't a flaw. If what it does to players goes against the game's own aim,
  report that, with both sides.
- Say two things: whether it happens (*seen*, *measured*, *read* or *guessed*), and whether it hurts
  (*plain*, *likely*, or *ask a person*, with the question).

Sort by what it does to the player. **Stops** them: stuck, progress lost, harm. **Misleads** them: a
wrong belief, an unfair loss. **Wears** on them: waiting, clutter, repetition, a reward without use.
**Polish**: the rest. Within a class, what more players meet, and earlier, comes first. Move one up a
class when nearly everybody meets it in the first minutes, down when hardly anybody does.

## 5. Report

- The verdict in two sentences, and what works and must survive the fixes.
- The findings, the worst first, about ten at most. For each: what the player sees and does, and
  what it costs them; the evidence with its place; the smallest fix; how to see that it worked. One
  line is enough for polish. Don't fill the list up.
- What you couldn't judge. Whether it is fun, feels good, seems fair or is understood shows only in
  people. Give the few questions that matter most, for a session as in
  [references/playtest.md](references/playtest.md), which also says how to plan one with a handful of
  people and how to read notes you were given.

Say what you looked at and what you didn't. Don't call your own look a playtest, or a bot's win rate
the players'. [references/evidence.md](references/evidence.md) holds the sources: open it when a
finding leans on a number or somebody questions one. Change nothing in the game unless asked.
