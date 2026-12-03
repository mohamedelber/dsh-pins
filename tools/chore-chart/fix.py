"""Apply fact-check fixes. Usage: python3 fix.py /path/to/chore-chart
Edits build.py, charts.py and mkpdf.py in place. Each old string must occur exactly once."""
import sys, os

folder = sys.argv[1]

FIXES = {
    "build.py": [
        # US English: "check box", not "tick box"
        ("Eight starter chores with icons and a tick box for every day.",
         "Eight starter chores with icons and a check box for every day."),
        ("Weekly chore chart for ages 6 to 8 with eight chores and tick boxes",
         "Weekly chore chart for ages 6 to 8 with eight chores and check boxes"),
        # US English: "tick", "all term" (UK school term)
        ("and tick the boxes with a dry-erase marker so one copy lasts all term.",
         "and check off the boxes with a dry-erase marker so one copy lasts for months."),
        # US English: cupboard -> cabinet
        ("such as the fridge, a kitchen cupboard door or by the drop zone.",
         "such as the fridge, a kitchen cabinet door or by the drop zone."),
        # Table: an 8-year-old belongs on the 6-to-8 chart, not only the 9-to-12 chart
        ('walk the dog, put away groceries", "Ages 9 to 12"]',
         'walk the dog, put away groceries", "Ages 6 to 8 or 9 to 12"]'),
        # "deep-clean rooms" is not in AAP, AACAP or UAEX lists; UAEX 12+ lists babysitting
        ("cook a complete meal, deep-clean rooms, run errands,",
         "cook a complete meal, babysit younger siblings, run errands,"),
        # AAP lists sibling care at 11-12 "with an adult present at home"; it doesn't say "only"
        ("The AAP says 11- and 12-year-olds can watch younger siblings only with an adult at home.",
         "The AAP lists watching younger siblings as a job for 11- and 12-year-olds with an adult present at home, so save babysitting on their own for when they're older."),
        # US English: wonky (UK informal)
        ("A wonky bed that a 4-year-old made alone is a win.",
         "A lumpy bed that a 4-year-old made alone is a win."),
        # US English: pocket money -> allowance
        ('h2("Stickers, Points or Pocket Money?")',
         'h2("Stickers, Points or Allowance?")'),
        # AAP source says tokens work better for "early school-age" children
        ("suggests tokens such as stars for young children and points",
         "suggests tokens such as stars for early school-age children and points"),
        # Rossmann: task involvement was measured at ages 3-4 (not "from")
        ("from age 3 or 4 was linked to success in their mid-twenties.",
         "at ages 3 and 4 was linked to success in their mid-twenties."),
    ],
    "charts.py": [
        ("Ages 6 to 8  ·  tick a box when the job is done",
         "Ages 6 to 8  ·  check a box when the job is done"),
        ("Ages 9 to 12  ·  tick each day, add up your points on Sunday",
         "Ages 9 to 12  ·  check each day, add up your points on Sunday"),
    ],
    # Teen chart section label is drawn in mkpdf.py, not charts.py
    "mkpdf.py": [
        ("ONCE A WEEK  ·  tick the day you did it",
         "ONCE A WEEK  ·  check the day you did it"),
    ],
}

for fname, pairs in FIXES.items():
    path = os.path.join(folder, fname)
    src = open(path, encoding="utf-8").read()
    for old, new in pairs:
        n = src.count(old)
        assert n == 1, f"{fname}: expected 1 occurrence, found {n}: {old!r}"
        src = src.replace(old, new)
    open(path, "w", encoding="utf-8").write(src)
    print(f"{fname}: {len(pairs)} fixes applied")
