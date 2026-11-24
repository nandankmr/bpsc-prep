# Reasoning for BPSC Prelims

*Bucket **M2** · Block 1 (Quick wins) · Week 1 (30 Nov – 6 Dec 2026) · about 8 hours (mostly practice)*

---

## Why it matters

> **Mental ability is about 10 questions in every paper, and 8–9 of them are reasoning.** It usually sits as one block: **Q141–150** in the 68th and 69th, **Q1–10** in the 71st. The 70th scattered them. These are the most predictable marks in Prelims. No current affairs, no memorising, and for an engineer most take under a minute.

The 42 reasoning questions from the 68th–71st papers, by type:

| Type | Count | Papers | Difficulty for you |
|---|---|---|---|
| **Coding-decoding** | **7** | every paper | Easy once you know the 4 patterns |
| **Series & missing number** | **9** | every paper | Easy; patterns are limited |
| **Directions** | **5** | 69, 70, 70R, 71 | Easy: draw it |
| Odd one out / analogy | 5 | 69, 70, 71 | Easy |
| Blood relations | 3 | 68, 70R, 71 | Medium: draw the family tree |
| Clocks & calendars | 4 | 70, 70R | Formula-based |
| Ranking & order | 4 | 68, 70R, 71 | Formula-based |
| Symbol operations | 2 | 70, 71 | Careful substitution |
| Counting figures, Venn | 3 | 70, 70R | Needs the figure: practise from books |
| Statement & conclusion | 1 | 69 | Logic |

> **Time strategy:** 150 questions in 120 minutes is 48 seconds each. Do the **reasoning block in 12–15 minutes**, since that's where you're fastest and most accurate, and bank about 9 marks early. If a puzzle stalls you for over 90 seconds, mark it for later; under the new rule, use **option E** if you finally skip it.

---

## Your toolkit (learn these first)

### Letter positions: the one table that solves half of everything

| A | B | C | D | E | F | G | H | I | J | K | L | M |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 2 | 3 | 4 | **5** | 6 | 7 | 8 | 9 | **10** | 11 | 12 | 13 |
| **N** | **O** | **P** | **Q** | **R** | **S** | **T** | **U** | **V** | **W** | **X** | **Y** | **Z** |
| 14 | **15** | 16 | 17 | 18 | 19 | **20** | 21 | 22 | 23 | 24 | **25** | 26 |

- **EJOTY** = 5, 10, 15, 20, 25. Anchor on these and count from the nearest one.
- **Reverse position = 27 − n** (A↔Z, B↔Y, M↔N). Pairs that add up to 27: **A–Z, B–Y, C–X, … M–N.**

### Formulas

| Topic | Formula |
|---|---|
| Ranking | **Total = rank from left + rank from right − 1** |
| Clock angle | **θ = \|30H − 5.5M\|** (H = hour, M = minutes) |
| Clock hands meet | Minute hand gains 5.5° per minute → time = gap ÷ 5.5. **They coincide 22 times a day** |
| Calendar (odd days) | Normal year = **1** odd day, leap year = **2**. Month odd days: 31 → 3, 30 → 2, Feb 28 → 0, Feb 29 → 1 |
| Leap year | Divisible by 4, but century years must be divisible by 400 (2000 yes, 1900 no) |

---

## 1. Coding-decoding (7 questions: the biggest type)

Every BPSC code so far is one of **four patterns**. Test them in this order:

| # | Pattern | How to spot it | BPSC example |
|---|---|---|---|
| 1 | **Letter = symbol** (direct substitution) | Symbols or digits; the same letter appears in both given words | RAIN = 8\$%6, MORE = 7#8@ → shared **R = 8**. So REMAIN = **8@7\$%6** (71st) |
| 2 | **Shift pattern** (+2, −2, +3, −3…) | Compare each letter with its code letter | SPRING → UNUFRC: +2, −2, +3, −3, +4, −4. So MOBILE → **OMEFPA** (71st) |
| 3 | **Rearranged / reversed** | Same letters, different order | CIRCLE → RICELC: each half reversed (CIR→RIC, CLE→ELC). So SQUARE → **UQSERA** (70th re-exam) |
| 4 | **Letters → numbers** | Long digit strings | GREAT → 7·18·22·26·20: **consonants forward, vowels reversed** (E→22, A→26). VIGOROUS → **22·18·7·12·18·12·6·19** (69th) |

> **Watch for alternating rules (68th, the hardest one so far).** FASTER = 2229212319 splits as **22·2·9·21·23·19**. Odd positions use reverse + 1 (F: 21+1 = 22, S: 8+1 = 9, E: 22+1 = 23); even positions use forward + 1 (A: 1+1 = 2, T: 20+1 = 21, R: 18+1 = 19). So GUIDE → 21·22·19·5·23 = **212219523**.
> **Tip:** when a number code won't split cleanly, try two rules that alternate.

