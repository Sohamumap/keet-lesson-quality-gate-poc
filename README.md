# Quality gate for AI-generated lessons

**An independent proof of concept for Keet, built by Soham Umap ([Narrator Systems](https://narrator.systems)).**

> I am not affiliated with Keet. I read your public site and launch post, worked out a problem I think you are likely to face as you grow, and built a small working answer to it. Everything here runs on made-up sample data. Nothing comes from your systems.

## What I understand you do

Keet turns any topic into a short learning path of explainer videos, quizzes and swipe-style games, generated on demand so anyone can learn something new in minutes.

## The problem I think you face

When lessons are generated at scale, the errors that hurt trust are small and quiet: a quiz answer the video never covered, an answer key that is not one of the choices, two identical options, a lesson that uses an idea before any earlier lesson explains it, or a difficulty curve that jumps around. A learner who hits one of these stops believing the course. Reviewing every generated course by hand does not scale.

## What this proof of concept does

- Checks every quiz question against its own explainer script, so an answer the video never supports is flagged.
- Catches broken answer keys, duplicate options, too few options, all-of-the-above and giveaway answers that are much longer than the distractors.
- Walks the course in order and flags any lesson that uses a concept no earlier lesson taught, or a sudden drop in difficulty.
- Returns a pass or fail per course, so only clean courses go out and the rest go back to the generator with exact reasons.

## How it works

```mermaid
flowchart TD
    A[Topic request] --> B[Generator writes lessons, scripts and quizzes]
    B --> C[Quality gate]
    C --> D{Each question}
    D --> D1[Answer key is an option?]
    D --> D2[Answer supported by the script?]
    D --> D3[Distractors fair, no duplicates?]
    C --> E{Course order}
    E --> E1[Concepts taught before used?]
    E --> E2[Difficulty rises smoothly?]
    D1 & D2 & D3 & E1 & E2 --> F{Any issue?}
    F -->|no| G[Publish to learner]
    F -->|yes| H[Send exact issues back to generator]
    H --> B
```

## Architecture

```mermaid
flowchart LR
    GEN[LLM course generator] --> JSON[course.json]
    JSON --> GATE[gate.check_course]
    GATE --> Q[check_question per quiz item]
    GATE --> ORD[concept and difficulty walk]
    GATE --> REP[Report: pass + issues]
    REP -->|pass| APP[Keet app]
    REP -->|fail| GEN
```

## Run it

Needs Python 3.10 or newer. No other packages are needed except `pytest` for the tests.

```bash
python3 demo.py          # runs the end-to-end demo on the sample data
python3 -m pytest -q     # runs the tests (5 passed)
```

## Demo output

```text
OK   What interest is
FIX  Compounding
     - Q1: answer is much longer than the distractors (giveaway)
     - Q2: answer is not supported by the explainer script
     - Q2: answer is much longer than the distractors (giveaway)
FIX  APR vs APY
     - uses concept 'inflation' before any lesson teaches it
     - Q1: duplicate options
     - Q2: answer key is not one of the options
     - Q2: fewer than 3 options

Course ready to publish: False
```

## What's in the repo

| File | What it does |
|---|---|
| `gate.py` | Question checks and course-order checks |
| `data/course.json` | A made-up three-lesson course with planted mistakes |
| `demo.py` | Runs the gate and prints what to fix |
| `tests/` | Tests for each check |

## What I inferred, and the limits

I inferred this from Keet's public product: generated explainer videos, quizzes and games. I don't know your internal course format, so the JSON shape is my guess. The support check uses simple word overlap; in production I'd use an LLM judge or embeddings, with this rule-based pass as a fast first filter.

This is a starting point, sized to show the approach in an afternoon's read, not a finished product. In a real engagement I would build it against your actual stack, data and edge cases.

## Work with me

I'm Soham Umap, founder of [Narrator Systems](https://narrator.systems). I build practical AI agents and automation, and I'd be glad to take this further with your team, whether that means hardening this idea, building something adjacent, or a written review of where your product could improve.

- Website: [narrator.systems](https://narrator.systems)
- GitHub: [@Sohamumap](https://github.com/Sohamumap)
