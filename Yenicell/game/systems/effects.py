def apply_effect(effect, state):
    t = effect.get("type")

    if t == "add_item":
        item = effect["item"]
        if item not in state["inventory"]:
            state["inventory"].append(item)

    elif t == "remove_item":
        item = effect["item"]
        if item in state["inventory"]:
            state["inventory"].remove(item)

    elif t == "stat":
        key = effect["key"]
        state["stats"][key] += effect["delta"]

        if key == "hp":
            if state["stats"]["hp"] > state["stats"]["max_hp"]:
                state["stats"]["hp"] = state["stats"]["max_hp"]
            if state["stats"]["hp"] < 0:
                state["stats"]["hp"] = 0

    elif t == "flag":
        state["flags"][effect["key"]] = effect["value"]

    elif t == "quest_add":
        q = effect["quest"]
        if q not in state["quests"]:
            state["quests"].append(q)

    elif t == "quest_done":
        q = effect["quest"]
        if q in state["quests"]:
            state["quests"].remove(q)

def apply_effects(effects, state):
    if not effects:
        return
    for e in effects:
        apply_effect(e, state)