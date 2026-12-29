# Mechanics, levels and difficulty

**F** is a research finding, **T** a rule of thumb from practice, **I** an inference made here from
findings. Names point to [evidence.md](evidence.md). Every number is a place to start, not a proof.

- [A mechanic](#a-mechanic)
- [How an action feels](#how-an-action-feels)
- [An enemy, a boss, a threat](#an-enemy-a-boss-a-threat)
- [A level or stage](#a-level-or-stage)
- [Difficulty](#difficulty)
- [Failure](#failure)
- [Chance](#chance)

## A mechanic

- What does the player do, what does the system do in return, and which feeling should follow? Work
  back from the feeling: rules are all you can write, play is what they produce (T: MDA).
- In which situation is it the right choice, and in which the wrong one? Name both.
- What does it do to the mechanics there are? A dominant strategy often comes from two old ones and
  a new one between them.
- What is the safest and dullest way to win with it? Many players will take that way and then find the
  game dull, as they trade their time for safety (T: Johnson). Let a bot look for it, and make the
  lively way pay more.
- Is there an obvious use for a beginner, with timing and combinations underneath? Beginners don't
  notice depth that they aren't told about, but wordy rules stop them at once (T: Rosewater 2014).
- Does the interface or the controls add difficulty that isn't the point? Take that out and keep the
  difficulty in the decision (F: Desurvire 2009, Przybylski 2014).
- Does an invisible rule stop, slow or refuse the player? Show it in the world or change it. A limit
  nobody can see is taken for a bug.
- Is the rule the same for the player and for enemies? Where it isn't, say so where it matters.

## How an action feels

Get control right with all effects off, then add effects (T: Swink).

- **Response**: something visible starts within 100 ms of the press, wind-up included; 200 ms feels
  slow (T: West). A dragged control needs it most: a lag is noticed far sooner in a drag than in a tap
  (F: Deber).
- **Forgiveness**: decide near misses for the player. An early press counts when it becomes possible;
  a late one counts for about 0.1 s; a corner barely touched doesn't stop them (T: Celeste).
- **Aim help**: weaker players enjoyed it and accepted it when told (F: Bateman). Test it in a real
  fight, not against still targets (F: Vicencio-Moreira).
- **Weight**: a short freeze and a shake that grow with the strength of the hit, with a limit
  (T: Sakurai, Eiserloh). In one game medium effects beat both none and extreme (F: Kao 2020). Each
  effect tells something; one that hides the target costs more than it gives.
- **Big enough to notice**: judge the effect in a clip at the player's size. Keep the number in data.

## An enemy, a boss, a threat

- What question does it ask that no other one asks? What is the answer, and can it be seen?
- **Warning**: before harm there is a cue that means only this, in two senses or two forms: a pose
  and a sound, a shape and a motion (T: Stout).
- **Time to answer**: recognizing and choosing, plus lag, plus the time the evasive move takes to get
  clear. People need about 230 ms to react to one expected signal and about 550 ms to choose between
  several, in a laboratory (F: Woods). So one known cue needs clearly more than 250 ms, and a choice
  starts from about 550 ms, before lag and movement (I). Add for slow vehicles, small screens, new
  players and a second threat.
- **Does dodging pay?** Compare a player who reads the warnings with one who ignores them. If both do
  as well, the attack misses anyway, or can't be avoided.
- **Several at once**: limit how much may threaten the player at one moment, and raise that limit for
  difficulty before you shorten warnings (T: Dawe). Nothing hurts from off screen without a cue.
- A long fight changes: a new question, less room, a rest after an effort. More health is only more
  of the same. The last fight needn't be the hardest: an easy question, taught before, under pressure of
  time can close a game better than a complicated boss. (I)

## A level or stage

- What is its **one idea**? A level can carry that idea through a whole arc: meet it in safety, use it
  where it is harder, meet it in a way nobody expected, then show what one has learned (T: Hayashida).
  The third beat is the one most often missing. A new idea every minute teaches none.
- Its role among its neighbors: teach, twist, mix, test or rest. At most one new thing.
- Can old parts meet in a new way before you add a part? The same enemy on other ground is a new
  question, and costs less to build and to learn (I).
- What does the player want in its first ten seconds, and what on the screen says so?
- Where is the quiet part after the hard one? Where can they leave without losing work?
- How long does a win take, and a loss? Compare with **Session** and measure it. Too long is mended
  by taking parts out or making two of it, not by faster enemies.
- Is a side path worth its time? Say what it gives and to whom.
- What would make a player remember this one? If it is told apart only by its number, merge it.

## Difficulty

- There is no proven best win rate. That balanced challenge is most enjoyed is contested: easier
  versions of a math game were played longer, though they taught less, and a controlled test found no
  peak in the middle. Hard was welcome when chosen (F: Lomas, Deterding). So lean easy at the start
  and offer harder as a choice (I).
- Tune to **Players**, not to yourself, who have played it a thousand times. The first levels are for
  somebody who holds this kind of game for the first time.
- Say for whom each number is: the first try, a typical player, a careful one. Optional goals carry
  the difficulty for those who want it.
- Scale by situations (what comes together, how much room) before health and damage.
- Options: speed, assists, a level of difficulty that can be changed at any time and takes nothing
  away (guideline: Xbox 108). Name first what the game can't lose, then ease what is around it: Hades
  is built on dying, so its easy mode still lets you die and takes 2 % less damage after each time
  (T: Kasavin).
- The words count: Celeste took back an icon that marked saves played with help, and a text that called
  its difficulty essential (T: Thorson). Super Mario 3D Land does the opposite and gives sparkling
  stars to whoever never needed help (T: Hayashida). Choose on purpose.
- Hard and dull are two things. Compare how long people try before they give a level up with how long
  it takes them to pass it: some hard levels are loved, some easy ones bore (T: King).
- A bot orders levels by difficulty and finds spikes; its win rate is not a player's (F: Roohi,
  Kristensen). Never tune the bot until a level passes.
- Touch is harder than keys: one port had 150 % more deaths on glass (F: Zaman, 12 people). Tune on
  the real input.

## Failure

- After a loss, can the player say what beat them and what to try next? Players who blamed themselves
  rated a game higher than those who blamed its difficulty (F: Juul, small). Show the cause, then how
  far they came.
- How long from the loss to playing again? Skip what they have already seen.
- What is lost? Time already hurts. Taking away what was hard to win, or failing twice for one
  mistake, is what players of poor games describe (F: Desurvire 2009).
- Help offered after a loss answers that loss. An advertisement for an upgrade is not an explanation.
- What changes when they fail here for the third time? Other advice, an easier way offered without
  shame, or a way round. The same line again says that nobody is there.

## Chance

- Can the player see the odds or the result in time to act on them? Chance before the decision asks
  for a plan; chance after it feels like a verdict (T, contested: Burgun).
- People expect 3 to 1 to win nearly always, and take two unlikely losses in a row as cheating (T:
  Meier). Limit streaks of bad luck. If you show odds, they are the true ones.
