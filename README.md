# json-parser
A JSON validator built from scratch in Python — no libraries used
# JSON Parser

A JSON validator built from scratch in Python

## What it does

Takes a `.json` file as input and tells you whether it contains valid JSON or not.

## How it works

The program has two stages:

1. **Lexer** — reads the raw text and breaks it into labelled tokens
   (`LEFT_BRACE`, `STRING`, `COLON`, `NUMBER`, etc.)
2. **Parser** — checks that those tokens follow the correct JSON structure

## Usage

```bash
python json_parser.py yourfile.json
```

**Output:**
- `Valid JSON` + exit code `0` if the file is valid
- `Invalid JSON` + exit code `1` if it's not

## Example

```bash
echo '{"name": "Iyad", "age": 21}' > test.json
python json_parser.py test.json
# Valid JSON
```

## What it supports

- String, number, boolean (`true`/`false`), and `null` values
- Nested objects `{}`
- Arrays `[]`

## Built with

- Python 3
- No external libraries — standard library only
