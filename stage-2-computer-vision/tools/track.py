#!/usr/bin/env python3
"""Progress helper for Stage 2. Run from the stage-2-computer-vision folder.

Units are named m<module>-u<unit>, for example m1-u1 (the form 1.1 is also accepted).

  python tools/track.py new m1-u2                         create a unit folder from the templates
  python tools/track.py log 2.5 m1-u1 "Bayer demo, JPEG"  log study hours on a unit
  python tools/track.py source m1-u1 "Image Sensing" --type video --by "S. Nayar" --url <link> --hours 0.5
                                                          record an extra resource and create its note file
  python tools/track.py status m1-u1 done --kaggle <link> set a unit's status
  python tools/track.py note m1-u1 "Revisit Bayer naming" save a one-line note on a unit
  python tools/track.py test m1 --quiz 80 --practical pass --viva 3.7 --paper-card --examiner "Name" --passed
  python tools/track.py summary                           print the current position

Statuses: not_started, learning, notebook_done, done
Source types: book, video, paper, blog, course, code, dataset, other
"""
import argparse
import json
import re
import sys
from datetime import date, datetime, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROGRESS = ROOT / "progress.json"
CURRICULUM = ROOT / "curriculum" / "curriculum.json"
TEMPLATES = ROOT / "templates"
STATUSES = ["not_started", "learning", "notebook_done", "done"]
SOURCE_TYPES = ["book", "video", "paper", "blog", "course", "code", "dataset", "other"]
COMPLETE = {"notebook_done", "done"}


def load():
    return (json.loads(PROGRESS.read_text(encoding="utf-8")),
            json.loads(CURRICULUM.read_text(encoding="utf-8")))


