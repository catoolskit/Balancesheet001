import ast

SRC_FILE = "app.py"
OUT_FILE = "app_outline.txt"

src = open(SRC_FILE, encoding="utf-8").read()
tree = ast.parse(src)
top_names = set()
for n in tree.body:
    if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
        top_names.add(n.name)
    elif isinstance(n, ast.Assign):
        for t in n.targets:
            if isinstance(t, ast.Name):
                top_names.add(t.id)

def short(s, n=110):
    s = " ".join((s or "").split())
    return s if len(s) <= n else s[:n] + "..."

def uses(node):
    found = {x.id for x in ast.walk(node)
             if isinstance(x, ast.Name) and x.id in top_names}
    return sorted(found - {getattr(node, "name", "")})

out = [f"TOTAL LINES: {src.count(chr(10)) + 1}", ""]
for n in tree.body:
    a, b = n.lineno, n.end_lineno
    tag = f"{a:>6}-{b:<6} ({b - a + 1:>5})"
    if isinstance(n, (ast.Import, ast.ImportFrom)):
        mod = getattr(n, "module", "") or ""
        out.append(f"{tag} IMPORT {mod} {', '.join(x.name for x in n.names)}")
    elif isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)):
        decs = " ".join("@" + short(ast.get_source_segment(src, d), 80)
                        for d in n.decorator_list)
        out.append(f"{tag} DEF {n.name} {decs}")
        u = uses(n)
        if u:
            out.append(f"{'':>22}uses: {', '.join(u)}")
    elif isinstance(n, ast.ClassDef):
        out.append(f"{tag} CLASS {n.name}")
    elif isinstance(n, (ast.Assign, ast.AnnAssign)):
        tg = n.targets if isinstance(n, ast.Assign) else [n.target]
        names = ", ".join(short(ast.get_source_segment(src, t), 40) for t in tg)
        kind = type(n.value).__name__ if n.value else "-"
        out.append(f"{tag} ASSIGN {names} = <{kind}>")
    else:
        out.append(f"{tag} {type(n).__name__}: "
                   f"{short(ast.get_source_segment(src, n), 80)}")

open(OUT_FILE, "w", encoding="utf-8").write("\n".join(out))
print(f"Done -> {OUT_FILE} ({len(out)} lines)")
