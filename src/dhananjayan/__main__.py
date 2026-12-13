from __future__ import annotations

import argparse
import json

from . import __version__, _card, experience, profile, projects, writing
from ._archive import load


def main() -> None:
    parser = argparse.ArgumentParser(prog="dhananjayan", description="Dhananjayan Sudhakar, in your terminal.")
    parser.add_argument("command", nargs="?", choices=["about", "work", "projects", "writing", "read"], default="about")
    parser.add_argument("identifier", nargs="?", help="writing id, for `read`")
    parser.add_argument("--json", action="store_true", dest="as_json", help="print raw JSON")
    parser.add_argument("--version", action="version", version=f"dhananjayan {__version__}")
    args = parser.parse_args()

    if args.command == "read":
        if not args.identifier:
            parser.error("read needs a writing id; see `dhananjayan writing`")
        item = writing.read(args.identifier)
        if item is None:
            raise SystemExit(f"No writing called {args.identifier!r}; see `dhananjayan writing`.")
        print(json.dumps(item, indent=2, ensure_ascii=False) if args.as_json else _card.read(item))
        return

    payload = {
        "about": profile.summary,
        "work": experience.all,
        "projects": projects.featured,
        "writing": writing.list,
    }[args.command]()
    if args.as_json:
        print(json.dumps(payload, indent=2, ensure_ascii=False))
    elif args.command == "about":
        print(_card.card(load()))
    elif args.command == "work":
        print(_card.work(load()))
    elif args.command == "projects":
        print(_card.projects(payload))
    else:
        print(_card.writing(payload))


if __name__ == "__main__":
    main()
