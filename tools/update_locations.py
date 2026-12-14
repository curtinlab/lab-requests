#!/usr/bin/env python3
"""Keep the Receive form's list of valid locations in step with the inventory's Locations sheet.

Reads data/locations.json from the public inventory site and rewrites the description of the
"Storage location" field in .github/ISSUE_TEMPLATE/receive.yml. (GitHub can't pre-fill a dropdown
from a link, so the field stays a pre-filled text box with this list under it.)

Usage: python3 tools/update_locations.py [path-or-URL of locations.json]
Run daily, and on demand, by .github/workflows/update-locations.yml.
"""
import json, re, sys, urllib.request
from pathlib import Path

SRC = sys.argv[1] if len(sys.argv) > 1 else 'https://curtinlab.github.io/lab-inventory/data/locations.json'
FORM = Path(__file__).resolve().parent.parent / '.github' / 'ISSUE_TEMPLATE' / 'receive.yml'


def load(src):
    if src.startswith('http'):
        with urllib.request.urlopen(src, timeout=30) as r:
            return json.load(r)
    return json.loads(Path(src).read_text(encoding='utf-8'))


def runs(locs):
    """'1, 2, 3, 5, Fridge' -> '1–3, 5, Fridge' (numbers first, in order)."""
    nums = sorted(int(l) for l in locs if l.isdigit())
    out, i = [], 0
    while i < len(nums):
        j = i
        while j + 1 < len(nums) and nums[j + 1] == nums[j] + 1:
            j += 1
        out.append(str(nums[i]) if i == j else f'{nums[i]}–{nums[j]}')
        i = j + 1
    return ', '.join(out + [l for l in locs if not l.isdigit()])


def describe(rooms):
    parts = [f"Room {room}: {runs(locs)}" for room, locs in rooms.items() if room not in ('', '—')]
    parts += [f"no room (put — as the room): {', '.join(locs)}" for room, locs in rooms.items() if room in ('', '—')]
    return ('The numbered zone from the floor plan, or a named spot. Valid locations: ' + '; '.join(parts) + '.')


def main():
    rooms = load(SRC)['rooms']
    text = FORM.read_text(encoding='utf-8')
    new = describe(rooms).replace('"', "'")
    pat = re.compile(r'(    id: location\n    attributes:\n      label: [^\n]*\n      description: )[^\n]*')
    if not pat.search(text):
        sys.exit('Could not find the Storage location field in receive.yml')
    out = pat.sub(lambda m: m.group(1) + json.dumps(new, ensure_ascii=False), text)
    if out != text:
        FORM.write_text(out, encoding='utf-8')
        print('Updated:', new)
    else:
        print('Already current.')


if __name__ == '__main__':
    main()
