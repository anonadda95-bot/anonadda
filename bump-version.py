# Run after changing the site's files, before pushing:  python3 bump-version.py
# Visitors who have the site open then see "A new version of Anon Adda is ready. Tap to refresh".
import json, re, time
v = time.strftime('%Y%m%d%H%M', time.gmtime())
p = 'index.html'
s = open(p, encoding='utf-8').read()
s, n = re.subn(r'window\.APP_V="[0-9]*"', 'window.APP_V="%s"' % v, s)
assert n == 1, 'APP_V marker not found'
open(p, 'w', encoding='utf-8').write(s)
json.dump({'v': v}, open('version.json', 'w'))
print('version', v)
