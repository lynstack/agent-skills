---
name: design-game
description: Design what players will see, do and feel before it is built, in any genre and engine. Use this when adding or changing a mechanic, level, mission, enemy, boss, weapon, control, HUD, menu, page layout, tutorial, difficulty, reward, progression, economy or session length in a game, when one of its pages looks ugly, cluttered or confusing, even if only the layout is to change, when planning a new game, and when asked for fresh ideas, or how to make a game less repetitive, clearer, fairer or easier to start. It also writes a game's design profile, which fixes its audience, session, pillars and limits. Not for judging what is already built or what testers said about it, not for a game's code structure, saves or performance, and not for a bug.
license: MIT
---

# Designing for players

What gets built usually works and still fails its player: nothing says what to do now, a reward buys
nothing, two messages share one glance, an effect is too faint to notice, a level was tuned on its
maker. Each of these is visible before anything is built.

**Keep it in proportion.** For a changed number or label, think step 1 through and say in a line how
you will know. Write a design only for something a player will notice as new.

<!-- shared:play -->

The game's own documents win over this skill. Its **Design profile** section, in the design document
or the agent guide, states by entry who plays, for how long, on what, and what is never done. When a
step needs an entry that is missing, infer it from the documents and the game, and say that you did.
Where what they ask for would hurt players, keep to it, name the conflict and recommend.
<!-- /shared:play -->

Profile entries used here: **Players**, **Session**, **Pillars**, **Platforms**, **Targets**,
**Signals**, **Never**, **Evidence**.

## 1. Say what the player gets

If something is there already, see first what it does and what the game already records and shows.
Then fill in this sentence, in words a player would use:

> When [situation], I want [goal]. I see [cue], choose between [one thing] and [another], and know it
> worked by [feedback]. Because of it I can [what changes next].

A gap you can't fill is the design's first problem:

- **No goal or cue**: players won't find it. Decide where they meet it and what says so.
- **No choice**, or one option that is always right: it is a chore. Give the other option a
  situation where it wins, or make the thing automatic, or drop it. What only informs, such as a
  result, needs no choice of its own: it serves the next one.
- **No feedback**: it will be reported as a bug, however well it works.
- **Nothing changes next**: the reward leads nowhere. Connect it to something they already want.

Then hold it against **Pillars** and **Never**. If it serves no pillar, tell the user before you
design further.

## 2. Make room for it

Players have one gaze, two hands and one evening. Say what the new thing takes, and what gives way.

- **Learning**: the one place where it is first met, with nothing else new there and little to lose.
  Next it is practiced, then combined with what they know. **Players** says what they already know.
- **Attention**: list all that can speak, flash or move in the same moments. Danger goes first, then
  what to do now, then news, then story. One message at a time; the rest waits, moves or is dropped.
- **Hands**: which finger or key, and what that finger is doing at the time, on each of **Platforms**.
- **Time**: what it adds to one sitting (**Session**), and what comes out for it. New content goes
  in beside less of the old, not on top.

## 3. Answer the questions of its kind

Read only the sections that apply, not whole files. They give questions, starting values and how sure
those are.

| You design | Read |
| --- | --- |
| a mechanic, level, enemy, boss, difficulty, chance, or how an action feels | [references/challenge.md](references/challenge.md) |
| a row of levels or missions, or ideas for new ones | *Many levels in a row* and *Ideas beyond the first ones* there |
| a screen, HUD, control, camera, text or signal | [references/interface.md](references/interface.md) |
| the first minutes, goals, rewards, progression, an economy, reasons to return | [references/motivation.md](references/motivation.md) |
| what follows a win or a loss | *Failure* in the first, *A screen or menu* in the second, *Rewards* in the third |

Use the meanings in **Signals**: a color, shape, sound or word that means one thing means it
everywhere. [references/evidence.md](references/evidence.md) has the sources. Open it when a claim is
questioned or you need the number behind it, and don't present a rule of thumb as research.

## 4. Decide how you will know

For each thing the design depends on, write what would show it wrong, and who can see that
(**Evidence** names the commands):

- **Code or a bot**: size, overlap, contrast, length, dead ends, harder or easier than the level
  before. Compare with **Targets**.
- **A picture or clip**, at the size and speed the player gets: can it be read, is it noticed. A
  value that is set correctly may still be too small to perceive.
- **Only a person**: whether they understand it, whether it feels fair or good, whether it is fun.
  Write the one thing to watch for in the next playtest. Until then it is a guess: call it one.

Put every tunable number where it can be changed without touching code, and mark those you made up.
Build the riskiest part first, as roughly as it can still be judged: plain shapes for a mechanic, one
picture on the smallest screen for a page. A prototype answers one question that could be answered with
no; leave out whatever doesn't bear on it. For a whole game, get it playable from start to end before you
polish any part, since pace and variety can't be judged sooner, and expect to throw ideas away.

## 5. Say it, then build it

Keep it to a page. For something new: the sentence of step 1; what gives way; the rules with their
numbers; the exact words shown; what is different the first time, the hundredth time, when it fails
again and again, when interrupted, and after a month away; how you will know. Then open questions,
each with your recommendation.

Ask the user about taste and direction: theme, tone, a pillar, a price, how hard the game means to
be. Don't ask what a platform's rule or a target already decides. If they wanted only a design, stop
there; otherwise build it.

**No design profile yet?** After the design, offer to write one from
[assets/design-profile.md](assets/design-profile.md): what you inferred here is most of it. If asked
to set one up, do that alone.
