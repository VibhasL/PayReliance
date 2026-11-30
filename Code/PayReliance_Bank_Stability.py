import pandas as pd
from pathlib import Path
root=Path.cwd()
if not (root/'Datasets').exists(): root=root.parent
d=pd.read_csv(root/'Datasets/PayReliance_cleaned.csv')
s=d.groupby('bank_name_clean').td_pct.agg(['count','mean','std']).reset_index()
s=s[s['count']>=12].copy()
# Descriptive score: equal weights on percentile ranks of mean and variability.
s['stability_score']=100*(1-(s['mean'].rank(pct=True)+s['std'].rank(pct=True))/2)
s=s.sort_values('stability_score',ascending=False)
s.to_csv(root/'Results/bank_stability.csv',index=False)
print(s.head(10).to_string(index=False))
