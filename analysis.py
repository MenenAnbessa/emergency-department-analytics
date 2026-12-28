from pathlib import Path
import pandas as pd, numpy as np, sqlite3, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import make_pipeline
from sklearn.model_selection import train_test_split
from sklearn.metrics import silhouette_score, accuracy_score, precision_score, recall_score, f1_score, roc_auc_score, RocCurveDisplay, confusion_matrix
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from threadpoolctl import threadpool_limits
root=Path(__file__).resolve().parent.parent
p=root/'05_Results'
p.mkdir(parents=True, exist_ok=True)
d=pd.read_csv(root/'01_Data'/'ed_encounters.csv')
assert d.encounter_id.is_unique and not d.isna().any().any()
assert (d.prolonged_stay==(d.length_of_stay_minutes>240)).all()
with sqlite3.connect(p/'ed.sqlite') as con:
 d.to_sql('encounters',con,if_exists='replace',index=False)
 for i,q in enumerate((root/'03_SQL'/'analysis.sql').read_text().split(';')):
  if q.strip(): pd.read_sql_query(q,con).to_csv(p/f'sql_{i+1}.csv',index=False)
features=['waiting_time_minutes','length_of_stay_minutes']
z=StandardScaler().fit_transform(d[features]); scores=[]
with threadpool_limits(limits=2):
 for k in range(2,7):
  m=KMeans(n_clusters=k,n_init=20,random_state=42).fit(z); scores.append((k,silhouette_score(z,m.labels_,sample_size=3000,random_state=42)))
 best=max(scores,key=lambda a:a[1])[0]; d['cluster']=KMeans(n_clusters=best,n_init=20,random_state=42).fit_predict(z)
pd.DataFrame(scores,columns=['k','silhouette']).to_csv(p/'silhouette.csv',index=False)
d.groupby('cluster').agg(encounters=('encounter_id','count'),average_wait=('waiting_time_minutes','mean'),average_los=('length_of_stay_minutes','mean'),prolonged_rate=('prolonged_stay','mean')).to_csv(p/'cluster_summary.csv')
plt.figure();plt.scatter(d[features[0]],d[features[1]],c=d.cluster,s=7,alpha=.35,cmap='viridis');plt.xlabel('Waiting time (minutes)');plt.ylabel('Length of stay (minutes)');plt.title('Retrospective patient-flow clusters');plt.colorbar(label='Cluster');plt.tight_layout();plt.savefig(p/'clusters.png',dpi=160);plt.close()
plt.figure();plt.plot(*zip(*scores),marker='o');plt.xlabel('Number of clusters');plt.ylabel('Silhouette score (sample of 3,000)');plt.tight_layout();plt.savefig(p/'silhouette.png',dpi=160);plt.close()
cols=['arrival_hour','triage_acuity','arrival_mode','day_of_week']; X=d[cols];y=d.prolonged_stay
tr,te=train_test_split(np.arange(len(d)),test_size=.2,stratify=y,random_state=42)
rows=[];pred=d.loc[te,['encounter_id','prolonged_stay']].copy();fig,ax=plt.subplots()
for name,est in [('Logistic regression',LogisticRegression(max_iter=1000)),('Random forest',RandomForestClassifier(n_estimators=200,min_samples_leaf=10,random_state=42,n_jobs=2))]:
 prep=ColumnTransformer([('numeric',StandardScaler(),cols[:2]),('categorical',OneHotEncoder(handle_unknown='ignore'),cols[2:])]); model=make_pipeline(prep,est);model.fit(X.iloc[tr],y.iloc[tr]);prob=model.predict_proba(X.iloc[te])[:,1];hat=(prob>=.5).astype(int);yt=y.iloc[te];tn,fp,fn,tp=confusion_matrix(yt,hat).ravel();rows.append([name,accuracy_score(yt,hat),precision_score(yt,hat),recall_score(yt,hat),f1_score(yt,hat),roc_auc_score(yt,prob),tn,fp,fn,tp]);pred[name+' probability']=prob;RocCurveDisplay.from_predictions(yt,prob,name=name,ax=ax)
ax.plot([0,1],[0,1],'--',color='gray');fig.tight_layout();fig.savefig(p/'roc.png',dpi=160);plt.close(fig)
pd.DataFrame(rows,columns=['model','accuracy','precision','recall','f1','roc_auc','tn','fp','fn','tp']).to_csv(p/'model_metrics.csv',index=False);pred.to_csv(p/'test_predictions.csv',index=False);d.to_csv(p/'clustered_encounters.csv',index=False)
print(pd.DataFrame(rows));print(scores);print(pd.read_csv(p/'cluster_summary.csv'))
