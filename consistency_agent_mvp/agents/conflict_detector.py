
def detect_conflicts(facts):
    conflicts = []
    keys = set()

    for doc in facts.values():
        keys.update(doc.keys())

    for key in keys:
        values = {}
        for doc_name, doc in facts.items():
            if key in doc:
                values[doc_name] = doc[key]

        if len(set(values.values())) > 1:
            conflicts.append({ "field": key, "values": values })

    return conflicts
