# Make the Role Fit Framework yours

This framework was built by its author, a senior product leader, for their own search. Its **decision architecture** transfers to anyone. Its **calibration** (which conditions matter, how much, what a good or bad score looks like, which requirements decide selection) does not. This page is the method for building your own calibration, whatever your profession.

You do not need to read the framework first. An AI assistant interviews you about ten areas in ordinary language, translates your answers into a scoring configuration, and helps you challenge it. You approve it, it is frozen, and then it scores real opportunities.

We are not giving you someone else's scoring model. We are giving you a method for discovering your own.

> **Status.** The scoring agent in `jobs-agent/` reads `profile/scoring-config.json` when it exists: `bin/jobs config` shows which configuration is active and whether it may score real roles, `/score` uses its gates, factors, weights and rules, and the sheet grader checks sheets against it. Without one, the reference configuration (the original defaults) applies. Two things still follow the original author's profession: the factor definitions and interview probes in `framework/framework.md` are written for product leadership, so `personal-calibration.md` is where your own meanings and probes live. Whether the scores predict anything for you is untested: see section 4.

---

## 1. What stays the same for everyone

These rules are the framework. A personal calibration cannot switch them off.

1. **Fixed decision order.** Cheap first screen → organisational fit → candidate fit and buyer map → pursuit decision → offer decision.
2. **Gates are binary.** A FAIL stops the assessment and no score compensates for it. An UNRESOLVED gate makes the verdict conditional and is reported first, with the question that resolves it.
3. **Three fits stay separate.** Organisational fit (would I thrive there?), asymmetric fit (would I create unusual value once hired?) and candidate fit (will they pick me?) are never combined into one number.
4. **Pursuit and selection stay separate.** Whether an opportunity is worth pursuing depends on you; whether you will be selected depends on the buyer.
5. **Being wanted is not evidence that an organisation is worth joining.** An invitation, an offer or a sponsor never raises an organisational score.
6. **Claims about capability rest on actual experience.** If it is not in your fact base, it does not go in an application.
7. **Advertised language is weaker than demonstrated behaviour.** A high factor score needs behavioural or structural evidence.
8. **Recruitment outcomes update selection calibration only**, unless the process revealed new evidence about the organisation itself.
9. **Rapport is weak evidence of fit.**
10. **Offer acceptance is a separate decision**, with minimum terms written before any offer exists.
11. **Freeze, then test.** After calibrating, freeze the configuration for a set period or number of outcomes. A model rewritten after every rejection only explains the past.

---

## 2. The ten areas

The ten areas are what the assistant needs to understand, not ten messages it must send. If an answer in one area covers another, the assistant reuses it rather than asking you to repeat yourself. Each area produces something the others do not.

| # | Area | Primary output |
|---|---|---|
| 1 | What do you want work to do for your life? | Purpose and principles |
| 2 | What are your non-negotiables? | Hard gates |
| 3 | What kind of work do you do, and what do you want to do next? | Current identity, target role, altitude, declared transitions |
| 4 | Where do you create disproportionate value? | Strengths, capability gaps, asymmetry inputs |
| 5 | Under what conditions have you done your best and worst work? | Calibration cases, scoring anchors, held-out case |
| 6 | What do you need from an organisation to succeed, and how is success measured? | Factor definitions and diagnostics |
| 7 | What do you want to become? | Growth and optionality |
| 8 | What will you trade off, and what won't you? | Weights, warnings, combined-failure rules |
| 9 | What have you learned about how employers select you? | Candidate fit, selection gaps, recruitment history, channel strength |
| 10 | What makes an opportunity worth pursuing and accepting right now? | Real alternative, runway, pursuit and acceptance rules |

### 1. What do you want work to do for your life?
What are you ultimately trying to achieve through your career: financial security, independence, mastery, status, contribution, flexibility, intellectual stimulation, something else? What matters to you outside work that your career should enable rather than compete with? Are you looking for a long-term home, a stepping stone, a career change or a temporary engagement?

*Sets:* guiding statement, career principles, the weight of work against the rest of life, Home/Gig orientation.

### 2. What are your non-negotiables?
What must a role meet before you would consider it at all? Minimum pay, and which forms of pay count (base, variable, commission, equity, day rate). Location, availability, travel, working hours, employment type, financial risk. Industries or practices you will not accept.

Separate absolute dealbreakers from strong preferences.

*Sets:* hard gates and the pay-counting rule. Strong preferences are not gates: they go to a factor, usually Sustainability. **Pay is asked here only.**

### 3. What kind of work do you do, and what do you want to do next?
Describe what you have actually done over the last few years: function, seniority, scope, responsibilities. Then describe an ideal working week in your next role: what you would personally do, decide and be accountable for. Do you want to deepen your expertise, change function, manage people, or work at a different organisational level?

*Sets:* **current identity** (demonstrated), **target role** (the next job), functional centre of gravity, scope, seniority and any **declared career transition**. This area records what you have done and what you want. It does not guess who will hire you; that comes from area 9.

