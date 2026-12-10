import json
from validate import ROOT,compute_stats
(ROOT/'data/stats.json').write_text(json.dumps(compute_stats(),ensure_ascii=False,indent=2)+'\n')
print('stats.jsonを更新しました')
