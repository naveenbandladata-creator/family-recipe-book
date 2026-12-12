import glob, sys
bad = 0
for f in sorted(glob.glob('*.md')):
    if f == 'README.md':
        continue
    lines = [l.rstrip() for l in open(f) if l.strip()]
    ok = (lines and lines[0].startswith('# ')
          and any(l.startswith('- ') for l in lines)
          and any(not l.startswith(('#', '- ')) for l in lines))
    print(('ok    ' if ok else 'FAIL  ') + f)
    bad += not ok
if bad:
    print(bad, 'recipe(s) need a title, ingredients (- lines) and a method')
sys.exit(1 if bad else 0)
