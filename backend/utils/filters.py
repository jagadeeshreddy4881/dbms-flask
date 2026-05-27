def apply_filters(data):

    filtered_data = []

    seen = set()

    for item in data:

        if "id" not in item:
            continue

        if item["id"] in seen:
            continue

        seen.add(item["id"])

        salary = int(item.get("salary", 0))

        if salary < 1000:
            continue

        filtered_data.append(item)

    return filtered_data