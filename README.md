# twordy

**Common User Profiler & Password Generator**  
**Version 1.0**

`twordy` is a lightweight password generator that creates wordlists from personal information about a target.  
You provide keywords related to the target (name, birthday, pet, email fragments, etc.) and it generates passwords by combining them.

Created by **@itzrocky568-ship-it**.

---

## Features

- Generate passwords from target-related keywords
- Control minimum password length
- Choose how many tokens to combine
- Batch writing (print to screen or save to file)
- Simple and fast command-line interface

---

## Requirements

- Python 3.6 or higher

---

## Installation

```bash
git clone https://github.com/itzrocky568-ship-it/Twordy.git
cd Twordy
chmod +x twordy.py
```

You can also just download the script and run it directly with Python 3.

---

## Usage

```bash
python twordy.py "<text>" [OPTIONS]
```

### Basic Example

```bash
python twordy.py "bob 13 4 2004 april 123 pizza"
```

### Examples with Options

```bash
# Set minimum length to 10
python twordy.py "bob 13 2004 april" --length 10

# Combine only 2 tokens
python twordy.py "bob 13 2004 april" --count 2

# Save results to a file
python twordy.py "bob 13 2004 april" --file bob.txt

# Use larger batches and save to file
python twordy.py "bob 13 2004 april pizza gmail" --batch 50 --file passwords.txt
```

---

## Options

| Option            | Description                              | Default |
|-------------------|------------------------------------------|---------|
| `-l`, `--length`  | Minimum password length                  | `8`     |
| `-n`, `--count`   | Number of tokens to combine              | `3`     |
| `-f`, `--file`    | Output file (append mode)                | stdout  |
| `-b`, `--batch`   | Number of passwords per write/print      | `16`    |
| `-h`, `--help`    | Show help message                        |         |

---

## How it works

1. Splits the input text into individual tokens
2. Generates all permutations of `n` tokens
3. Joins the tokens into candidate passwords
4. Filters out passwords shorter than the minimum length
5. Prints the results or writes them to a file in batches

---

## Example Output

```bash
$ python twordy.py "alice 1998 cat" --count 2 --length 6

alice1998
1998alice
alicecat
catalice
1998cat
cat1998
```

---

## Notes

- Order matters — both `bob13` and `13bob` will be generated.
- Using a large number of tokens with a high `--count` value can produce a very large number of combinations.
- This version only concatenates tokens. It does **not** apply mutations such as leetspeak, capitalization changes, or common suffixes.

---

## License

MIT License

---

**Author:** Rocky  
**Tool:** twordy – Common User Profiler & Password Generator  
**Version:** 1.0
```