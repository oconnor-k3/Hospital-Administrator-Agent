# ---------------------------------------------------------------------------
# Generative AI disclosure: Claude (Anthropic) was used to help draft the code in this project, as well as debugging syntax issues if the code broke.
# ---------------------------------------------------------------------------
s=$(date +%s)
python scripts/train_q_learning.py --config configs/small_hospital_acuity.yaml --objective risk_weighted --episodes 40000 --eval-episodes 100 --seed 300000 --eval-seed-start 50000 --validation-episodes 100 --eval-interval 2000 --epsilon-decay 0.999875 --state v2 --per-tick-discount --gamma 0.99 --model results/runs/models/q2_small_hospital_acuity_risk_weighted_s1.json --training-log results/runs/logs/q2_small_hospital_acuity_risk_weighted_s1_training.csv --comparison-log results/runs/logs/q2_small_hospital_acuity_risk_weighted_s1_comparison.csv > results/runs/stdout/q2_small_hospital_acuity_risk_weighted_s1.txt 2>&1 && r=done || r=FAILED
echo "$r in $(( ($(date +%s) - s) / 60 )) min: q2_small_hospital_acuity_risk_weighted_s1.json" | tee -a results/runs/timing.txt
