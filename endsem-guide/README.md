# History endsem study guides

The endsem version of the midsem pipeline in `study-guide/`. It covers **Sessions 15 and 17–26** of BMS-01 *World & Indian History*, the syllabus confirmed in Lecture 28. Sessions 12–14 were taught before the midsem cut-off but are **not on the endsem**; their pages are kept in `off-syllabus/` and are not built.

The endsem is **open book**, so the full guide is written as open-book notes: each session teaches the reading in order and points to the exact pages.

## What is made

| File | What it is |
|---|---|
| `History_Endsem_Study_Guide.pdf` | **Open-book notes.** For every session: where it fits, background, the thesis, the author's argument step by step with page tags, key ideas in simple words with examples, a "Find it in the reading" table (printed page and Compendium PDF page), connections to other sessions, a page-cited model essay and an exam corner. The front section has the exam format and rubric, the citation convention and a page-offset table for the WIH Compendium; the synthesis part has threads, who's who, glossary, a table of reading pairs, answer plans, cross-session essay plans and a last-night sheet. |
| `History_Endsem_Exam_Essentials.pdf` | **Simple version.** Every key point in plain words with page numbers, an e.g. for each idea, and the core of a model answer per session. Ends with a night-before revision sheet. |
| `History_Endsem_Model_Answers.pdf` | **All Q&A in one place.** Part A: likely questions per session. Part B: the page-cited model answers from the full guide. Part C: answer plans and cross-session essay plans. |

## Sources used

- **WIH Compendium Part 2** (LMS): Nadri, T. Roy ch. 7, Bowen, Furber ch. 3, Trocki, Barendse, Kosambi & Brush, Aspengren, Amrith, Markovits, Tan & Kudaisya, Butalia chs. 2 and 4, Schwarz, Keenleyside, Pant & Super. Burningham's shipping chapter is a separate LMS file.
- Lecture PPTs 15 and 17–28 (Lecture 28 gives the syllabus, exam format and rubric).
- **Not on the LMS, so the lecture PPT is the source:** Bose & Jalal (S21; the textbook students carry, so the S21 table has a column for your own page numbers) and S. Bhattacharya (S15).
- `notes/` holds the reading notes the guide was written from. The notes for S19 and S22–S26 carry page references.
- The PDFs of the readings and the lecture text are **not** committed: this repo is public and they are copyrighted course material. Keep them in your local folder.

## Page citations

- `p. 97 [167]` = printed page 97, page 167 of the Compendium P2 PDF.
- Aspengren has no journal page numbers: `art. p. 5 [234]` (pdf = article page + 229).
- Butalia has no printed page numbers: `ch. 4 p. 20 [390]` (ch. 2: pdf = k + 344; ch. 4: pdf = k + 370).
- Burningham (separate file): printed page = pdf page + 140.

## Differences from the midsem pipeline

- `build.js`: endsem output names and header; endsem maps including `s19_opium`, `s20_ports` and `s23_migrations` (Asian migration flows 1850–1930).
- `style.css`: open-book components: `table.findit` (page-finder tables), `.pg` (inline page tags), `ol.steps` (numbered argument steps) and `.box.connect` (cross-session links).
- `make_qa.py`: Part A takes each session's exam corner; Part B takes the page-cited `answer` blocks from `src/`; Part C takes synthesis sections S.5 and S.6.

## Build

Same as the midsem (Node 18+, Playwright with Chromium, Python 3). Inside `endsem-guide/`:

```bash
node build.js                              # full guide
node build.js --lite                       # Exam Essentials
python3 make_qa.py && node build.js --qa   # Model Answers
```

## Exam format (Lecture 28)

Open book: "handwritten notes, the given text book and the WIH compendium"; no internet or electronics. 50 marks, 2 hours, answer 2 of 4 essay questions (about 1,000–1,400 words each). Rubric per answer: introduction 3, evidence 6, counter-evidence 6, critical engagement with sources 5, conclusion and structure 5. The slide says **handwritten** notes: check with the professor before carrying printed ones.
