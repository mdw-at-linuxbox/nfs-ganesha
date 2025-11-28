# [destdir] prefix wheel
import os, sys, re
what=sys.executable
v=[what]
v.extend(['-m', 'pip', 'install'])
d=os.environ.get("DESTDIR")
if d:
 v.extend(['--root', d])
v.extend(['--no-deps','--disable-pip-version-check',
   '--progress-bar','off','--verbose','--ignore-installed',
   '--no-warn-script-location','--no-index','--no-cache-dir'])
for d in sys.argv[1:]:
 m = re.match("(.*)/[^/]*\\.whl$", d)
 if m:
  v.extend(['--find-links', m.group(1)])
v.extend(sys.argv[1:])
print("executing {} {}".format(what, " ".join(v[1:])),file=sys.stderr)
os.execv(what, v)