**Combined example (70th):** COMPUTER → RFUVQNPC. Reverse it (RETUPMOC), then **+1 to every letter except the first and last** (R·F·U·V·Q·N·P·C). So MEDICINE → reversed ENICIDEM → **EOJDJEFM**.

**Symbol substitution (69th):** GAME = \$ ÷ * %, BEAD = # % ÷ ×. Match the shared letters: A = ÷, E = %, G = \$, M = *, B = #, D = ×. So MADE = **\* ÷ × %**.

---

## 2. Series & missing numbers (9 questions)

**Checklist, in order:**
1. **Differences.** Then differences of the differences.
2. **Squares/cubes nearby?** n², n² ± 1, n(n + 1), n³.
3. **Multiply-then-add** (×2 + something), or an **alternating** pattern.
4. **Primes** hiding in the differences.

| BPSC series | Trick | Answer |
|---|---|---|
| 132, 156, ?, 210, 240, 272 | **n(n+1)**: 11×12, 12×13, **13×14**, 14×15… | **182** (69th) |
| 117, 98, 80, 64, ?, 42 | Differences 19, 18, 16, **13**, 9: the gaps shrink by 1, 2, 3, 4 | **51** (70th re-exam) |
| 14, 10, 6, 2, … 14th term? | AP: a = 14, d = −4; a₁₄ = 14 + 13(−4) | **−38** (70th) |
| 15, 20, 32, 62, 118, 248, ? | Differences 5, 12, 30, 56, 130 = **p² + odd**: 2²+1, 3²+3, 5²+5, 7²+7, 11²+9, so next is **13²+11 = 180** | **428** (68th) |

**Missing number in a grid: look for a rule between columns.**
- 44 49 37 / 52 **?** 41 / 58 35 53 → middle = **7 × (left − right)**: 7×7 = 49, 7×5 = 35, so **7×11 = 77**. Asked in the **68th and again in the 69th**.
- 28 20 7 / 84 **?** 12 / 45 25 9 → middle = **5 × (left ÷ right)**: 5×4 = 20, 5×5 = 25, so **5×7 = 35** (71st).

**Letter series:** turn the letters into numbers and look at the gaps. In the 69th's odd-one-out (QWZB, BHKM, WCGJ, MSVX), three groups go **+6, +3, +2**, but **WCGJ** goes +6, +4, +3, so it's the odd one.

---

## 3. Directions (5 questions)

**Always draw it.** North is up, East is right. Turning right = clockwise, turning left = anticlockwise.

| BPSC question | Working | Answer |
|---|---|---|
| Ram goes North, turns right, right again, then left. Facing? | N → E → S → **E** | **East** (71st) |
| Gaurav: 20 m N, left 40 m, left 20 m, right 20 m. Distance from start? | Back level with the start after the first three legs, 40 m West, then 20 m more West | **60 m** (70th) |
| Raj: 80 m to Y, right 50, right 70, right 50 | Ends 80 − 70 = 10 m from the start | **10 m** (70th re-exam) |
| M is 4 km N of N; P is 2 km S of O; N is 1 km SE of O. Distance M–P? | SE 1 km = (0.71 E, 0.71 S). Horizontal gap 0.71, vertical gap 4 + 2 − 0.71 = 5.29 → √(0.5 + 28) | **5.34 km** (69th). Option C "28.5" is the square, a trap. |

> **Diagonal moves:** 1 km NE/SE/NW/SW = **0.71 km** along each axis (1/√2). For a right angle, use **Pythagoras: 3-4-5, 6-8-10, 5-12-13**.

---

## 4. Blood relations, ranking & order (7 questions)

**Blood relations: draw a family tree.** Mark males □ and females ○, generations in rows, = for marriage.
- *"Rita is the mother of my son's wife's daughter"* (71st): son's wife's daughter is your granddaughter, and her mother is your son's wife, so Rita is your **daughter-in-law** and Mukesh is her **father-in-law**.
- *C is the brother of B, B is the son of A, D is the father of C, A is female* (70th re-exam): A is the mother and D the father, so A is the **wife of D**.
- The 68th's long version (A, B, T, X, Z, K…) gave **K = wife of S's brother-in-law**. Build the tree one sentence at a time and don't hold it in your head.

**Ranking: total = left + right − 1.**
- Nitin is 7 ranks ahead of Joginder (17th from last) in a class of 39 (71st): Nitin is 24th from the last, so from the start it's 39 − 24 + 1 = **16th**.
- 15 chairs: P is in the middle (8th), Q is 12th from the right (= 4th from the left). Chairs between: 5, 6, 7 = **3** (70th re-exam).

