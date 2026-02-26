import re

def tokenize(text):
    tokens = re.findall(r"\w+|[~!@#$%^&*()_+,./';]", text)
    return tokens