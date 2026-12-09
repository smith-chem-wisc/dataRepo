"""Patch coverage as codecov scores it: a partly covered line is a miss."""
import glob, re, subprocess, sys, xml.etree.ElementTree as ET
repo, covdir = sys.argv[1], sys.argv[2]
diff = subprocess.run(["git", "-C", repo, "diff", "-U0", "upstream/master", "--", "src"], capture_output=True, encoding="utf-8").stdout
added, cur = {}, None
for line in diff.splitlines():
    if line.startswith("+++ b/"):
        cur = line[6:]
    elif line.startswith("@@"):
        m = re.search(r"\+(\d+)(?:,(\d+))?", line)
        s, n = int(m[1]), int(m[2] or 1)
        added.setdefault(cur, set()).update(range(s, s + n))
hits = {}
for f in glob.glob(covdir + "/**/coverage.cobertura.xml", recursive=True):
    for cls in ET.parse(f).getroot().iter("class"):
        name = cls.get("filename").replace("\\", "/")
        for ln in cls.iter("line"):
            full = int(ln.get("hits")) > 0 and not (ln.get("condition-coverage") or "100%").split("%")[0] != "100"
            key = (name, int(ln.get("number")))
            hits[key] = hits.get(key, False) or full
total = ok = 0
for path, lines in sorted(added.items()):
    missed = []
    for n in sorted(lines):
        found = [v for (f, k), v in hits.items() if k == n and (path.endswith(f) or f.endswith(path))]
        if not found:
            continue
        total += 1
        if any(found):
            ok += 1
        else:
            missed.append(n)
    if missed:
        print(path, "missed", missed)
print(f"{ok}/{total} = {100 * ok / max(total, 1):.1f}%")
