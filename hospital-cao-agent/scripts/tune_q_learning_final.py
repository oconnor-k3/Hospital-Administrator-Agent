# ---------------------------------------------------------------------------
# Generative AI disclosure: Claude (Anthropic) was used to help draft the code in this project, as well as debugging syntax issues if the code broke.
# ---------------------------------------------------------------------------


import sys, copy, statistics, json, argparse
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"src"))
from hospital_cao.agents import QLearningAgent
from hospital_cao.baselines import ALL_BASELINES
from hospital_cao.env import HospitalEnv, load_config

def episode(env, agent, seed, train):
    env.reset(seed=seed); done=False; total=0.0
    while not done:
        state=agent.state(env)
        action=agent.act(env, explore=train)
        _, reward, term, trunc, info=env.step(action)
        done=bool(term or trunc); total += float(reward)
        if train:
            agent.update(state, action, reward, agent.state(env), info["action_mask"], done)
    if train: agent.end_episode()
    row=env.summary(); row["return"]=total
    return row

def mean(rows,key): return statistics.mean(float(r[key]) for r in rows)

def main():
    import argparse
    p=argparse.ArgumentParser()
    p.add_argument("--episodes",type=int,default=1000)
    p.add_argument("--seed",type=int,default=10300)
    p.add_argument("--alpha",type=float,default=.10)
    p.add_argument("--gamma",type=float,default=.99)
    p.add_argument("--decay",type=float,default=.985)
    p.add_argument("--val-n",type=int,default=20)
    p.add_argument("--test-n",type=int,default=100)
    p.add_argument("--interval",type=int,default=200)
    p.add_argument("--model",default="results/models/q_learning_tuned_final.json")
    p.add_argument("--objective",choices=("risk_weighted","throughput","fairness"),default="risk_weighted")
    a=p.parse_args()
    cfg=load_config(ROOT/"configs/qlearning_overloaded.yaml").with_overrides(objective=a.objective)
    train_env=HospitalEnv(cfg)
    agent=QLearningAgent(train_env.n_actions,alpha=a.alpha,gamma=a.gamma,epsilon=1.0,
       epsilon_min=.05,epsilon_decay=a.decay,max_count=2,seed=a.seed)
    val_seeds=[a.seed+70000+i for i in range(a.val_n)]
    test_seeds=[a.seed+80000+i for i in range(a.test_n)]
    best=-1e99; best_ep=0; best_table=None
    for ep in range(a.episodes):
        episode(train_env,agent,a.seed+ep,True)
        if (ep+1)%a.interval==0 or ep+1==a.episodes:
            ve=HospitalEnv(cfg)
            vals=[episode(ve,agent,s,False) for s in val_seeds]
            score=mean(vals,"return")
            print("VALIDATION",ep+1,round(score,3),"epsilon",round(agent.epsilon,4),"states",len(agent.q_table),flush=True)
            if score>best:
                best=score; best_ep=ep+1; best_table=copy.deepcopy(agent.q_table)
    agent.q_table=best_table
    model=ROOT/a.model
    agent.save(model)
    print("SELECTED",best_ep,round(best,3),"states",len(agent.q_table),"model",model,flush=True)
    te=HospitalEnv(cfg)
    qrows=[episode(te,agent,s,False) for s in test_seeds]
    print("POLICY q_learning",json.dumps({k:mean(qrows,k) for k in ["return","treated","deaths","escalations","mean_wait_hours","mean_queue","doctor_util"]}),flush=True)
    for name,cls in ALL_BASELINES.items():
        env=HospitalEnv(cfg); policy=cls(seed=a.seed); rows=[]
        for sd in test_seeds:
            env.reset(seed=sd); done=False; total=0.0
            while not done:
                _,r,t,tr,_=env.step(policy.act(env)); done=bool(t or tr); total+=float(r)
            row=env.summary(); row["return"]=total; rows.append(row)
        print("POLICY",name,json.dumps({k:mean(rows,k) for k in ["return","treated","deaths","escalations","mean_wait_hours","mean_queue","doctor_util"]}),flush=True)
if __name__=="__main__": main()
