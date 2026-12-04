"""Transcribe a retained exact certificate into a reviewable typeset table."""
from pathlib import Path
import json,functools,operator,hashlib
ROOT=Path(__file__).resolve().parents[1]
src=ROOT/'frozen/checkpoint_17/monster_symmetry_lift_results.json'
rows=json.loads(src.read_text())['section_coherence']['explicit_inconsistency_certificate']
x=functools.reduce(operator.xor,(int(r['coefficient_mask_hex'],16) for r in rows),0)
y=functools.reduce(operator.xor,(r['rhs'] for r in rows),0)
assert len(rows)==34 and x==0 and y==1
tex=[r'\begin{center}\small',r'\begin{longtable}{rrr}',r'\toprule Row index & Coefficient mask (hexadecimal) & Right side\\\midrule\endhead']
tex += [str(r['row_index'])+' & '+r'\texttt{'+r['coefficient_mask_hex']+'} & '+str(r['rhs'])+r'\\' for r in rows]
tex += [r'\midrule XOR & \texttt{0x0} & 1\\\bottomrule',r'\end{longtable}\end{center}']
(ROOT/'shared/phase_obstruction_table.tex').write_text('\n'.join(tex)+'\n',encoding='utf-8')
record=ROOT/'evidence/CERTIFICATE_TRANSCRIPTION.json'
record.parent.mkdir(parents=True,exist_ok=True)
record.write_text(json.dumps(dict(source=src.relative_to(ROOT).as_posix(),source_sha256=hashlib.sha256(src.read_bytes()).hexdigest(),source_key='section_coherence.explicit_inconsistency_certificate',rows=len(rows),coefficient_xor=x,rhs_xor=y,scope='Transcription integrity check on accepted data; not a rerun of CP09 or new research.'),indent=2),encoding='utf-8')
print('Transcribed 34 certificate rows; XOR 0 = 1.')
