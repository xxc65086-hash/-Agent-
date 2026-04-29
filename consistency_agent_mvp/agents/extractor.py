
import re

def extract_facts(docs):
    facts = {}
    pattern = re.compile(r"(\w+)\s*[:=]\s*(\w+)")

    for name, text in docs.items():
        matches = pattern.findall(text)
        facts[name] = {k: v for k, v in matches}

    return facts
