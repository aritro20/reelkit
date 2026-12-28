#!/usr/bin/env python3
"""ReelKit - caption, hashtag and beat-cut planner for short-form editors."""
import argparse, json, math, sys

HOOKS = {
    "fight": ["{a} VS {b} — who actually won?", "He finally snapped.", "The strongest finally met."],
    "emotional": ["He could have had everything. He chose everyone.", "This scene broke everyone."],
    "random": ["Wait for the drop.", "POV: the edit finds you."],
}
TAGS = {
    "anime": ["#AnimeEdit", "#MangaEdit", "#AnimeReels", "#Otaku"],
    "fight": ["#AnimeEdit", "#MangaEdit", "#AnimeReels"],
    "movie": ["#MovieEdit", "#FilmEdit", "#Cinema"],
    "gaming": ["#GamingEdit", "#GameEdit"],
    "sports": ["#SportsEdit", "#Highlights"],
    "random": ["#RandomEdits", "#Edit"],
}

def caption(topic, a="", b="", kind="fight"):
    hook = HOOKS.get(kind, HOOKS["random"])[0].format(a=a or "A", b=b or "B")
    tags = " ".join(TAGS.get(topic, TAGS["random"]))
    return f"{hook}\n\n{topic.title()} edit — daily at 8 PM.\n{tags}"

def beat_cuts(duration, drop_at, bpm):
    """Return cut timestamps: tension until drop, then cuts every beat."""
    if duration <= 0 or bpm <= 0:
        raise ValueError("duration and bpm must be positive")
    beat = 60.0 / bpm
    cuts, t = [0.0], float(drop_at)
    while t < duration:
        cuts.append(round(t, 3)); t += beat
    cuts.append(float(duration))
    return cuts

def main(argv=None):
    p = argparse.ArgumentParser(prog="reelkit", description=__doc__)
    sub = p.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("caption"); c.add_argument("topic"); c.add_argument("--a", default=""); c.add_argument("--b", default=""); c.add_argument("--kind", default="fight")
    b = sub.add_parser("beats"); b.add_argument("duration", type=float); b.add_argument("--drop", type=float, default=3.5); b.add_argument("--bpm", type=float, default=109)
    args = p.parse_args(argv)
    if args.cmd == "caption":
        print(caption(args.topic, args.a, args.b, args.kind))
    else:
        print(json.dumps(beat_cuts(args.duration, args.drop, args.bpm)))
    return 0

if __name__ == "__main__":
    sys.exit(main())