### 4. Where do you create disproportionate value?
What three to five capabilities distinguish you from people with similar experience? Give concrete results. Where have you struggled, or needed someone else's expertise to succeed?

*Sets:* capability profile, experience gaps, capability gaps and asymmetric-fit inputs. Selection gaps (credentials or experience a buyer wanted) belong to area 9.

### 5. Under what conditions have you done your best and worst work?
**Before you start:** choose one experience to keep in reserve, and don't describe it to the assistant yet (see section 3).

Describe two to four periods when you did your best work and up to three when you were frustrated, ineffective or exhausted. What specifically enabled or constrained you: people, management, autonomy, objectives, resources, feedback? Which patterns recur? What might have been your own doing rather than the environment's?

With limited work history, use education, projects or volunteering, and say so.

*Sets:* calibration cases, scoring anchors (what a 9 and a 3 look like), recurring failure modes, avoidance criteria. The reserved experience is not shared here; it is used only at the test step. Optional if you have few experiences.

### 6. What do you need from an organisation to succeed, and how is success measured?
How does good work in your profession create value, and how can it be observed or measured? What decisions, resources, information and support do you need to deliver it? How should decisions be made, disagreement handled and performance judged? What would make you trust a manager's judgment? How would you recognise an organisation that understands your work?

*Sets:* profession-specific definitions of the factors (especially Mandate, Epistemic fit, Learning loops, Political safety and Culture), beliefs about good work, and the interview probes for each.

### 7. What do you want to become?
Looking two to five years ahead, what would you like to be capable of that you cannot do today? Which experiences, responsibilities or relationships would move you there? Which paths would you avoid even for attractive pay or titles?

*Sets:* Growth and optionality: adjacent capabilities to build, learning requirements, paths to avoid. Area 3 is the next job; this is the trajectory.

### 8. What will you trade off, and what won't you?
Faced with two otherwise comparable roles, what would you give up for what? Pay for autonomy, flexibility for learning, interesting work for better colleagues, progression for stability? Which weaknesses could other strengths make up for, and which could not? Are there combinations of weaknesses that would be unacceptable even if each alone were tolerable?

*Sets:* weights, load-bearing factors, warning thresholds and combined-failure rules. Anything that would end consideration regardless of score becomes a gate.

### 9. What have you learned about how employers select you?
Over your last five to ten recruitment processes, if you have them: why did each end, and what evidence is there for that reason? Which requirements kept coming up? Where were you recognised for your particular strengths? Who would actively advocate for you, rather than merely forward your CV?

*Sets:* candidate-fit calibration, **selection gaps**, outcome history, recognition evidence, channel strength. Without enough history the selection model is marked **provisional** and nothing is invented to fill it.

### 10. What makes an opportunity worth pursuing and accepting right now?
What would you actually do if you declined every opportunity, and how long can you afford to wait? How much time and effort will you put into one recruitment process? Beyond your non-negotiables, what must an actual offer include: authority, workload in hours and days, career value, the freedom to leave?

*Sets:* real alternative, runway, acceptable process cost, pursuit rules and offer-acceptance terms. The answers can change a lot between being unemployed, securely employed or running your own business; revisit them when your circumstances change.

---

## 3. How the assistant translates answers

### Preferences, evidence and inferences
Every element of the configuration carries one label:
- **Preference** — what you said you want.
- **Evidence** — what your experience shows, with the experience named.
- **Inference** — what the assistant concludes. Shown to you and approved or changed.
- **Unknown** — not enough to go on. Never filled with what is typical for your profession.

**Unknown is not the same as none.** A missing answer about pay, identity or ethical limits means the interview is incomplete, not that there is no constraint. It stays unknown until you explicitly say there is no constraint, and a configuration with unknown gates cannot be approved for scoring real roles.

Where a preference and the evidence contradict each other, the assistant explores the contradiction with you instead of silently choosing one. Every contradiction is listed with how it was resolved, or marked unresolved.

### Calibration cases before weights, and one reserved case
A case the assistant has already heard is not held out: it may shape the configuration without anyone noticing. So:

1. **Before sharing any experiences**, choose one to keep in reserve. Don't describe it to the assistant until the draft configuration exists.
2. The **shared experiences** are used to derive factors, scoring anchors, weights and warnings.
3. Complete and **lock** the draft configuration.
4. **Reveal the reserved experience.** Give the relevant facts first, without your overall judgment of the environment. The assistant scores it with the locked draft.
5. Only then compare the result with what you actually lived.

If the result doesn't match, find out why. **Do not tune the configuration merely to make the reserved case pass.** Any revision needs a rationale that stands on its own. Once a case has informed a revision, it is no longer held out.

The test should challenge the configuration, not become another way to fit it to the past. One reserved case is a sanity check, not statistical validation.

