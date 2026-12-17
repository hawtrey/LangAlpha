"""Genera index.html: graph.json + versiones reales leidas de los manifiestos del repo."""
import json, re, tomllib
from pathlib import Path

HERE = Path(__file__).parent
ROOT = HERE.parents[1]


def norm(n):
    return re.sub(r"[-_.]+", "-", n).lower()


def py_versions():
    lock = tomllib.loads((ROOT / "uv.lock").read_text(encoding="utf-8"))
    return {norm(p["name"]): p["version"] for p in lock["package"]}


def js_versions(sub):
    d = json.loads((ROOT / sub / "package.json").read_text(encoding="utf-8"))
    return {**d.get("dependencies", {}), **d.get("devDependencies", {})}


def cargo_versions():
    t = tomllib.loads((ROOT / "helper/Cargo.toml").read_text(encoding="utf-8"))["dependencies"]
    return {k: (v if isinstance(v, str) else v.get("version", "")) for k, v in t.items()}


def images():
    txt = (ROOT / "docker-compose.yml").read_text(encoding="utf-8")
    return dict(re.findall(r"^\s+image:\s*([a-z]+):(\S+)", txt, re.M))


def resolve(pkg, v):
    kind, _, rest = pkg.partition(":")
    if kind == "py":
        return v["py"].get(norm(rest))
    if kind == "js":
        sub, _, name = rest.partition(":")
        return v["js"][sub].get(name)
    if kind == "cargo":
        return v["cargo"].get(rest)
    return v["img"].get(rest)


def main():
    g = json.loads((HERE / "graph.json").read_text(encoding="utf-8"))
    v = {"py": py_versions(), "js": {s: js_versions(s) for s in ("web", "cli", "desktop")},
         "cargo": cargo_versions(), "img": images()}
    for n in g["nodes"]:
        if "pkg" in n:
            ver = resolve(n["pkg"], v)
            n["ver"] = ver
            if ver is None:
                print("sin version:", n["id"], n["pkg"])
    ids = {n["id"] for n in g["nodes"]}
    for e in g["edges"]:
        assert e[0] in ids and e[1] in ids, e
    out = (HERE / "template.html").read_text(encoding="utf-8").replace("/*DATA*/", json.dumps(g, ensure_ascii=False))
    (HERE / "index.html").write_text(out, encoding="utf-8")
    print(f"{len(g['nodes'])} nodos, {len(g['edges'])} conexiones -> docs/stack-map/index.html")


if __name__ == "__main__":
    main()
