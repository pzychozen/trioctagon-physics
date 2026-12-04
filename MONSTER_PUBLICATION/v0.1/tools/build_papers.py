"""Typeset public manuscript sources; never run checkpoint experiments."""
from pathlib import Path
import argparse,hashlib,json,os,shutil,subprocess,sys
ROOT=Path(__file__).resolve().parents[1]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
ap=argparse.ArgumentParser();ap.add_argument('--tectonic',default=shutil.which('tectonic'));ap.add_argument('--cache-dir',type=Path,default=ROOT/'build/tectonic-cache');ap.add_argument('--fetch-tex-dependencies',action='store_true');ap.add_argument('papers',nargs='*',default=['I','II','III','IV']);args=ap.parse_args()
if not args.tectonic:raise SystemExit('Install Tectonic or provide --tectonic. See BUILD.md.')
if not set(args.papers)<=set(['I','II','III','IV']):raise SystemExit('Unknown paper')
env=os.environ.copy();env['TECTONIC_CACHE_DIR']=str(args.cache_dir.resolve());env['SOURCE_DATE_EPOCH']='1796342400'
records=[]
for paper in args.papers:
    work=ROOT/'build'/paper;work.mkdir(parents=True,exist_ok=True)
    out=ROOT/'output/pdf'/f'Monster_Paper_{paper}_v0.1.pdf';out.parent.mkdir(parents=True,exist_ok=True)
    cmd=[args.tectonic,'-X','compile']+([] if args.fetch_tex_dependencies else ['--only-cached'])+['--keep-logs','--keep-intermediates','--outdir',str(work),'main.tex']
    proc=subprocess.run(cmd,cwd=ROOT/'papers'/paper,env=env,capture_output=True)
    (work/'console.log').write_bytes(proc.stdout+proc.stderr)
    if proc.returncode:print((proc.stdout+proc.stderr).decode(errors='replace'));raise SystemExit(proc.returncode)
    shutil.copyfile(work/'main.pdf',out)
    inputs={p.relative_to(ROOT).as_posix():sha(p) for folder in ['shared',f'papers/{paper}','figures'] for p in sorted((ROOT/folder).rglob('*')) if p.is_file() and p.suffix in {'.tex','.bib','.pdf'}}
    log=(work/'main.log').read_text(encoding='utf-8',errors='replace')
    warnings=[l for l in log.splitlines() if any(s in l for s in ['Overfull','Underfull','Missing character','undefined','LaTeX Warning','Package hyperref Warning'])]
    rec=dict(paper=paper,pdf=out.relative_to(ROOT).as_posix(),pdf_sha256=sha(out),pdf_bytes=out.stat().st_size,inputs=inputs,tectonic_version=subprocess.check_output([args.tectonic,'--version'],text=True).strip(),tectonic_sha256=sha(Path(args.tectonic)),network_allowed=args.fetch_tex_dependencies,source_date_epoch=env['SOURCE_DATE_EPOCH'],command=['tectonic','-X','compile']+([] if args.fetch_tex_dependencies else ['--only-cached'])+['--keep-logs','--keep-intermediates','--outdir',f'../../build/{paper}','main.tex'],cwd=f'papers/{paper}',checkpoint_executions=0,exit_code=0,warnings=warnings)
    (work/'BUILD_RECEIPT.json').write_text(json.dumps(rec,indent=2)+'\n',encoding='utf-8');records.append(rec)
    print(json.dumps({k:rec[k] for k in ['paper','pdf_bytes','pdf_sha256','exit_code','warnings']}),flush=True)
(ROOT/'build/BUILD_RECEIPTS.json').write_text(json.dumps(records,indent=2)+'\n',encoding='utf-8')
