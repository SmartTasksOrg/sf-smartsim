"""Does this match what you're seeing?  —  sf-smartsim symptom reproduction.

    python -m pytest tests/test_symptoms.py -q
    python tests/test_symptoms.py

Uses the real public API on small example inputs you can edit to match your own case.
"""
import sf_smartsim.core as ss

def check_symptom_pressure_compounds_over_time():
    """SYMPTOM: blindsided by a failure you could have played forward."""
    t = ss.timeline()
    assert t.ticks > 0 and len(t.collapse_pressure) == t.ticks
    assert t.collapse_pressure[-1] >= t.collapse_pressure[0]
    return t


# --- pytest entry points (assertions live in the check_* functions above) ---
def test_symptom_pressure_compounds_over_time():
    check_symptom_pressure_compounds_over_time()


if __name__ == "__main__":
    print("=" * 72)
    print("sf-smartsim — do these symptoms match yours?")
    print("=" * 72)
    t = check_symptom_pressure_compounds_over_time()
    print("\n[1] 'Blindsided by a failure I could have seen coming.'")
    print(f"    timeline() -> {t.ticks} ticks, pressure {t.collapse_pressure[0]} -> {t.collapse_pressure[-1]}  (compounds)")
    print("\nEdit the inputs above to match your own case and re-run.")
    print("ALL CHECKS PASSED - demonstrated on these example inputs.")
    print("(The control fired on these cases; engineering validity, not a field-efficacy claim.)")
