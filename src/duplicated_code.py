def summarize_sales(items):
    result = {}
    result["count"] = len(items)
    result["total"] = sum(items)
    result["average"] = result["total"] / max(1, result["count"])
    result["maximum"] = max(items) if items else 0
    result["minimum"] = min(items) if items else 0
    result["positive_count"] = sum(1 for value in items if value > 0)
    result["negative_count"] = sum(1 for value in items if value < 0)
    result["zero_count"] = sum(1 for value in items if value == 0)
    result["above_100"] = sum(1 for value in items if value > 100)
    result["below_100"] = sum(1 for value in items if value < 100)
    result["first"] = items[0] if items else 0
    result["last"] = items[-1] if items else 0
    result["range"] = result["maximum"] - result["minimum"]
    return result


def summarize_purchases(items):
    result = {}
    result["count"] = len(items)
    result["total"] = sum(items)
    result["average"] = result["total"] / max(1, result["count"])
    result["maximum"] = max(items) if items else 0
    result["minimum"] = min(items) if items else 0
    result["positive_count"] = sum(1 for value in items if value > 0)
    result["negative_count"] = sum(1 for value in items if value < 0)
    result["zero_count"] = sum(1 for value in items if value == 0)
    result["above_100"] = sum(1 for value in items if value > 100)
    result["below_100"] = sum(1 for value in items if value < 100)
    result["first"] = items[0] if items else 0
    result["last"] = items[-1] if items else 0
    result["range"] = result["maximum"] - result["minimum"]
    return result