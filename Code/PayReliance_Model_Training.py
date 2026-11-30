import pandas as pd
import numpy as np
from pathlib import Path
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
root = Path.cwd()
if not (root/'Datasets').exists(): root = root.parent
out = root/'Results'; out.mkdir(exist_ok=True)
d = pd.read_csv(root/'Datasets/PayReliance_features.csv')
d = d.replace([np.inf,-np.inf],np.nan).dropna()
# Hold out the final six target months; preceding six are validation.
months = sorted(d.target_month.unique()); train=d[d.target_month < months[-12]]; val=d[(d.target_month >= months[-12]) & (d.target_month < months[-6])]; test=d[d.target_month >= months[-6]].copy()
features=['td_pct','td_lag1','td_lag2','td_mean3','td_std3','total_volume_mn','volume_change','bd_pct','month']
models={'Persistence':None,'Linear regression':LinearRegression(),'Random forest':RandomForestRegressor(n_estimators=150,min_samples_leaf=5,random_state=42,n_jobs=2),'Gradient boosting':GradientBoostingRegressor(random_state=42,max_depth=2)}
rows=[]
for name,model in models.items():
    if model is not None: model.fit(train[features],train.target_td_pct)
    for split,part in [('Validation',val),('Test',test)]:
        pred=part.td_pct.to_numpy() if model is None else np.maximum(0,model.predict(part[features]))
        y=part.target_td_pct
        rows.append([name,split,mean_absolute_error(y,pred),mean_squared_error(y,pred)**0.5,r2_score(y,pred)])
        if split=='Test': test[name]=pred
metrics=pd.DataFrame(rows,columns=['Model','Split','MAE','RMSE','R2']); metrics.to_csv(out/'model_metrics.csv',index=False)
test.to_csv(out/'predictions.csv',index=False)
print(metrics.to_string(index=False))
print('Train',len(train),'Validation',len(val),'Test',len(test), 'Target months',months[-12],months[-6],months[-1])
