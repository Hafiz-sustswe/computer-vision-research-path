# Writing style for unit notebooks

The notebooks teach the core ideas simply and correctly. Formal definitions, proofs and full derivations live in
the books and lectures listed in each unit's `docs/resources.md`.

## Voice

- **Story-led.** Two recurring characters carry the units. **Rafi** has just joined a small computer vision lab
  in Chattogram; he is curious and makes the mistakes beginners make. **Nila** is a senior researcher; she
  explains with pictures and asks good questions. Stories use local settings where natural: tea gardens, mango
  orchards, rice fields, Dhaka traffic, Bengali handwriting, hospital scans.
- **Plain English at about IELTS 7.** Short sentences, one idea per paragraph, at most four sentences in a
  paragraph. Every technical word is explained the first time it appears.
- **Narration uses "we"** (the writer and the reader working together) or the characters. The narration does not
  address the reader as "you"; dialogue between the characters may.
- **British spelling.** No em dashes.

## Shape of a section

1. **Scene** (two to five lines): Rafi meets a problem, or Nila asks a question.
2. **The idea in plain words**, with an everyday picture (a fishing net for sampling, a staircase for
   quantisation, an odometer for overflow, a suitcase for compression).
3. **The exact rule**: an equation or definition, only when it is needed, and always correct.
4. **Code**: a numbered cell (`# Code 1.1.4  Short title`) that shows the idea.
5. **Figure**, drawn by code.
6. **What to notice**: one to three points about the output.

## Boxes (Markdown blockquotes)

| Box | Use |
|---|---|
| `> **Pause and think.**` | A question to answer before reading on; the answer follows in the next line |
| `> **Trap!**` | A common mistake and how to avoid it |
| `> **Common question.**` | A question beginners often ask, with a short answer |
| `> **In one line.**` | The idea reduced to a single sentence |

## Fixed parts of every unit

Setup, Why this unit matters (a story), theory sections, Key ideas (Rafi's one-page summary), Tasks (W, P and C
levels, from scratch, no AI tools), Self-check, Review questions (Nila's viva questions), In research and what
comes next, Read and watch, References, Completion checklist.

## Keep it light, keep it right

- Simple does not mean vague: numbers, formulas and claims must be exact.
- If an idea needs more than a page of theory, the notebook gives the intuition and one worked example, and
  points to the right chapter or lecture for the rest.
