# src/domain/value_objects/email.py
import re

class Email:
    def __init__(self, value: str):
        if not re.match(r"[^@]+@[^@]+\.[^@]+", value):
            raise ValueError("Invalid email format")
        self.value = value.lower()

    def __str__(self):
        return self.value