def save(progress):
    PROGRESS.write_text(json.dumps(progress, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def normalise(uid):
    uid = uid.strip().lower()
    m = re.fullmatch(r"(\d+)\.(\d+)", uid)
    return f"m{m.group(1)}-u{m.group(2)}" if m else uid


def find_unit(cur, uid):
    uid = normalise(uid)
    for m in cur["modules"]:
        for u in m["units"]:
            if u["id"] == uid:
                return m, u
    sys.exit(f"Unknown unit {uid!r}. Units run from m1-u1 to m8-u7.")


def day_of(text):
    return datetime.strptime(text, "%Y-%m-%d").date() if text else date.today()


def unit_record(progress, uid):
    return progress["units"].setdefault(
        uid, {"status": "not_started", "started": "", "finished": "", "kaggle": "", "note": ""})


def touch_started(progress, uid, day):
    rec = unit_record(progress, uid)
    if rec["status"] == "not_started":
        rec["status"] = "learning"
    if not rec["started"]:
        rec["started"] = day


def fill(text, values):
    for key, value in values.items():
        text = text.replace("{{" + key + "}}", value)
    return text


def unit_values(cur, m, u):
    start = date.fromisoformat(cur["start_date"])
    a, b = u["days"]
    fmt = lambda d: f"{d.day} {d.strftime('%b')} {d.year}"
    bullets = lambda text: "- " + text.replace("; ", "\n- ")
    return {"UNIT_ID": u["id"], "UNIT_CODE": u["code"], "UNIT_TITLE": u["title"], "SLUG": u["slug"],
            "MODULE_ID": str(m["id"]), "MODULE_TITLE": m["title"], "LEVEL": m["level"],
            "DAYS": f"Day {a}" if a == b else f"Days {a} to {b}",
            "DATES": fmt(start + timedelta(a - 1)) + ("" if a == b else " to " + fmt(start + timedelta(b - 1))),
            "LEARN": u["learn"], "NOTEBOOK": u["notebook"], "CHECK": u["check"], "RESEARCH": u["research"],
            "NEXT": u["next"], "READ": bullets(u["read"]), "PAPERS": bullets(u["papers"])}


def cmd_new(args, progress, cur):
    m, u = find_unit(cur, args.unit)
    folder = ROOT / u["slug"]
    if folder.exists():
        sys.exit(f"{u['slug']}/ already exists.")
    v = unit_values(cur, m, u)
    (folder / "docs" / "notes").mkdir(parents=True)
    (folder / "private").mkdir()
    notebook = (TEMPLATES / "unit-notebook.ipynb").read_text(encoding="utf-8")
    notebook = fill(notebook, {k: json.dumps(val)[1:-1] for k, val in v.items()})  # keep the JSON valid
    (folder / f"{u['slug']}.ipynb").write_text(notebook, encoding="utf-8")
    for template, target in [("unit-docs-README.md", "docs/README.md"), ("unit-resources.md", "docs/resources.md"),
                             ("notes-README.md", "docs/notes/README.md"), ("private-README.md", "private/README.md"),
                             ("unit-test-template.md", "private/unit-test.md")]:
        (folder / target).write_text(fill((TEMPLATES / template).read_text(encoding="utf-8"), v), encoding="utf-8")
    print(f"Created {u['slug']}/ (notebook, docs/, docs/notes/, private/)")


def cmd_log(args, progress, cur):
    _, u = find_unit(cur, args.unit)
    day = day_of(args.date).isoformat()
    progress["log"].append({"date": day, "hours": args.hours, "unit": u["id"], "note": args.note})
    progress["log"].sort(key=lambda e: e["date"])
    touch_started(progress, u["id"], day)
    total = sum(e["hours"] for e in progress["log"] if e["unit"] == u["id"])
    print(f"Logged {args.hours:g} h on {u['id']} ({day}). Unit total: {total:g} h.")


def slugify(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")[:50] or "note"


def cmd_source(args, progress, cur):
    m, u = find_unit(cur, args.unit)
    day = day_of(args.date).isoformat()
    entry = {"date": day, "unit": u["id"], "title": args.title, "type": args.type, "by": args.by or "",
             "url": args.url or "", "note_file": ""}
    notes_dir = ROOT / u["slug"] / "docs" / "notes"
    if notes_dir.exists() and not args.no_file:
        name = f"{day}-{slugify(args.title)}.md"
        note = fill((TEMPLATES / "note-template.md").read_text(encoding="utf-8"),
                    {"TITLE": args.title, "UNIT_ID": u["id"], "TYPE": args.type, "BY": args.by or "",
                     "URL": args.url or "", "DATE": day})
        (notes_dir / name).write_text(note, encoding="utf-8")
        index = notes_dir / "README.md"
        if index.exists():
            link = f"[{args.title}]({args.url})" if args.url else args.title
            with index.open("a", encoding="utf-8") as f:
                f.write(f"| {day} | {link} | {args.type} | [{name}]({name}) |\n")
        entry["note_file"] = f"{u['slug']}/docs/notes/{name}"
        print(f"Created {entry['note_file']}")
    elif not notes_dir.exists():
        print(f"Note file not created: run `python tools/track.py new {u['id']}` first.")
    progress.setdefault("sources", []).append(entry)
    if args.hours:
        progress["log"].append({"date": day, "hours": args.hours, "unit": u["id"], "note": f"Source: {args.title}"})
        progress["log"].sort(key=lambda e: e["date"])
    touch_started(progress, u["id"], day)
    print(f"Recorded {args.type} '{args.title}' on {u['id']}.")


def cmd_status(args, progress, cur):
    _, u = find_unit(cur, args.unit)
    rec = unit_record(progress, u["id"])
    day = day_of(args.date).isoformat()
    rec["status"] = args.status
    if args.status != "not_started" and not rec["started"]:
        rec["started"] = day
    rec["finished"] = (rec["finished"] or day) if args.status in COMPLETE else ""
    if args.kaggle:
        rec["kaggle"] = args.kaggle
    print(f"{u['id']} -> {args.status}")


def cmd_note(args, progress, cur):
    _, u = find_unit(cur, args.unit)
    unit_record(progress, u["id"])["note"] = args.text
    print(f"Note saved on {u['id']}.")


def cmd_test(args, progress, cur):
    key = args.module.lower()
    if key not in {f"m{m['id']}" for m in cur["modules"]}:
        sys.exit("Module must be m1 to m8.")
    rec = progress["tests"].setdefault(key, {})
    rec["date"] = day_of(args.date).isoformat()
    for field in ("quiz", "practical", "viva", "examiner"):
        if getattr(args, field) is not None:
            rec[field] = getattr(args, field)
    if args.paper_card:
        rec["paper_card"] = True
    rec["passed"] = bool(args.passed)
    print(f"{key} test saved.")


def cmd_summary(args, progress, cur):
    today = date.today()
    start = date.fromisoformat(cur["start_date"])
    day_no = (today - start).days + 1
    units = [u for m in cur["modules"] for u in m["units"]]
    status = lambda uid: progress["units"].get(uid, {}).get("status", "not_started")
    expected = sum(1 for u in units if u["days"][1] < day_no)
    complete = sum(1 for u in units if status(u["id"]) in COMPLETE)
    hours = sum(e["hours"] for e in progress["log"])
    diff = complete - expected
    state = "on track" if diff == 0 else (f"{diff} unit(s) ahead" if diff > 0 else f"{-diff} unit(s) behind")
    print(f"Day {day_no} of {cur['total_days']} ({today.isoformat()})")
    print(f"Units complete: {complete}/{len(units)}   Hours: {hours:g}   Extra sources: "
          f"{len(progress.get('sources', []))}   Schedule: {state}")
    planned = [u for u in units if u["days"][0] <= day_no <= u["days"][1]]
    if planned:
        print("Planned today: " + ", ".join(f"{u['id']} {u['title']}" for u in planned))


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("new", help="create a unit folder from the templates")
    s.add_argument("unit")
    s.set_defaults(func=cmd_new, saves=False)

    s = sub.add_parser("log", help="log study hours on a unit")
    s.add_argument("hours", type=float)
    s.add_argument("unit")
    s.add_argument("note", nargs="?", default="")
    s.add_argument("--date", help="YYYY-MM-DD, default today")
    s.set_defaults(func=cmd_log, saves=True)

    s = sub.add_parser("source", help="record an extra resource and create its note file")
    s.add_argument("unit")
    s.add_argument("title")
    s.add_argument("--type", choices=SOURCE_TYPES, default="other")
    s.add_argument("--by", help="author or creator")
    s.add_argument("--url")
    s.add_argument("--hours", type=float, help="also log this much study time")
    s.add_argument("--no-file", action="store_true", help="record it without creating a note file")
    s.add_argument("--date", help="YYYY-MM-DD, default today")
    s.set_defaults(func=cmd_source, saves=True)

    s = sub.add_parser("status", help="set a unit's status")
    s.add_argument("unit")
    s.add_argument("status", choices=STATUSES)
    s.add_argument("--kaggle", help="link to the Kaggle saved version")
    s.add_argument("--date", help="YYYY-MM-DD, default today")
    s.set_defaults(func=cmd_status, saves=True)

    s = sub.add_parser("note", help="save a one-line note on a unit")
    s.add_argument("unit")
    s.add_argument("text")
    s.set_defaults(func=cmd_note, saves=True)

    s = sub.add_parser("test", help="record a module test")
    s.add_argument("module", help="m1 to m8")
    s.add_argument("--quiz", type=float, help="concept quiz score, percent")
    s.add_argument("--practical", choices=["pass", "fail"])
    s.add_argument("--viva", type=float, help="average viva score, 1 to 5")
    s.add_argument("--paper-card", action="store_true")
    s.add_argument("--examiner")
    s.add_argument("--passed", action="store_true")
    s.add_argument("--date", help="YYYY-MM-DD, default today")
    s.set_defaults(func=cmd_test, saves=True)

    s = sub.add_parser("summary", help="print the current position")
    s.set_defaults(func=cmd_summary, saves=False)

    args = p.parse_args()
    progress, cur = load()
    progress.setdefault("sources", [])
    args.func(args, progress, cur)
    if args.saves:
        save(progress)


if __name__ == "__main__":
    main()
