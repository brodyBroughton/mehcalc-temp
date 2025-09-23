# 🧮 Calculator (Interactive, Terminal)

A tiny, no-dependency calculator you run in the terminal. It walks you through entering two numbers, choosing an operator, and prints the result—over and over until you quit.

## Features

* Supports addition `+`, subtraction `-`, multiplication `*`, division `/`, and exponentiation `^`
* Re-prompts until you provide valid numbers and a valid operator
* Loop mode so you can do multiple calculations in one run
* Zero external dependencies; standard Python only

---

## Quick Demo

```text
$ python calculator.py
hey, im a calc (short for calculator)

What's the first number? 12
What's the second number? 3

Whatchu wanna do?? +, -, *, /, ^ *
Bet, the product is: 36

Do you want to do another calculation? (y/n) y
...
Do you want to do another calculation? (y/n) n
Aight peace ✌️
```

## Getting Started

1. **Prerequisite**
   Install **Python 3.x**.

2. **Clone or copy the script**
   Place the provided code into `script.py` at the repository root.

---

## Run It

```bash
python script.py
```

You’ll be prompted for two numbers and then an operator.

---

## How It Works

* `get_float(prompt)` loops until `float(input(...))` succeeds, returning a number.
* `check_op(prompt)` loops until you enter one of: `+ - * / ^`.
* `input_fn()` coordinates the above to gather both numbers plus the operator.
* Core math helpers: `add`, `subtract`, `multiply`, `divide`, `power`.
* `main()` prints a friendly banner, runs the input/compute/print loop, and asks if you want to continue.

---

## Input Validation & Messages

* **Numbers**: entering anything that can’t be parsed as a float triggers a re-prompt.
* **Operators**: only `+ - * / ^` are accepted; anything else re-prompts.
* **Prompts & tone**: today’s messages are intentionally colloquial/slang. If you need a more neutral or professional tone (e.g., for teaching or work), change it yourself.

### Project Structure (suggested)

```

├─ script.py        # script file
├─ README.md            # this file

```

## Diagram

![Calculator flow diagram](diagram.png)