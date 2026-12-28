# ReelKit

Small open-source CLI for short-form video editors: generate a hook-first caption with hashtags, and plan beat-synced cut timestamps for a trending-audio edit.

## Install
No dependencies. Python 3.9+.

```bash
git clone https://github.com/YOUR-USERNAME/reelkit.git
cd reelkit
```

## Usage
```bash
python3 reelkit.py caption anime --a Gojo --b Sukuna
python3 reelkit.py beats 17 --drop 3.5 --bpm 109
```

`beats` prints JSON cut timestamps: tension until the drop, then a cut on every beat — paste them into your editor markers.

## Why
Editors lose retention in the first 3 seconds. ReelKit enforces the two things that fix it: a hook/question in line one, and cuts locked to the audio drop.

## Contributing
Issues and PRs welcome: new hook templates, hashtag packs per niche, editor export formats (CapCut/Premiere markers).

## License
MIT
