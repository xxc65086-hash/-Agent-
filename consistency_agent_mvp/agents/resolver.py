
def resolve_conflicts(conflicts):
    resolutions = []

    for conflict in conflicts:
        # naive rule: pick most frequent value
        value_count = {}
        for v in conflict["values"].values():
            value_count[v] = value_count.get(v, 0) + 1

        best = max(value_count, key=value_count.get)

        resolutions.append({
            "field": conflict["field"],
            "suggested_value": best
        })

    return resolutions