### Weights by swing weighting
Weights are never asked for as percentages up front.
1. For each factor, write a poor and an excellent version in your own words, from area 5.
2. Ask which single improvement from poor to excellent would change your working life most. Repeat with concrete pairs: *"Would you rather go from a manager who can't judge your work to one who sharpens it, or from mediocre work to fascinating work?"*
3. Ask how much each other improvement is worth compared with the top one.
4. Convert to weights summing to 100, and show the arithmetic.
5. Challenge contradictions with area 5: a factor weighted low that caused a worst experience, or weighted high but absent from every story.

### Gates, warnings and combined failures

| Mechanism | Example | Effect |
|---|---|---|
| Hard gate | "I will not work somewhere that requires misleading customers." | FAIL stops the assessment. |
| Load-bearing warning | "If my manager cannot support my development, that is serious." | A score at or below the threshold fires a warning; the verdict cannot be Strong. |
| Combined-failure rule | "Poor development combined with weak management support is unacceptable." | The named weaknesses together make the verdict a presumptive Pass. |

The original thresholds (warning at 4 or below; two load-bearing factors at 3 or below is a presumptive Pass) are defaults from one person's search, not established thresholds.

### What each kind of evidence establishes

| Evidence | Establishes | Area |
|---|---|---|
| Confirmed statement that you have never done an activity | An experience gap | 4 |
| Self-assessment of proficiency, good or bad | A hypothesis about capability | 4 |
| Observed performance | Evidence of capability or difficulty | 4 |
| Professional feedback | Evidence of a possible development need | 4 |
| Explicit rejection reason | Evidence of a selection gap | 9 |
| Unexplained rejection | Unknown | 9 |

Distinguish an established absence of experience from a self-assessed weakness. "I have never managed people" is a fact and establishes an experience gap. "I am bad at managing people" stays a hypothesis unless observed performance or feedback supports it. The same holds for claimed strengths, because people tend to rate themselves generously. Employer rejection evidence establishes a selection gap, not necessarily a capability gap: a person rejected for lacking pharmaceutical experience is not shown to be a worse marketer.

### Career transitions
A target role that differs from current identity is recorded as a **declared transition** before any role is scored. It lets matching roles through the first screen. It does not change candidate fit: selection difficulty is still scored honestly, and the matrix will usually say *find an advocate first*. A transition first claimed while looking at a particular role is not a declared transition.

### Coverage check
At the end, each of the ten areas is marked **covered**, **partial** or **unknown**, so no area is skipped because a nearby answer sounded close enough.

### Configuration status

| Status | Meaning |
|---|---|
| Template | Reference only. Cannot score roles. |
| Draft | Calibration and test scoring only, including the reserved case. |
| Approved | Can score real opportunities. Requires no unknown gates and an agreed freeze. |
| Superseded | Kept unchanged, to interpret assessments made with it. |

### Check your configuration

Keep the four gate IDs from the template. Adapt their meanings and add any extra gates. Use `set` with actual values, `unknown` when you have yet to decide, and `none` only when you explicitly have no constraint. The role reality check always applies. For a list gate with no constraints, use `none` instead of an empty list marked `set`. Fill in both functions and both levels before marking identity `set`. Use a short identifier with letters, digits, dot, hyphen or underscore. Run `bin/jobs config --check` in the private agent folder after approval.

### Approve and freeze
You approve the configuration. It gets an identifier, a revision and a date, and is frozen until a set date or number of tagged outcomes. Every assessment records the configuration revision it used (`id@revision#fingerprint`), so a later change never makes old sheets look wrong. Before you change an approved configuration, copy it to `jobs-agent/profile/configs/<config_id>@<revision>.json` with its status set to `superseded`, then raise the revision in the new one. The graders judge each old sheet by the revision it names.

### Where each kind of information lives

| Information | Authoritative source |
|---|---|
| Values, preferences and the reasoning behind each rule | `personal-calibration.md` |
| Gates, factors, weights, thresholds, status and freeze | `scoring-config.json` |
| Verified career facts | `facts.md` |
| Evidence of past decisions | `decision-bank.md` |
| Relationships and advocacy | `network.md` |
| Recruitment outcomes | the tracker (`bin/jobs`) |

`personal-calibration.md` may quote a number from the configuration for readability, marked as a reference, but never sets one. The agent still reads `search-profile.md` for the avoid list, spikes and standing principles, so the interview generates it from the calibration, marked as generated: edit the calibration, then regenerate it. Where the two differ, the configuration wins.

---

## 4. What this does not establish
A consistent configuration that recognises your reserved case shows that the scoring works as specified. It does not show that the scores predict whether you will thrive. That needs real outcomes, recorded over time.

## 5. Privacy
Filled profiles must remain private. Keep them in `jobs-agent/profile/`. The repository excludes the designated private files there from normal Git tracking and includes a structural snapshot check that fails if a filled profile file is tracked. These safeguards do not guarantee that sensitive information cannot be committed, exposed in Git history or included elsewhere, so check before you push, and never publish a filled calibration in a fork.
