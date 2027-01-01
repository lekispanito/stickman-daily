"""Parse script.md into scenes: on-screen notes, spoken text, one-second beats."""
import re, os
HERE = os.path.dirname(os.path.abspath(__file__))
def scenes():
    out = []
    for line in open(os.path.join(HERE, "script.md"), encoding="utf-8"):
        line = line.strip()
        m = re.match(r"\[ON SCREEN: (.*)\]$", line)
        if m: out.append({"screen": m[1], "paras": [], "beat": False})
        elif line.startswith(">"):
            t = re.sub(r"\s*\[\d+\]", "", line[1:].strip())
            if t == "[BEAT]": out[-1]["beat"] = True
            else: out[-1]["paras"].append(t)
    return out
if __name__ == "__main__":
    s = scenes(); txt = "\n\n".join(" ".join(x["paras"]) for x in s)
    print(len(s), "scenes", len(txt.split()), "words", len(txt), "chars", sum(x["beat"] for x in s), "beats")
    for i, x in enumerate(s, 1): print(i, sum(len(p.split()) for p in x["paras"]))
