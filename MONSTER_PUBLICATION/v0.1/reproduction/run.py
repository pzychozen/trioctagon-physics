"""Portable hash-gated reproduction of unchanged Monster checkpoints.

Dry runs parse/compile source without importing or executing research code.
Actual runs write only in newly created disposable folders. No network needed.
"""
from pathlib import Path,PurePosixPath
import argparse,ast,datetime,hashlib,importlib,importlib.metadata,json,os,re,subprocess,sys,time,zipfile
ROOT=Path(__file__).resolve().parents[1]
CONFIG=ROOT/'reproduction/checkpoints.json'
def digest(b):return hashlib.sha256(b).hexdigest()
def dump(p,obj):p.write_text(json.dumps(obj,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
def differences(ref,actual,path='$'):
    if type(ref)!=type(actual):return [dict(path=path,kind='type',reference=ref,actual=actual)]
    result=[]
    if isinstance(ref,dict):
        for k in sorted(set(ref)|set(actual)):
            if k not in ref or k not in actual:result.append(dict(path=path+'.'+k,kind='key_presence',reference=ref.get(k),actual=actual.get(k)))
            else:result.extend(differences(ref[k],actual[k],path+'.'+k))
    elif isinstance(ref,list):
        if len(ref)!=len(actual):result.append(dict(path=path,kind='length',reference=len(ref),actual=len(actual)))
        for i,(x,y) in enumerate(zip(ref,actual)):result.extend(differences(x,y,f'{path}[{i}]'))
    elif ref!=actual:result.append(dict(path=path,kind='value',reference=ref,actual=actual))
    return result
def verify(config):
    archive=ROOT/config['archive']['path'];blob=archive.read_bytes()
    if digest(blob)!=config['archive']['sha256']:raise ValueError('Original archive hash mismatch')
    expected={x['name']:x for x in config['members']}
    with zipfile.ZipFile(archive) as z:
        if z.testzip() is not None or len(z.namelist())!=len(set(z.namelist())):raise ValueError('ZIP integrity error')
        if set(z.namelist())!=set(expected):raise ValueError('Unexpected archive members')
        data={}
        for n in z.namelist():
            if PurePosixPath(n).name!=n or '\\' in n:raise ValueError('Unsafe archive path')
            b=z.read(n);row=expected[n]
            if len(b)!=row['bytes'] or digest(b)!=row['sha256']:raise ValueError('Member mismatch: '+n)
            if (ROOT/'frozen/checkpoint_17'/n).read_bytes()!=b:raise ValueError('Accessible member mismatch: '+n)
            data[n]=b
    return data
def environment(config):
    if sys.version_info<(3,11):raise ValueError('Use Python 3.11 or newer; tested baseline is 3.11.15')
    versions={}
    for name,expected in config['packages'].items():
        importlib.import_module(name)
        actual=importlib.metadata.version(name);versions[name]=actual
        if actual!=expected:raise ValueError(f'{name}={actual}; tested pin is {expected}')
    return dict(python=sys.version.split()[0],platform=sys.platform,packages=versions)
def inspect(entry,data):
    checked=[]
    for n in entry['source_dependencies']:
        compile(data[n],n,'exec');tree=ast.parse(data[n],filename=n)
        for node in ast.walk(tree):
            if isinstance(node,(ast.Import,ast.ImportFrom)):
                modules=[a.name for a in node.names] if isinstance(node,ast.Import) else [node.module or '']
                for m in modules:
                    base=m.split('.')[0]
                    if base.startswith('monster_') and base+'.py' not in data:raise ValueError('Missing local import: '+base)
        checked.append(n)
    for n in entry['literal_file_dependencies']:
        if n not in data:raise ValueError('Missing input: '+n)
    json.loads(data[entry['result']])
    return dict(checkpoint=entry['checkpoint'],script=entry['script'],result=entry['result'],output_mode=entry['output_mode'],command=['python','-B',entry['script']],source_dependencies_compiled=checked,literal_file_dependencies=entry['literal_file_dependencies'],status='PASS_STATIC_DEPENDENCY_COMMAND_CHECK',research_code_executed=False)
def execute(entry,data,run_id,envinfo):
    if not re.fullmatch('[A-Za-z0-9_-]{1,48}',run_id):raise ValueError('Run ID must be 1–48 letters, digits, hyphens or underscores')
    run=ROOT/'_runs'/f"CP{entry['checkpoint']:02d}"/run_id
    run.mkdir(parents=True,exist_ok=False)
    work=run/'execution';work.mkdir()
    for n,b in data.items():
        (work/n).write_bytes(b)
        if digest((work/n).read_bytes())!=digest(b):raise ValueError('Disposable copy failed verification: '+n)
    golden=data[entry['result']];(run/'reference.json').write_bytes(golden)
    # Remove only the disposable result-file target, so a stale golden cannot
    # masquerade as a new result when a script exits without writing anything.
    if entry['output_mode']=='result_file':(work/entry['result']).unlink()
    controls={k:'1' for k in ['OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS','PYTHONUTF8','PYTHONDONTWRITEBYTECODE']};controls['PYTHONHASHSEED']='0'
    env=os.environ.copy();env.update(controls)
    record=dict(checkpoint=entry['checkpoint'],run_id=run_id,status='RUNNING',environment=envinfo,command=['python','-B',entry['script']],cwd='execution',controls=controls,source_sha256=digest(data[entry['script']]),verified_member_count=len(data),reference_sha256=digest(golden),output_mode=entry['output_mode'],started_utc=datetime.datetime.now(datetime.timezone.utc).isoformat())
    dump(run/'RUN_RECORD.json',record);start=time.perf_counter()
    with (run/'stdout.bin').open('wb') as out,(run/'stderr.bin').open('wb') as err:
        proc=subprocess.run([sys.executable,'-B',entry['script']],cwd=work,stdout=out,stderr=err,env=env,check=False)
    output=run/'stdout.bin' if entry['output_mode']=='stdout_json' else work/entry['result']
    actual=output.read_bytes() if output.exists() else b''
    (run/'actual.json').write_bytes(actual)
    parse_error=None;diff=[]
    try:diff=differences(json.loads(golden),json.loads(actual))
    except (ValueError,UnicodeDecodeError) as e:parse_error=str(e)
    after={p.relative_to(work).as_posix():digest(p.read_bytes()) for p in work.rglob('*') if p.is_file()}
    before={n:digest(b) for n,b in data.items()}
    changed=[n for n in sorted(set(before)|set(after)) if before.get(n)!=after.get(n)]
    unexpected=[n for n in changed if n!=entry['result']]
    success=proc.returncode==0 and not diff and parse_error is None and not unexpected
    record.update(status='PASS_EXACT_JSON' if success else 'FAIL',exit_code=proc.returncode,seconds=time.perf_counter()-start,actual_sha256=digest(actual),actual_bytes=len(actual),reference_bytes=len(golden),byte_equal=actual==golden,newline_normalized_equal=actual.replace(b'\r\n',b'\n')==golden.replace(b'\r\n',b'\n'),exact_json_equal=not diff and parse_error is None,differences=diff,json_parse_error=parse_error,changed_execution_files=changed,unexpected_file_changes=unexpected,stdout_sha256=digest((run/'stdout.bin').read_bytes()),stderr_sha256=digest((run/'stderr.bin').read_bytes()))
    dump(run/'RUN_RECORD.json',record);dump(run/'COMPARISON.json',{k:record[k] for k in ['status','byte_equal','newline_normalized_equal','exact_json_equal','differences','json_parse_error','unexpected_file_changes']})
    return record,success
def main():
    ap=argparse.ArgumentParser(description=__doc__);mode=ap.add_mutually_exclusive_group(required=True)
    mode.add_argument('--dry-run',choices=['all']);mode.add_argument('--checkpoint',type=int,choices=range(1,18));ap.add_argument('--run-id',default='run01');args=ap.parse_args()
    config=json.loads(CONFIG.read_text(encoding='utf-8'));data=verify(config);envinfo=environment(config)
    checked=[inspect(e,data) for e in config['checkpoints']]
    if args.dry_run:
        print(json.dumps(dict(status='PASS',verified_archive_sha256=config['archive']['sha256'],verified_members=len(data),environment=envinfo,checkpoints=checked,scope='Static parsing/compilation and input/dependency checks, not scientific execution'),indent=2));return 0
    e=next(e for e in config['checkpoints'] if e['checkpoint']==args.checkpoint)
    record,success=execute(e,data,args.run_id,envinfo)
    verify(config)
    print(json.dumps(record,indent=2));return 0 if success else 1
if __name__=='__main__':
    try:sys.exit(main())
    except (OSError,ValueError,ImportError) as e:
        print(json.dumps(dict(status='FAIL_PRECONDITION',error=str(e))),file=sys.stderr);sys.exit(2)
