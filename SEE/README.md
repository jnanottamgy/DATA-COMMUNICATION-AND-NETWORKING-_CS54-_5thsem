# CS54 Data Communication and Networking: semester end exam

**`DCN_SEE_Study_Book.pdf`** covers all 5 units in 203 pages, written for someone starting from zero.

- 66 topics. Each one shows how many of 24 past papers asked it, for how many marks, and when it was last asked.
- Each topic has the idea in simple words, a diagram, the answer to write in the exam, and then its numericals.
- Every unit opens with the topics to study first and ends with its formulas and a short self-test.

Start with page 2, then go unit by unit.

**`DCN_Study_These_First.pdf`** is the short version: 41 topics and 109 questions in 149 pages, with the same answers. It opens with a tick list of every question, its marks and how often it was asked. Topic numbers match the full book.

**`DCN_Final_35.pdf`** is for the last days: the 7 most asked questions of each unit in 80 pages. Page 2 explains the past-paper numbers, page 3 ranks all 35 questions, and the last page has every formula.

## Rebuilding
Sources are in `src/`. You need Python 3 (`fonttools`, `pillow`, `pypdf`), Node with Playwright, and the Inter font.

```
cd src
python3 fonts.py           # once
python3 build.py           # writes out/DCN_SEE_Study_Book.pdf
python3 build.py first     # writes out/DCN_Study_These_First.pdf
python3 build.py final     # writes out/DCN_Final_35.pdf
```
