# Ichiran Python Wrapper

This is a Python wrapper for the [Ichiran](https://github.com/tshatrov/ichiran) Japanese text analysis tool.
It allows you to call the `ichiran-cli` command from Python code.

## Prerequisites

You need to have `ichiran-cli` installed and in your PATH, or available at a specified path.
Ichiran itself requires a complex setup involving SBCL and PostgreSQL.

## Installation

```bash
pip install .
```

## Usage

```python
from ichiran_py import Ichiran

# Initialize the wrapper
# If ichiran-cli is not in PATH, provide the full path:
# ichiran = Ichiran(cli_path="/path/to/ichiran-cli")
ichiran = Ichiran()

# Romanize text
print(ichiran.romanize("こんにちは"))
# Output: konnichiwa

# Romanize with info (returns raw string from CLI)
print(ichiran.romanize("こんにちは", with_info=True))

# Get full analysis as JSON (parsed into Python objects)
data = ichiran.romanize_full("こんにちは")
# data is a list of segments
```

## Structure of `romanize_full` output

The `romanize_full` method returns a list of segments.
Each segment corresponds to a part of the input text.

- If the segment is not a word (e.g. punctuation, space, unknown), it is a string.
- If the segment is a word (or sequence of words), it is a list of **alternatives**.
  - Each alternative is a list: `[list_of_words, score]`
    - `list_of_words` is a list where each element is `[romanized_string, word_info_json, property]`
      - `romanized_string`: The romanization of the word.
      - `word_info_json`: Detailed info about the word (see below).
      - `property`: Extra property (usually null).
    - `score`: The score of this segmentation.

`word_info_json` contains:
- `text`: The original text.
- `kana`: The reading in kana.
- `score`: Internal score.
- `seq`: Sequence number (ID) in JMDict (if applicable).
- `gloss`: Dictionary glosses (definitions).
- `conj`: Conjugation info (if conjugated).
- `components`: If it's a compound word, list of component `word_info` objects.
