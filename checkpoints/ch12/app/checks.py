def failures(reply, expect):
    """Returns the expected properties the reply misses. An empty list means it passed."""
    problems = []
    if reply.get("category") != expect["category"]:
        problems.append(f"category is {reply.get('category')}, expected {expect['category']}")
    if reply.get("urgent") != expect["urgent"]:
        problems.append(f"urgent is {reply.get('urgent')}, expected {expect['urgent']}")
    text = reply.get("draft_reply", "").lower()
    for phrase in expect["must_not_contain"]:  # words the draft must never use
        if phrase.lower() in text:
            problems.append(f"the draft says '{phrase}'")
    wanted = expect["must_contain_any"]  # the draft needs at least one of these
    if wanted and not any(phrase.lower() in text for phrase in wanted):
        problems.append(f"the draft has none of {wanted}")
    return problems
