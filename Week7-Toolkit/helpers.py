# helpers.py
# Reusable functions for the toolkit.

import random
import string


def celsius_to_fahrenheit(celsius):
    """Convert a temperature from Celsius to Fahrenheit."""
    return celsius * 9 / 5 + 32


def count_words(text):
    """Return the number of words in text."""
    return len(text.split())


def generate_password(length=10):
    """Return a random password with letters, digits and symbols."""
    characters = string.ascii_letters + string.digits + "!@#$%"
    return "".join(random.choice(characters) for _ in range(length))


def calculate_tip(bill, percent):
    """Return the tip amount for a bill and a tip percentage."""
    return bill * percent / 100