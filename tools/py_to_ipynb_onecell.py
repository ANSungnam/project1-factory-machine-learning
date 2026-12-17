# ai4i_dl_recall.py → ai4i_dl_recall.ipynb 변환 (전체 코드를 코드 셀 하나에)
import json
from pathlib import Path
root = Path(__file__).resolve().parent.parent
lines = (root / 'ai4i_dl_recall.py').read_text(encoding='utf-8').rstrip('\n').split('\n')
cell = {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [],
        "source": [l + '\n' for l in lines[:-1]] + [lines[-1]]}
nb = {"cells": [cell], "nbformat": 4, "nbformat_minor": 5,
      "metadata": {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
                   "language_info": {"name": "python"}}}
out = root / 'ai4i_dl_recall.ipynb'
out.write_text(json.dumps(nb, ensure_ascii=False, indent=1), encoding='utf-8')
print('cells', len(nb['cells']), 'lines', len(lines))
