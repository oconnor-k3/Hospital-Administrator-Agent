# ---------------------------------------------------------------------------
# Generative AI disclosure: Claude (Anthropic) was used to help draft the code in this project, as well as debugging syntax issues if the code broke.
# ---------------------------------------------------------------------------


import sys, json, statistics
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"src"))
from hospital_cao.agents import QLearningAgent
from hospital_cao.baselines import ALL_BASELINES
from hospital_cao.env import HospitalEnv, load_config

def mean(rows,k): return statistics.mean(float(x[k]) for x in rows)
cfg=load_config(ROOT/"configs/qlearning_overloaded.yaml").with_overrides(objective="risk_weighted")
model=ROOT/"results/models/q_learning_risk_weighted_700.json"
agent=QLearningAgent.load(model,seed=555)
seeds=[500000+i for i in range(50)]
def q_episode(env,seed):
    env.reset(seed=seed); done=False; total=0.0
    while not done:
        _,r,t,tr,_=env.step(agent.act(env,explore=False)); done=bool(t or tr); total+=float(r)
    row=env.summary(); row["return"]=total; return row
qe=HospitalEnv(cfg); qrows=[q_episode(qe,s) for s in seeds]
print("POLICY q_learning",json.dumps({k:mean(qrows,k) for k in ["return","treated","deaths","escalations","mean_wait_hours","mean_queue","doctor_util"]}),flush=True)
for name,cls in ALL_BASELINES.items():
    env=HospitalEnv(cfg); pol=cls(seed=555); rows=[]
    for seed in seeds:
        env.reset(seed=seed); done=False; total=0.0
        while not done:
            _,r,t,tr,_=env.step(pol.act(env)); done=bool(t or tr); total+=float(r)
        row=env.summary(); row["return"]=total; rows.append(row)
    print("POLICY",name,json.dumps({k:mean(rows,k) for k in ["return","treated","deaths","escalations","mean_wait_hours","mean_queue","doctor_util"]}),flush=True)
