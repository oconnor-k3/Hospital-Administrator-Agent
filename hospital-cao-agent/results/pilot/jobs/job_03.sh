# ---------------------------------------------------------------------------
# Generative AI disclosure: Claude (Anthropic) was used to help draft the code in this project, as well as debugging syntax issues if the code broke.
# ---------------------------------------------------------------------------
s=$(date +%s)
python scripts/train_q_learning.py --config configs/large_ed_surge_acuity.yaml --objective risk_weighted --episodes 20000 --eval-episodes 100 --seed 300000 --eval-seed-start 50000 --validation-episodes 100 --eval-interval 1000 --epsilon-decay 0.99975 --model results/pilot/q_large_ed_surge_acuity.json --training-log results/pilot/q_large_ed_surge_acuity_training.csv --comparison-log results/pilot/q_large_ed_surge_acuity_comparison.csv > results/pilot/q_large_ed_surge_acuity.txt 2>&1 && r=done || r=FAILED
echo "$r in $(( ($(date +%s) - s) / 60 )) min: q_large_ed_surge_acuity.json" | tee -a results/pilot/timing.txt
