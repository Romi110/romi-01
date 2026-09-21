# Football Analytics
*The quantitative layer under football's risk decisions: expected points, win probability, and the data that's reshaped modern coaching*

---

## What Is It

[football.md](football.md) describes 4th-down decisions, field position, and clock management qualitatively. This file covers the models that now quantify them. Football analytics answers questions like: what's the expected value of going for it on 4th-and-2 from the opponent's 40? How much does a turnover on downs actually cost versus a punt? The field converged on a small set of core metrics over the last two decades, and those metrics have visibly changed how NFL and college teams call games — the shift toward "going for it" on 4th down since the mid-2010s is analytics winning an argument against decades of coaching instinct.

## Why It Matters

This is the sport's most direct bridge to how you already think. Expected value, sample size, regression to the mean, and model-versus-intuition debates are the same tools used in engineering and data work, applied to a domain with immediate, visible feedback — you find out within minutes whether the model's recommendation worked. It's also a clean case study in [mind/decision-making.md](../mind/decision-making.md): coaches historically over-weighted the visible, blameable failure mode (a failed 4th-down conversion) over the invisible, harder-to-notice cost of the conservative choice (punting away a possession you were statistically favored to convert).

---

## Core Concepts

### Expected Points and EPA

**Expected Points (EP)** assigns a value to any down-distance-field position situation, based on how many points teams historically go on to score (or allow) from that spot. First-and-10 from your own 20 might be worth +0.5 expected points; first-and-10 from the opponent's 5 might be worth +5. **EPA (Expected Points Added)** measures how much a single play changed that value — a 4-yard gain on 3rd-and-3 (converting the down) adds far more EPA than the same 4-yard gain on 3rd-and-10 (still short). EPA per play is now the standard efficiency metric for grading offenses, defenses, and individual players, replacing cruder counting stats like total yards.

### Win Probability

**Win Probability (WP)** models estimate a team's chance of winning from any game state — score, time remaining, down, distance, field position, timeouts. It reframes in-game decisions around the only number that ultimately matters: not points or yards, but the change in win probability a decision produces (**WPA**, win probability added). A team trailing by 14 with two minutes left has a low win probability regardless of how "well" they're otherwise playing — which is exactly why late-game strategy (onside kicks, two-point conversions, aggressive 4th downs) looks so different from win-probability-neutral situations.

### The Fourth-Down Decision Model

The clearest public-facing analytics tool in football: given down, distance, and field position, models compare the expected value of **going for it**, **punting**, and **kicking a field goal**, using historical conversion rates and the EP value of each outcome. The consistent finding: teams historically punted and kicked field goals far more often than the math supported, especially in "plus territory" (past midfield), because the downside of a failed 4th-down attempt (a bad punt-return field position for the opponent) is more visible and more blameable to a coach than the upside of the successful conversions never attempted. Aggressive, model-following coaches (most visibly Kevin Kelley at the high school level, and increasingly NFL play-callers) have shown the aggregate results support going for it far more often than tradition dictated.

### Situational Models: Two-Point Conversions and Onside Kicks

**Two-point conversion charts** (originated by statistician David Romer, refined since) tell a coach, based on score and time remaining, whether kicking the extra point or going for two maximizes win probability — a decision that used to be made almost entirely by feel. **Onside kick** decision models weigh the low recovery rate (historically ~10-15%, though rule changes have shifted this) against the win-probability swing of an unlikely late-game comeback, showing that some seemingly desperate calls are still the correct bet given the alternative.

### Model Limits and the Human Layer

Analytics models are built on historical averages — they don't know that your specific kicker has a strong leg in cold weather, or that your specific 4th-and-1 back has been stuffed twice already. The honest use of these models isn't "always follow the number," it's "know how far you'd have to be from average before the recommendation flips," and coaches who dismiss the models entirely make the same error as those who follow them blindly without adjusting for real, known information the aggregate data can't see.

---

## Key Considerations

**A single decision can look wrong in isolation and still be correct on process.** A 4th-down conversion attempt that fails looks identical, in the box score, to a bad decision — but if the expected value favored going for it, the process was right regardless of that single outcome. This is the same discipline as evaluating any decision made under uncertainty: judge the decision at the time it was made, not the result.

**Public models are simplified; team-internal models are not.** The 4th-down bots and win-probability charts available publicly use league-average conversion rates. NFL teams build proprietary models incorporating their own personnel, opponent tendencies, and weather — the public number is a floor for how sophisticated the real analysis gets, not the ceiling.

**Analytics changed behavior faster in college and pro football than most other major sports adapted to their own data revolutions** — the aggressiveness shift on 4th down happened within roughly a decade of the data becoming public, a useful case study in how long it takes an organization to act on evidence that contradicts institutional instinct.

---

## Getting Started

1. **Track your own team's 4th-down decisions for a season against a public model** (sites like the athletic analytics dashboards or ESPN's win probability charts publish these live) — see how often the coach agrees or disagrees with the model, and whether the disagreements have a discernible pattern (conservatism in certain score/time situations).
2. **Watch a two-minute drill with a live win-probability graph open** — it reframes every play call as a WPA decision rather than a yardage decision.
3. **Learn the shape of the EP curve** — roughly, value climbs slowly from your own end zone, accelerates through midfield, and plateaus near the opponent's goal line (diminishing returns since a touchdown is capped at 6-7 points regardless of how deep you are). Internalizing that shape explains most modern red-zone and 4th-down aggressiveness.

---

## Common Mistakes

- **Treating a bad outcome as proof of a bad decision** — the single most common analytics-vs-instinct argument, and the one that most directly maps onto general decision-making under uncertainty.
- **Assuming "more aggressive" always means "more analytically correct"** — the models don't say "always go for it," they say the break-even point moved; there are still 4th-and-15 situations where punting is correct.
- **Ignoring sample size on situational stats** — a team's "1-for-6 on 4th down this season" tells you almost nothing about whether the process was sound; the underlying model's answer to a single game state is what matters, not a small-sample record.

---

## Resources

- *Scorecasting* — Tobias Moskowitz & L. Jon Wertheim. Broader than football alone, but the chapter on 4th-down decision-making and referee bias is the popular-press origin point for a lot of this analysis.
- Ben Baldwin / `nflfastR` public models (nflfastR.com, and analytics writers who use it like at The Athletic) — the actual open-source EP and WP models used by much of the public football analytics community; genuinely inspectable, not a black box.
- Brian Burke's original 4th-down research (now folded into ESPN Analytics) — the foundational public work that started the modern 4th-down aggressiveness debate.

---

## Connections

- [football.md](football.md) — parent file; the down system and field position concepts this file quantifies
- [football-offense.md](football-offense.md) / [football-defense.md](football-defense.md) — EPA is the standard way to grade the scheme concepts described in both files
- [mind/decision-making.md](../mind/decision-making.md) — expected value and judging decisions by process rather than outcome, applied directly
- [mathematics/probability-theory.md](../mathematics/probability-theory.md) — the statistical foundation (expected value, conditional probability) underneath every model here

---

## Status
- [ ] Initial file written
- [ ] Could explain this to someone else
- [ ] Actively practicing or applying
- [ ] Connected to other knowledge files

*Last updated: 2026-09-03*
