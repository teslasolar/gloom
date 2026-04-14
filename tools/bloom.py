#!/usr/bin/env python3
"""Prime Bloom 🌺 — grow / verify / publish / heal.

State lives in bloom.json at the repo root; subsections live in
sections/s{k}_{j}.md; the concatenated paper is paper.md.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BLOOM = ROOT / "bloom.json"
SECTIONS = ROOT / "sections"
PAPER = ROOT / "paper.md"

PRIMES = [2, 3, 5, 7, 11, 13, 17]
MODULI = [3, 7, 31, 127, 524287, 8191, 131071]
RINGS = ["abstract", "background", "method", "results",
         "falsifiability", "limitations", "appendix"]


def load() -> dict:
    return json.loads(BLOOM.read_text())


def save(state: dict) -> None:
    BLOOM.write_text(json.dumps(state, indent=2, ensure_ascii=False) + "\n")


def fold(bloom: list[int]) -> int:
    g = 1
    for p, r in zip(PRIMES, bloom):
        g *= p ** r
    return g


def sign(bloom: list[int]) -> tuple[int, list[int]]:
    g = fold(bloom)
    return g, [g % m for m in MODULI]


def grow(k: int) -> None:
    state = load()
    bloom = state["🌺"]
    if not 0 <= k < 7:
        raise SystemExit(f"ring index out of range: {k}")
    bloom[k] += 1
    if bloom[k] >= 5:
        raise SystemExit(
            f"halt: ring {k} ({RINGS[k]}) reached {bloom[k]}; "
            f"ask user before continuing"
        )
    path = SECTIONS / f"s{k}_{bloom[k]}.md"
    if not path.exists():
        path.write_text(
            f"# {RINGS[k].title()} — *petal {bloom[k]}*\n\n"
            f"(placeholder subsection for ring {k}; fill in prose)\n"
        )
    g, shield = sign(bloom)
    state["🌺"] = bloom
    state["🧬"] = g
    state["🛡️"] = shield
    state["fold"] = g
    state["version"] = state.get("version", 1) + 1
    save(state)
    concat()
    print(f"grew ring {k} ({RINGS[k]}) → {bloom[k]}; fold={g}")


def verify() -> bool:
    state = load()
    bloom = state["🌺"]
    g, shield = sign(bloom)
    ok = True
    for k, (a, b) in enumerate(zip(shield, state["🛡️"])):
        if a != b:
            print(f"ring {k} ({RINGS[k]}): residue mismatch "
                  f"(got {a}, stored {b})")
            ok = False
    if g != state.get("🧬"):
        print(f"fold mismatch (got {g}, stored {state.get('🧬')})")
        ok = False
    if ok:
        print(f"verified; fold={g}")
    else:
        print("refuse to publish")
    return ok


def concat() -> None:
    state = load()
    bloom = state["🌺"]
    parts: list[str] = []
    for k, rk in enumerate(bloom):
        for j in range(1, rk + 1):
            path = SECTIONS / f"s{k}_{j}.md"
            if path.exists():
                parts.append(path.read_text().rstrip() + "\n")
    PAPER.write_text("\n".join(parts))


def publish() -> None:
    if not verify():
        raise SystemExit(1)
    concat()
    state = load()
    print(f"paper ID (fold) = {state['fold']}")


def heal(src: list[int]) -> None:
    state = load()
    for k, target in enumerate(src):
        while state["🌺"][k] < target:
            grow(k)
            state = load()


def main(argv: list[str]) -> int:
    if len(argv) < 2:
        print("usage: bloom.py {grow k | verify | publish | heal k0,k1,...,k6}")
        return 2
    cmd = argv[1]
    if cmd == "grow":
        grow(int(argv[2]))
    elif cmd == "verify":
        return 0 if verify() else 1
    elif cmd == "publish":
        publish()
    elif cmd == "heal":
        heal([int(x) for x in argv[2].split(",")])
    else:
        print(f"unknown command: {cmd}")
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
