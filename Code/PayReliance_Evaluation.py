import pandas as pd
from pathlib import Path
import matplotlib.pyplot as plt
root=Path.cwd()
if not (root/'Results').exists(): root=root.parent
m=pd.read_csv(root/'Results/model_metrics.csv'); t=m[m.Split=='Test']; print(t.to_string(index=False))
t.plot.bar(x='Model',y=['MAE','RMSE'],rot=15); plt.ylabel('Percentage points'); plt.tight_layout(); plt.savefig(root/'Graphs/model_comparison.png',dpi=160); plt.close()
p=pd.read_csv(root/'Results/predictions.csv'); best=t.sort_values('MAE').iloc[0].Model
p['absolute_error']=(p.target_td_pct-p[best]).abs(); p.groupby('bank_name_clean').absolute_error.agg(['mean','count']).sort_values('mean',ascending=False).to_csv(root/'Results/bank_errors.csv')
print('Lowest test MAE:',best)