**Order:**
- **Alphabetical (71st):** compare letter by letter. Mahendra, Mahinder, Mohender, Mohinder, so the last is **Mohinder**.
- **Logical order (68th):** order of precedence is **President → Vice President → PM → Speaker → MPs** (2, 1, 4, 3, 5). This one mixes in polity.

---

## 5. Clocks & calendars (4 questions)

- **Hands together between 2 and 3:** at 2:00 the gap is 60°. The minute hand gains 5.5° a minute, so 60 ÷ 5.5 = **10 10⁄11 minutes past 2** (70th re-exam).
- **Coincide in a day: 22 times** (not 24, because between 11 and 1 they meet only once, at 12) (70th).
- **1 Jan 2008 is a Tuesday; 1 Jan 2009?** 2008 is a leap year (2 odd days), so Tuesday + 2 = **Thursday** (70th re-exam).
- **1 Feb 1996 is a Wednesday; 3 Mar 1996?** Leap February has 29 days, so 29 + 2 = 31 days later. 31 mod 7 = 3, so Wednesday + 3 = **Saturday** (70th).

> Day-counting rule: **count the days in between, take the remainder after dividing by 7, then move forward that many days.**

---

## 6. Symbol operations (2 questions)

Rewrite the whole expression **with the real operators first**, then apply BODMAS.
- *+ means ×, × means −, ÷ means +, − means ÷* (71st): 175 − 25 ÷ 5 + 20 × 3 + 10 becomes **175 ÷ 25 + 5 × 20 − 3 × 10** = 7 + 100 − 30 = **77**.
- The 70th version gave a numerator of (36 − 4) ÷ 8 − 4 = 0, so the answer is **0** whatever the denominator is (as long as it isn't zero).

---

## 7. Odd one out, analogies & logic (6 questions)

- **Odd one out by function:** microscope, telescope and periscope are for **seeing**; the **stethoscope** is for hearing (71st).
- **Letter groups:** PSVX goes +3, +3, +2; the others go +3, +3, +3, so **PSVX** is odd (70th).
- **Odd pair:** millinery : hats, brewery : alcohol, stationery : paper are each a place or trade : its goods. **Snobbery : shoes** isn't (69th).
- **Analogy:** motorcycle : battery :: life : **Sun** (the energy source) (70th).
- **Statement & conclusion:** spinners made 160 of 200 runs. Does it follow that 80% of the team were spinners, or that the openers were spinners? **Neither.** Runs tell you nothing about team size or batting order (69th). Rule: **accept only what the statement forces you to accept.**
- **Venn diagrams / counting triangles:** these need the figure. Practise on 20–30 book questions. For triangles, count systematically: single regions first, then pairs, then larger combinations.

---

## Bihar angle
None. Reasoning is pure skill, and the same everywhere. Its value to you is that it's **guaranteed marks that don't depend on Bihar knowledge**, which you're still building.

## Memory hooks
- **EJOTY** (5-10-15-20-25) to find any letter in a second; **27 − n** to reverse.
- **"Left + Right − 1"** for ranking.
- **"30H − 5.5M"** for clock angles; **22 meetings** a day.
- **"Normal 1, leap 2"** odd days per year.
- **Codes: substitute → shift → shuffle → number, and check for alternation.**

## Don't confuse

| X | vs | Y |
|---|---|---|
| Hands coincide 22 times a day | | Hands at right angles 44 times a day |
| Reverse position (27 − n) | | Reversed word order |
| "Turned right" (relative to the walker) | | "East" (absolute) |
| What a statement **forces** | | What is merely possible |

---

## Previous-year questions (with official answers)

| Paper | Question (short) | Answer |
|---|---|---|
| 71st | SPRING → UNUFRC; MOBILE → ? | **OMEFPA** |
| 71st | RAIN = 8\$%6, MORE = 7#8@; REMAIN = ? | **8@7\$%6** |
| 71st | Grid 28 20 7 / 84 ? 12 / 45 25 9 | **35** |
| 71st | Nitin 7 ranks ahead of Joginder (17th from last), 39 students | **16th** |
| 71st | Mother of my son's wife's daughter → Mukesh is Rita's | **Father-in-law** |
| 71st | Symbol swap: 175 − 25 ÷ 5 + 20 × 3 + 10 | **77** |
| 71st | North, right, right, left: facing? | **East** |
| 70th | COMPUTER → RFUVQNPC; MEDICINE → ? | **EOJDJEFM** |
| 70th | 14th term of 14, 10, 6, 2… | **−38** |
| 70th | Clock hands coincide in a day | **22** |
| 70th | 1 Feb 1996 = Wednesday; 3 Mar 1996? | **Saturday** |
| 70th | Gaurav's walk: distance from start | **60 m** |
| 70th re-exam | CIRCLE → RICELC; SQUARE → ? | **UQSERA** |
| 70th re-exam | 117, 98, 80, 64, ?, 42 | **51** |
| 70th re-exam | Hands together between 2 and 3 | **10 10⁄11 min past 2** |
| 70th re-exam | 1 Jan 2008 Tuesday → 1 Jan 2009 | **Thursday** |
| 69th | GREAT = 718222620; VIGOROUS = ? | **22187121812619** |
| 69th | 132, 156, ?, 210… | **182** |
| 69th | Distance M–P (branches problem) | **5.34 km** |
| 68th | FASTER = 2229212319; GUIDE = ? | **212219523** |
| 68th | 15, 20, 32, 62, 118, 248, ? | **428** |

*All 42 are in [papers/catalog/by-subject/Mental-Ability.md](../../papers/catalog/by-subject/Mental-Ability.md), with answers hidden for practice.*

## Mains angle
None directly. Reasoning isn't in Mains. Its cousin, **data interpretation** (72 marks in GS Paper 1), uses the same habits: careful reading, quick arithmetic and checking units. That's Week 2.

---

## Self-test (answers below; cover them first)
1. If CAT = 3120, what is DOG?
2. If each letter shifts +2, BOOK becomes?
3. 3, 8, 15, 24, 35, ?
4. 2, 6, 12, 20, 30, ?
5. Walk 10 m East, turn left and walk 10 m, turn left and walk 20 m. How far are you from the start?
6. The angle between the clock hands at 3:40?
7. 1 Jan 2025 was a Wednesday. What day was 1 Jan 2026?
8. A is 9th from the left and 14th from the right in a row. How many people are in the row?
9. Pointing to a man, Priya says, "His mother is the only daughter of my mother." How is Priya related to him?
10. Odd one out: 121, 144, 169, 190.

> **Answers:**
> 1. **4157** (D4 O15 G7)
> 2. **DQQM**
> 3. **48** (n² − 1)
> 4. **42** (n(n+1))
> 5. **√200 ≈ 14.1 m**
> 6. **130°** (\|90 − 220\|)
> 7. **Thursday** (2025 isn't a leap year, so +1)
> 8. **22**
> 9. **Mother** ("the only daughter of my mother" is Priya herself)
> 10. **190** (the others are squares)

**Practice target this week:** all 42 PYQs from the catalog, then 100 mixed questions from any reasoning book (e.g. R. S. Aggarwal, *A Modern Approach to Verbal & Non-Verbal Reasoning*), timed at **60 seconds each**.

---

## One-page summary

| Type | Method |
|---|---|
| Letters | **EJOTY** = 5, 10, 15, 20, 25 · reverse = **27 − n** · A–Z, B–Y… M–N pairs |
| Coding | Try **substitute → shift → shuffle → number**; if it won't split, try **alternating rules** |
| Shared letters | In symbol codes, **match letters common to both words** first |
| Series | Differences → second differences → n², n(n+1), n³ → ×k + c → primes |
| Grids | Find a column rule: middle = k × (left − right) or k × (left ÷ right) |
| Directions | Draw it · right = clockwise · diagonal 1 km = 0.71 each way · Pythagoras |
| Blood relations | Draw the tree: □ male, ○ female, = marriage, one sentence at a time |
| Ranking | **Total = L + R − 1** · from start = total − from-end + 1 |
| Clock angle | **\|30H − 5.5M\|** · meet: gap ÷ 5.5 · **22** meetings a day, **44** right angles |
| Calendar | Odd days: year 1 (leap 2) · 31 → 3, 30 → 2 · days mod 7 → move forward |
| Leap year | ÷4, and centuries ÷400 |
| Symbol ops | Rewrite with the true operators first, then BODMAS |
| Logic | Accept only what the statement **forces** |
| Odd one out | Function/category for words · gap pattern for letters · squares/primes for numbers |
| Exam tactic | Reasoning block in **12–15 min** · skip after 90 s · **option E**, never blank |

## Sources
- BPSC Prelims question booklets and final answer keys, 68th–71st, in `papers/` (all 42 PYQs re-solved; the 71st Q10 code was checked against the page image)
- Question data: `papers/catalog/questions.jsonl` (subtopic M2)
- For practice: any standard reasoning book, e.g. R. S. Aggarwal, *A Modern Approach to Verbal & Non-Verbal Reasoning*
