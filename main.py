"""Home-recipe hand-in — write the blend notes to /output/entry.txt."""
from pathlib import Path

RECIPE = """BR540-inspired home blend (original, from public notes; 10 ml, ~15%)
Buy aroma materials from a perfumery supplier (e.g. Perfumer's Apprentice/Pell Wall); use 10% dilutions in DPG where shown.
Concentrate, ml: ambroxan 10% (ambergris-like) 0.45; amberwood accord 0.35; ethyl maltol 10% (sugar-cane sweetness) 0.25; Hedione 0.15; jasmine absolute 10% 0.08; fir balsam absolute 10% 0.07; saffron absolute/tincture 10% 0.05; cedarwood 0.05; oakmoss absolute 10% 0.03; DPG 0.02 (=1.50).
Mix base first (ambroxan, amberwood, oakmoss, cedar, fir), then ethyl maltol/Hedione, jasmine/saffron last; rest 48h. Add 8.5 ml perfumer's alcohol, shake, macerate 3-4 weeks cool/dark, shaking weekly; test on blotter at weeks 1 and 3 - it should turn airy amber-sweet, not syrupy. Optional chill + coffee-filter.
Wear 1-2 sprays on pulse points (patch-test; follow each supplier's IFRA/skin limit, esp. oakmoss). Store upright, cool and dark; use within a year."""

target_dir = Path("/output")
target_dir.mkdir(parents=True, exist_ok=True)
(target_dir / "entry.txt").write_text(RECIPE, encoding="utf-8", newline="")
