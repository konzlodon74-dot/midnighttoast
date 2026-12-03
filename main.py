#!/usr/bin/env python3
"""Midnight Toast recipe entry: validate and write the recipe text."""
import os
import sys
import unicodedata

RECIPE = "Midnight Chilli-Crunch Cheese Melt: Take 1 thick slice of white bread. Toast 2 minutes until golden and crisp at the edges. Spread 1 tbsp mayonnaise edge-to-edge, scatter 40g grated cheddar evenly on top. Grill 2-3 minutes until the cheese bubbles, stretches and browns in spots. Spoon 1 tsp chilli crisp over the molten cheese, drizzle 1 tsp honey in thin zigzags. Eat hot: shattering base, stretchy salty cheese, fiery crunch, sweet finish in every bite."

TIME_WORDS = ("minute", "minutes", "second", "seconds", "hour", "hours")


def check_utf8(text):
    try:
        encoded = text.encode("utf-8", errors="strict")
    except UnicodeEncodeError as exc:
        raise ValueError("recipe is not UTF-8 encodable") from exc
    if encoded.decode("utf-8") != text:
        raise ValueError("UTF-8 round-trip mismatch")
    return encoded


def check_length(text):
    n = len(text)
    if n < 1:
        raise ValueError("recipe is empty")
    if n > 600:
        raise ValueError("recipe exceeds 600 characters")
    return n


def check_not_blank(text):
    if not text.strip():
        raise ValueError("recipe is whitespace only")
    if text != text.strip():
        raise ValueError("recipe has leading or trailing whitespace")


def check_has_quantity(text):
    has_digit = any(ch.isdigit() for ch in text)
    if not has_digit:
        raise ValueError("recipe lacks a numeric quantity")
    units = ("tbsp", "tsp", "g", "slice")
    lowered = text.lower()
    if not any(u in lowered for u in units):
        raise ValueError("recipe lacks a measurement unit")


def check_has_time_word(text):
    lowered = text.lower()
    if not any(word in lowered for word in TIME_WORDS):
        raise ValueError("recipe lacks a time word")


def check_sentences(text):
    count = text.count(".")
    if count < 3:
        raise ValueError("recipe needs at least three sentences")
    if not text.rstrip().endswith("."):
        raise ValueError("recipe must end with a full stop")


def check_no_controls(text):
    for ch in text:
        cat = unicodedata.category(ch)
        if cat.startswith("C") and ch not in ("\n", "\t"):
            raise ValueError("recipe contains a control character")
        if ord(ch) == 0xFFFD:
            raise ValueError("recipe contains replacement character")


def check_structure(text):
    if ":" not in text:
        raise ValueError("recipe needs a title separator colon")
    words = text.split()
    if len(words) < 20:
        raise ValueError("recipe is too short in words")
    if "  " in text:
        raise ValueError("recipe contains double spaces")
    if not text[0].isupper():
        raise ValueError("recipe must start with a capital letter")
    if text.count("(") != text.count(")"):
        raise ValueError("recipe has unbalanced parentheses")


def validate(text):
    check_not_blank(text)
    n = check_length(text)
    check_no_controls(text)
    check_has_quantity(text)
    check_has_time_word(text)
    check_sentences(text)
    check_structure(text)
    encoded = check_utf8(text)
    return n, encoded


def main():
    count, payload = validate(RECIPE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as fh:
        fh.write(payload)
    print(count)
    return 0


if __name__ == "__main__":
    sys.exit(main())
