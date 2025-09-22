# MehCalc

Simple interactive command-line calculator (script.py). Supports +, -, *, /, and ^ (exponent). Prompts the user for two numbers and an operator, shows the result, and can repeat.

## Example
```text
hey, im a calc (short for calculator)

What's the first number? 5
What's the second number? 3
Whatchu wanna do?? +, -, *, /, ^ *
Bet, the product is: 15.0
Do you want to do another calculation? (y/n) n
Aight peace ✌️
```

## Behavior
- Re-prompts until valid numbers.
- Re-prompts until operator is one of: + - * / ^
- Division path forces you to re-enter numbers if either is 0.
- Continues until you answer n.

## Functions
add, subtract, multiply, divide, power plus small input helpers.

## Run
```bash
python3 script.py
```