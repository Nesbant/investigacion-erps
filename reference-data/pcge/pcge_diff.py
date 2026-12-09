import re, sys, unicodedata
def load(path):
    L = open(path, encoding="utf-8").read().splitlines()
    start = next(i for i, l in enumerate(L) if re.match(r"^\s*101\s+Caja\s*$", l)) - 40
    end = next(i for i, l in enumerate(L) if re.match(r"^101\s+Caja\.", l))
    d = {}
    for l in L[start:end]:
        m = re.match(r"^\s*(\d{2,5})\s{1,6}([A-Za-zÁÉÍÓÚÑáéíóúñ(\"“].*?)\s*$", l)
        if m and not re.search(r"\.{4,}", l):
            c, n = m.groups()
            if c not in d: d[c] = re.sub(r"\s+", " ", n)
    return d
def norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(ch for ch in s if unicodedata.category(ch) != "Mn")
    return re.sub(r"[^a-z0-9]+", " ", s).strip()
a, b = load(sys.argv[1]), load(sys.argv[2])
lvl = int(sys.argv[3])
codes = sorted({c for c in list(a) + list(b) if len(c) <= lvl and c[0] in "123456789"})
for c in codes:
    x, y = a.get(c), b.get(c)
    if x and y:
        st = "igual" if norm(x) == norm(y) else "CAMBIA"
    elif x: st = "ELIMINADA"
    else: st = "NUEVA"
    print(f"{c}\t{st}\t{x or ''}\t{y or ''}")
