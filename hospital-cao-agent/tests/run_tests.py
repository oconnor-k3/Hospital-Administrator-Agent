# ---------------------------------------------------------------------------
# Generative AI disclosure: Claude (Anthropic) was used to help draft the code in this project, as well as debugging syntax issues if the code broke.
# ---------------------------------------------------------------------------

"""Minimal runner so tests work without pytest: python tests/run_tests.py"""
import sys, traceback
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import test_env
import test_q_learning

failed = 0
for module in (test_env, test_q_learning):
    for name in sorted(n for n in dir(module) if n.startswith("test_")):
        fn = getattr(module, name)
        try:
            # The standalone runner does not provide pytest's tmp_path fixture.
            if name == "test_save_load_round_trip":
                import tempfile
                from pathlib import Path
                with tempfile.TemporaryDirectory() as tmp:
                    fn(Path(tmp))
            else:
                fn()
            print(f"PASS {name}")
        except Exception:
            failed += 1
            print(f"FAIL {name}")
            traceback.print_exc()
sys.exit(1 if failed else 0)
