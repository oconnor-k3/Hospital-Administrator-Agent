# ---------------------------------------------------------------------------
# Generative AI disclosure: Claude (Anthropic) was used to help draft the code in this project, as well as debugging syntax issues if the code broke.
# ---------------------------------------------------------------------------
s=$(date +%s)
python scripts/train_q_learning.py --config configs/tiny.yaml --objective risk_weighted --episodes 50000 --eval-episodes 100 --seed 300000 --eval-seed-start 50000 --validation-episodes 100 --eval-interval 2500 --epsilon-decay 0.9999 --model results/pilot/q_tiny.json --training-log results/pilot/q_tiny_training.csv --comparison-log results/pilot/q_tiny_comparison.csv > results/pilot/q_tiny.txt 2>&1 && r=done || r=FAILED
echo "$r in $(( ($(date +%s) - s) / 60 )) min: q_tiny.json" | tee -a results/pilot/timing.txt
