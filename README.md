# RemoveIndexing — Text Utils

A collection of Python text utilities. Each util lives in its own module and can be run independently or imported into other scripts.

## Modules

| Module | File | What it does |
|---|---|---|
| `text_format` | `text_format/remove_indexing.py` | Strips numbered list prefixes, removes blank lines, clears output before each run |
| `text_parser` | `text_parser/links_parser.py` | Parses title+URL pairs, groups by category, clears output before each run |

## Project Structure

```
RemoveIndexing/
├── text_format/
│   ├── __init__.py
│   └── remove_indexing.py
├── text_parser/
│   ├── __init__.py
│   └── links_parser.py
├── input/
│   ├── skip-prefix-input.txt
│   └── parser-input.txt
├── output/
│   ├── skip-prefix-output.txt
│   └── parser-output.txt
├── main.py
├── README.md
└── RUN.md
```

## Requirements

- Python 3.10+
- No external dependencies

## Quick Start

```bash
# Run remove indexing
python text_format/remove_indexing.py

# Run links parser
python text_parser/links_parser.py

# Run via main.py
python main.py
```

See [RUN.md](RUN.md) for full instructions, input/output examples, and details on each util.
