# ---------------------------------------------------------------------------
# Generative AI disclosure: Claude (Anthropic) was used to help draft the code in this project, as well as debugging syntax issues if the code broke.
# ---------------------------------------------------------------------------


import sys,json,statistics
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"src"))
from hospital_cao.agents import QLearningAgent
from hospital_cao.baselines import ALL_BASELINES
from hospital_cao.env import HospitalEnv,load_config
cfg=load_config(ROOT/"configs/tiny.yaml").with_overrides(objective="risk_weighted")
agent=QLearningAgent.load(ROOT/"results/models/q_learning_tiny_robust_validation.json",seed=42)
seeds=[800000+i for i in range(100)]
def avg(rs,k): return statistics.mean(float(x[k]) for x in rs)
def run(env,pol,seed,is_q=False):
 env.reset(seed=seed);done=False;total=0.
 while not done:
  action=pol.act(env,explore=False) if is_q else pol.act(env)
  _,r,t,tr,_=env.step(action);done=bool(t or tr);total+=float(r)
 row=env.summary();row["return"]=total;return row
env=HospitalEnv(cfg);qrows=[run(env,agent,s,True) for s in seeds]
print("POLICY q_learning",json.dumps({k:avg(qrows,k) for k in ["return","treated","deaths","escalations","mean_wait_hours","mean_queue"]}),flush=True)
for name,cls in ALL_BASELINES.items():
 e=HospitalEnv(cfg);pol=cls(seed=42);rows=[run(e,pol,s,False) for s in seeds]
 print("POLICY",name,json.dumps({k:avg(rows,k) for k in ["return","treated","deaths","escalations","mean_wait_hours","mean_queue"]}),flush=True)
