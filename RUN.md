# RUN Guide — Text Utils

This project contains multiple text utilities, each as its own module.
Each can be run individually or imported into other scripts.

---

## Requirements

- Python 3.10+
- No external dependencies

---

## Project Structure

```
RemoveIndexing/
├── text_format/
│   ├── __init__.py
│   └── remove_indexing.py    ← strips numbered prefixes, drops empty lines
├── text_parser/
│   ├── __init__.py
│   └── links_parser.py       ← parses title+URL pairs, groups by category
├── input/
│   ├── skip-prefix-input.txt ← input for remove_indexing
│   └── parser-input.txt      ← input for links_parser
├── output/
│   ├── skip-prefix-output.txt ← output from remove_indexing
│   └── parser-output.txt      ← output from links_parser
└── main.py
```

---

## Util 1 — Remove Indexing

Strips numbered list prefixes (`1.`, `2.`, etc.) from each line and removes blank lines.
The output file is automatically cleared before each run.

### Input format — `input/skip-prefix-input.txt`

```
1.  ACB
2.  Agent Scanner

3.  Anypoint Partner Manager
4.  Anypoint UI Platform

5.  API Community Manager
```

### Run

```bash
python text_format/remove_indexing.py
```

Or call the function directly in a script:

```python
from text_format import remove_indexing

remove_indexing("input/skip-prefix-input.txt", "output/skip-prefix-output.txt")
```

### Output — `output/skip-prefix-output.txt`

```
ACB
Agent Scanner
Anypoint Partner Manager
Anypoint UI Platform
API Community Manager
```

### What it does

| Input line            | Output line       |
|-----------------------|-------------------|
| `1.  ACB`             | `ACB`             |
| `2.  Agent Scanner`   | `Agent Scanner`   |
| *(blank line)*        | *(removed)*       |

---

## Util 2 — Links Parser

Reads a plain-text file of article title + URL pairs, classifies each entry by
keywords in the title, and writes a grouped output file.
The output file is automatically cleared before each run.

### Input format — `input/parser-input.txt`

Each entry is a title on one line followed by the URL on the next line.
Blank lines between entries are ignored.

```
The Ultimate macOS Setup for Developers: Clean, Fast, and Efficient
https://levelup.gitconnected.com/the-ultimate-macos-setup-for-developers-clean-fast-and-efficient-47878072dee8

Git Made Easy: A Visual Guide from Zero to Advanced (For Beginners)
https://medium.com/ai-engineering-simplified/git-finally-makes-sense-a-visual-guide-from-zero-to-advanced-for-beginners-d090f7219b04

Building Claude Code with Harness Engineering
https://levelup.gitconnected.com/building-claude-code-with-harness-engineering-d2e8c0da85f0

10 Essential Docker Concepts I Wish Someone Explained to Me on Day One
https://python.plainenglish.io/10-essential-docker-concepts-i-wish-someone-explained-to-me-on-day-one-d554837a31bd
```

### Run

```bash
python text_parser/links_parser.py
```

Or call the functions directly in a script:

```python
from text_parser import parse_entries, group_entries, write_output

entries = parse_entries("input/parser-input.txt")
groups = group_entries(entries)
write_output(groups, "output/parser-output.txt")
```

### Expected terminal output

```
Parsed 4 entries
Cleared output/parser-output.txt
Output written to: output/parser-output.txt
  macOS: 1 item(s)
  Git: 1 item(s)
  Claude: 1 item(s)
  Docker: 1 item(s)
```

### Output — `output/parser-output.txt`

```
[macOS]
The Ultimate macOS Setup for Developers: Clean, Fast, and Efficient
https://levelup.gitconnected.com/the-ultimate-macos-setup-for-developers-clean-fast-and-efficient-47878072dee8

====

[Git]
Git Made Easy: A Visual Guide from Zero to Advanced (For Beginners)
https://medium.com/ai-engineering-simplified/git-finally-makes-sense-a-visual-guide-from-zero-to-advanced-for-beginners-d090f7219b04

====

[Claude]
Building Claude Code with Harness Engineering
https://levelup.gitconnected.com/building-claude-code-with-harness-engineering-d2e8c0da85f0

====

[Docker]
10 Essential Docker Concepts I Wish Someone Explained to Me on Day One
https://python.plainenglish.io/10-essential-docker-concepts-i-wish-someone-explained-to-me-on-day-one-d554837a31bd
```

### Supported categories

| Category      | Example keywords matched                              |
|---------------|-------------------------------------------------------|
| Git           | git, github, gitlab, branching, commit, merge         |
| Browser       | browser, chrome, firefox, safari, extension, devtools |
| AI            | machine learning, deep learning, neural network, nlp  |
| AI Tools      | openai, gpt, chatgpt, llm, copilot, gemini            |
| Claude        | claude, anthropic                                     |
| Linux         | linux, ubuntu, bash, terminal, shell, zsh             |
| macOS         | macos, mac, homebrew, iterm                           |
| Docker        | docker, container, dockerfile, docker compose         |
| Kubernetes    | kubernetes, k8s, kubectl, helm                        |
| WebSites      | website, html, css, frontend, web development         |
| Uncategorized | anything that doesn't match the above                 |

To add a new category, edit `CATEGORIES` and `CATEGORY_ORDER` in
`text_parser/links_parser.py`.

---

## Running Both Utils via main.py

```bash
python main.py
```

To run both back-to-back, edit `main.py`:

```python
if __name__ == "__main__":
    run_remove_indexing()
    run_links_parser()
```

---

## Adding a New Util

1. Create a new module folder (e.g. `text_cleaner/`).
2. Add an `__init__.py` that exports your functions.
3. Add your logic file (e.g. `text_cleaner/my_util.py`) with a `if __name__ == "__main__":` block.
4. Import and wire it up in `main.py` if needed.
