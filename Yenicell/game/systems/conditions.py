def check_condition(cond, state):
    if not cond:
        return True

    t = cond.get("type")

    if t == "item":
        return cond["item"] in state["inventory"]

    if t == "flag":
        return state["flags"].get(cond["key"], False) == cond.get("value", True)

    if t == "stat_min":
        return state["stats"].get(cond["key"], 0) >= cond["value"]

    return True