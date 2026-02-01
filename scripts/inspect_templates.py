import os, re
ROOT = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'store', 'templates')
print('Scanning templates in', ROOT)
errors = []
for dirpath, dirs, files in os.walk(ROOT):
    for f in files:
        if not f.endswith('.html'): continue
        path = os.path.join(dirpath, f)
        with open(path, 'r', encoding='utf-8') as fh:
            text = fh.read()
        blocks = re.findall(r"\{\%\s*block\s+([\w_\-]+)\s*\%\}", text)
        endblocks = re.findall(r"\{\%\s*endblock\s*(?:[\w_\-]+)?\s*\%\}", text)
        if len(blocks) != len(endblocks):
            errors.append((path, 'mismatched block/endblock count', len(blocks), len(endblocks)))
        dup = {b: blocks.count(b) for b in set(blocks) if blocks.count(b) > 1}
        if dup:
            errors.append((path, 'duplicate blocks', dup))
        # find malformed combined tags like '{% block' split across lines
        if re.search(r"\{\%[^%]*\n[^%]*block", text):
            errors.append((path, 'possible broken tag with newline'))
        # show exact occurrences
        if errors and errors[-1][0]==path:
            print('\nFILE:', path)
            with open(path, 'r', encoding='utf-8') as fh:
                for i, line in enumerate(fh, start=1):
                    if 'block' in line or 'endblock' in line or '{%' in line:
                        print(f'{i:03d}: {line.rstrip()}')

if not errors:
    print('No issues found')
else:
    print('\nFound issues in', len(errors), 'files:')
    for e in errors:
        print(e)
