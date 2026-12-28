import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from reelkit import caption, beat_cuts

def test_caption_has_hook_and_tags():
    out = caption("anime", "Gojo", "Sukuna")
    assert "GOJO" not in out and "Gojo VS Sukuna" in out and "#AnimeEdit" in out

def test_beat_cuts_start_at_drop():
    cuts = beat_cuts(17, 3.5, 109)
    assert cuts[0] == 0.0 and cuts[1] == 3.5 and cuts[-1] == 17.0
    assert all(b > a for a, b in zip(cuts, cuts[1:]))
