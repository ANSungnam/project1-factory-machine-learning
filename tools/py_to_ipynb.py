# ai4i_dl_recall.py → ai4i_dl_recall.ipynb 변환 (단계별 셀로 나눔)
import json, sys
from pathlib import Path
root = Path(__file__).resolve().parent.parent
src = (root / 'ai4i_dl_recall.py').read_text(encoding='utf-8').split('\n')
first_import = next(i for i, l in enumerate(src) if l.startswith('from ') or l.startswith('import '))
header = [l[2:] if l.startswith('# ') else l.lstrip('#') for l in src[1:first_import] if l.strip()]
cells = [{"cell_type": "markdown", "metadata": {},
          "source": ["# " + header[0] + "\n", "\n", "```\n"] + [h + '\n' for h in header[1:]] + ["```"]}]
body, chunks, cur = src[first_import:], [], []
for i, l in enumerate(body):
    starts_block = l.startswith('# ──') and (i == 0 or not body[i - 1].startswith('#'))
    starts_misc = l.startswith(('# 결론:', '# Keras 내장 평가', '# 학습 곡선'))
    if (starts_block or starts_misc) and any(x.strip() for x in cur):
        chunks.append(cur); cur = []
    cur.append(l)
chunks.append(cur)
for c in chunks:
    while c and not c[-1].strip(): c.pop()
    while c and not c[0].strip(): c.pop(0)
    if c:
        cells.append({"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [],
                      "source": [l + '\n' for l in c[:-1]] + [c[-1]]})
nb = {"cells": cells, "nbformat": 4, "nbformat_minor": 5,
      "metadata": {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
                   "language_info": {"name": "python"}}}
out = root / 'ai4i_dl_recall.ipynb'
out.write_text(json.dumps(nb, ensure_ascii=False, indent=1), encoding='utf-8')
print('만듦:', out, '/ 셀', len(cells), '개')
