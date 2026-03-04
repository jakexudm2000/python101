#!/usr/bin/env python3
"""
Python Learning Project - Main Entry Point
A menu-driven interface to run lessons and examples.
"""

import sys
import os

# Add src to path for imports
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.lessons import data_types, variables, conditionals, loops, dictionaries, functions
from src.oop import animals, vehicles
from src.finance import stock_analysis, stock_class


def run_lesson(lesson_module, name):
    """Run a lesson module's main function."""
    print(f"\n{'='*50}")
    print(f"Running: {name}")
    print('='*50)
    if hasattr(lesson_module, 'main'):
        lesson_module.main()
    else:
        # Just import to show it works
        print(f"Module {name} loaded successfully.")
        print(f"Available functions: {[x for x in dir(lesson_module) if not x.startswith('_')]}")


def main():
    """Main menu for the Python learning project."""
    lessons = {
        "1": ("Data Types", data_types),
        "2": ("Variables", variables),
        "3": ("Conditionals", conditionals),
        "4": ("Loops", loops),
        "5": ("Dictionaries", dictionaries),
        "6": ("Functions", functions),
    }

    examples = {
        "7": ("Animals (OOP)", animals),
        "8": ("Vehicles (OOP)", vehicles),
        "9": ("Stock Analysis", stock_analysis),
        "10": ("Stock Class", stock_class),
    }

    while True:
        print("\n" + "="*50)
        print("Python Learning Project")
        print("="*50)
        print("\nLessons:")
        for key, (name, _) in lessons.items():
            print(f"  {key}. {name}")

        print("\nExamples:")
        for key, (name, _) in examples.items():
            print(f"  {key}. {name}")

        print("\n  0. Exit")
        print("-"*50)

        choice = input("\nEnter your choice: ").strip()

        if choice == "0":
            print("Goodbye!")
            break
        elif choice in lessons:
            name, module = lessons[choice]
            run_lesson(module, name)
        elif choice in examples:
            name, module = examples[choice]
            run_lesson(module, name)
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
