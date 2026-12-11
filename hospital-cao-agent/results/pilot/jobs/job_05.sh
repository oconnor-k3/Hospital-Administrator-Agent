# ---------------------------------------------------------------------------
# Generative AI disclosure: Claude (Anthropic) was used to help draft the code in this project, as well as debugging syntax issues if the code broke.
# ---------------------------------------------------------------------------
s=$(date +%s)
python scripts/train_dqn.py --config configs/large_ed_surge_acuity.yaml --objective risk_weighted --episodes 2000 --eval-episodes 100 --seed 200000 --eval-seed-start 50000 --validation-episodes 100 --eval-interval 250 --epsilon-decay 0.997507 --model results/pilot/dqn_large_ed_surge_acuity.pt --training-log results/pilot/dqn_large_ed_surge_acuity_training.csv --comparison-log results/pilot/dqn_large_ed_surge_acuity_comparison.csv > results/pilot/dqn_large_ed_surge_acuity.txt 2>&1 && r=done || r=FAILED
echo "$r in $(( ($(date +%s) - s) / 60 )) min: dqn_large_ed_surge_acuity.pt" | tee -a results/pilot/timing.txt
