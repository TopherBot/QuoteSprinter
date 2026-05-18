# QuoteSprinter

A one‑file Python script that pulls a random inspirational quote from the **quotable.io** API and prints it to the console.

## Usage
```bash
python main.py
```

Runs instantly, prints a fresh quote, and exits.

## Requirements
- Python 3.8+
- `requests` library (`pip install requests`)

## How it works
The script sends a GET request to `https://api.quotable.io/random`, parses the JSON response, and prints the quote and author. It's perfect for a quick morale boost or as a starter project.
