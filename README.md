# Expense Tracker

A simple command-line expense tracker written in Python. Set a budget, record your expenses, and see how much you have spent and how much is left.

## Features

- Set a starting budget
- Add expenses with a title and an amount (invalid or non-positive amounts are rejected)
- View all expenses as a numbered list
- See the total spent and the remaining budget

## How to run

1. Install [Python 3](https://www.python.org/downloads/).
2. Download or clone this repository.
3. In a terminal, go to the project folder and run:

```
python Main.py
```

4. Enter your budget, then choose an option from the menu.

## Menu

| Option | What it does |
|---|---|
| 1 | Add an expense |
| 2 | View expenses |
| 3 | Show amount spent and remaining budget |
| 4 | Quit |

## What I'm learning

Built while learning Python: loops, lists, dictionaries, input validation with `try/except`, and Git/GitHub.

## Roadmap

- [ ] Save and load expenses from a JSON file
- [ ] Reorganize the code into functions
- [ ] Add expense categories and monthly totals
- [ ] Convert NPR to USD using an API
- [ ] Analyze spending with pandas and charts
- [ ] Web interface with Streamlit
- [ ] Ask questions about spending in plain English using an LLM
