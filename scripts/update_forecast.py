"""Put NotADegen's next forecast in README.md. Standard library only."""
import json
import re
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

SOURCE = "https://raw.githubusercontent.com/Sherap24/NotADegen/ledger/upcoming.json"
README = Path(__file__).resolve().parent.parent / "README.md"
BLOCK = re.compile(r"(<!-- forecast starts -->\n).*?(\n<!-- forecast ends -->)", re.S)


def club(name: str) -> str:
    """Keep letters, digits and simple punctuation, so data can never add markup or links."""
    name = re.sub(r"[^\w &'-]", "", str(name))[:40]
    return re.sub(r"^AFC | A?FC$", "", name).strip()


def render(matches: list, now: datetime) -> str:
    ahead = [(datetime.fromisoformat(m["kickoff_utc"]), m) for m in matches]
    ahead = sorted((x for x in ahead if x[0] > now), key=lambda x: (x[0], x[1]["home"]))
    if not ahead:
        return "> **Next forecast:** none published right now."
    kickoff, m = ahead[0]
    p = [float(x) for x in m["p"]]
    if len(p) != 3 or not all(0 <= x <= 1 for x in p) or abs(sum(p) - 1) > 0.01:
        raise ValueError(f"not three chances that add up to 1: {p}")
    home, away = club(m["home"]), club(m["away"])
    when = f"{kickoff.day} {kickoff:%b %Y, %H:%M} UTC"
    return (
        f"> **Next forecast: {home} v {away}**, {when}  \n"
        f"> {home} {p[0]:.0%} · Draw {p[1]:.0%} · {away} {p[2]:.0%}"
    )


def main() -> None:
    with urllib.request.urlopen(SOURCE, timeout=30) as r:
        matches = json.load(r)["matches"]
    text = README.read_text(encoding="utf-8")
    block = render(matches, datetime.now(timezone.utc))
    new, n = BLOCK.subn(lambda m: m[1] + block + m[2], text)
    if n != 1:
        raise SystemExit("README.md needs exactly one forecast block")
    README.write_text(new, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
