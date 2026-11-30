"""Helper to write a translated guide: keeps images, order, channels etc. from the English guide."""
import json, copy
def put(lang, slug, title, summary, where, fee, needs, steps, problems):
    en = json.load(open(f"src/guides/en/{slug}.json"))
    g = copy.deepcopy(en)
    assert len(steps) == len(en["steps"]), (slug, len(steps), len(en["steps"]))
    assert len(problems) == len(en.get("problems", [])), (slug, "problems")
    g.update(title=title, summary=summary, where=where, fee=fee, needs=needs)
    for i, s in enumerate(steps):
        if isinstance(g["steps"][i], dict): g["steps"][i]["text"] = s
        else: g["steps"][i] = s
    g["problems"] = [{"q": q, "a": a} for q, a in problems]
    json.dump(g, open(f"src/guides/{lang}/{slug}.json", "w"), indent=2, ensure_ascii=False)
