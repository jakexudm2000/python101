# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a Python learning/tutorial project containing examples and exercises for teaching Python fundamentals. The codebase includes Chinese comments throughout.

## Structure

```
PyCharmMiscProject/
├── src/
│   ├── __init__.py
│   ├── lessons/              # Python basics tutorials
│   │   ├── data_types.py     # Lesson 1: Lists, strings, tuples
│   │   ├── variables.py      # Lesson 2: Variable calculations and swapping
│   │   ├── conditionals.py   # Lesson 3: if/elif/else statements
│   │   ├── loops.py          # Lesson 4: while, for loops with "clap on 7" game
│   │   ├── dictionaries.py   # Lesson 5: Dictionary operations
│   │   └── functions.py      # Lesson 6: Functions and multiple return values
│   ├── oop/                  # Object-oriented programming examples
│   │   ├── animals.py        # Animal base class with Dog, Cat subclasses
│   │   └── vehicles.py       # Simple Car class example
│   └── finance/              # Stock analysis examples
│       ├── stock_analysis.py # Stock data export and analysis functions
│       └── stock_class.py    # Stock class with sum/median/top_n methods
├── data/
│   └── stock_aapl.csv        # Sample stock data
├── main.py                   # Menu-driven entry point
├── requirements.txt          # Project dependencies
└── CLAUDE.md
```

## Running Code

Activate the virtual environment and run:

```bash
source .venv/bin/activate

# Interactive menu
python main.py

# Run individual lessons directly
python src/lessons/data_types.py
python src/lessons/variables.py
python src/lessons/conditionals.py
python src/lessons/loops.py
python src/lessons/dictionaries.py
python src/lessons/functions.py

# Run OOP examples
python src/oop/animals.py
python src/oop/vehicles.py

# Run finance examples (requires internet for yfinance)
python src/finance/stock_analysis.py
python src/finance/stock_class.py
```

## Dependencies

Install dependencies:
```bash
pip install -r requirements.txt
```

Key packages: yfinance, pandas, numpy, beautifulsoup4, peewee

The finance examples require yfinance to fetch stock data from Yahoo Finance.
