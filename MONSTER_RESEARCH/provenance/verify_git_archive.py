"""Compare every recovery Git blob against the local manifest and exact file set.

Run: python -B verify_git_archive.py GIT_DIR REF LOCAL_RECOVERY [RECEIPT.json]
Use a fresh independent repository fetched from GitHub for remote verification.
For precommit index verification use REF=:INDEX:. No research code is executed.
"""
import hashlib
import io
import json
import subprocess
import sys
import tarfile
from pathlib import Path


def main():
    repo, ref, local = sys.argv[1:4]
    local = Path(local).resolve()

    def git(*args):
        return subprocess.check_output(['git', '-c', 'core.longpaths=true', '-C', repo, *args])

    sha = lambda b: hashlib.sha256(b).hexdigest()
    manifest = (local / 'MANIFEST.sha256').read_bytes()
    expected = {line.split('  ', 1)[1]: line.split('  ', 1)[0] for line in manifest.decode('utf-8').splitlines()}
    expected['MANIFEST.sha256'] = sha(manifest)
    errors = []
    actual = {}
    if ref == ':INDEX:':
        entries = git('ls-files', '-s', '-z', '--', 'MONSTER_RESEARCH/').split(b'\0')
        for entry in entries:
            if not entry:
                continue
            metadata, name = entry.split(b'\t', 1)
            mode, oid, stage = metadata.split()
            assert stage == b'0'
            path = name.decode('utf-8').removeprefix('MONSTER_RESEARCH/')
            content = git('cat-file', 'blob', oid.decode('ascii'))
            actual[path] = dict(bytes=len(content), sha256=sha(content))
        commit = None
        remote = None
    else:
        commit = git('rev-parse', ref).decode().strip()
        remote = git('remote', 'get-url', 'origin').decode().strip()
        # git archive exports exact blob bytes. No checkout newline conversion.
        payload = git('archive', '--format=tar', commit, 'MONSTER_RESEARCH')
        with tarfile.open(fileobj=io.BytesIO(payload), mode='r:') as archive:
            for member in archive:
                if member.isdir():
                    continue
                assert member.isfile(), member.name
                path = member.name.removeprefix('MONSTER_RESEARCH/')
                assert path not in actual
                b = archive.extractfile(member).read()
                actual[path] = dict(bytes=len(b), sha256=sha(b))
    if set(actual) != set(expected):
        errors.append(dict(missing=sorted(set(expected)-set(actual)), extra=sorted(set(actual)-set(expected))))
    for name, row in actual.items():
        if expected.get(name) != row['sha256']:
            errors.append(dict(path=name, expected=expected.get(name), actual=row['sha256']))
        if (local / name).is_file() and sha((local / name).read_bytes()) != row['sha256']:
            errors.append(dict(path=name, reason='local-versus-Git byte mismatch'))
    result = dict(status='PASS' if not errors else 'FAIL', commit=commit, ref=ref, remote=remote,
                  repository_object_database=str(Path(repo).resolve()),
                  method='Read exact Git blobs; compare complete path set and all SHA-256 values with local manifest',
                  files=len(actual), bytes=sum(r['bytes'] for r in actual.values()),
                  manifest_sha256=sha(manifest), manifest_itself_verified=actual.get('MANIFEST.sha256', {}).get('sha256') == sha(manifest),
                  errors=errors, files_verified=actual)
    if len(sys.argv) > 4:
        Path(sys.argv[4]).write_bytes((json.dumps(result, indent=2)+'\n').encode('utf-8'))
    print(json.dumps({k:v for k,v in result.items() if k != 'files_verified'}, indent=2))
    return int(bool(errors))


if __name__ == '__main__':
    sys.exit(main())
