
from agents.extractor import extract_facts
from agents.conflict_detector import detect_conflicts
from agents.resolver import resolve_conflicts

def main():
    docs = {
        "doc_a": open("data/doc_a.txt").read(),
        "doc_b": open("data/doc_b.txt").read(),
    }

    facts = extract_facts(docs)
    conflicts = detect_conflicts(facts)
    resolutions = resolve_conflicts(conflicts)

    print("\n=== FACTS ===")
    print(facts)

    print("\n=== CONFLICTS ===")
    print(conflicts)

    print("\n=== RESOLUTIONS ===")
    print(resolutions)

if __name__ == "__main__":
    main()
