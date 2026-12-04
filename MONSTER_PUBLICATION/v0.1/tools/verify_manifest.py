"""Verify all allowlisted package files without scientific imports or execution."""
from pathlib import Path, PurePosixPath
import hashlib, json, sys
ROOT=Path(__file__).resolve().parents[1]
def main():
    allowed=(ROOT/'PUBLICATION_ALLOWLIST.txt').read_text(encoding='utf-8').splitlines()
    if len(allowed)!=len(set(allowed)):raise ValueError('Duplicate allowlist path')
    expected={}
    for line in (ROOT/'MANIFEST.sha256').read_text(encoding='utf-8').splitlines():
        h,n=line.split('  ',1);p=PurePosixPath(n)
        if len(h)!=64 or any(c not in '0123456789abcdef' for c in h):raise ValueError('Invalid hash')
        if p.is_absolute() or '..' in p.parts or '\\' in n or ':' in n or n in expected:raise ValueError('Unsafe or duplicate path')
        expected[n]=h
    if set(expected)|{'MANIFEST.sha256'}!=set(allowed):raise ValueError('Manifest and allowlist differ')
    total=0
    for n,h in expected.items():
        b=(ROOT/n).read_bytes();total+=len(b)
        if hashlib.sha256(b).hexdigest()!=h:raise ValueError('Hash mismatch: '+n)
    print(json.dumps(dict(status='PASS',manifest_covered_files=len(expected),allowlisted_files=len(allowed),manifest_covered_bytes=total,manifest_sha256=hashlib.sha256((ROOT/'MANIFEST.sha256').read_bytes()).hexdigest(),scope='Listed files verified; generated run/build/environment files outside the allowlist are not covered. The external transport receipt authenticates the ZIP and manifest.'),indent=2))
if __name__=='__main__':
    try:main()
    except (OSError,ValueError) as e:print(json.dumps(dict(status='FAIL',error=str(e))),file=sys.stderr);sys.exit(1)
