import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from family_contract import duration_bounds

def test_guidance_only_relaxes_main_lower_bound():
    cfg = {'family_pipeline': {'main_target_range': [240, 360],
           'short_target_range': None, 'short_max_seconds': 175}}
    assert duration_bounds(cfg, 'MAIN') == [240, 360]
    cfg['family_pipeline']['main_minimum_is_guidance'] = True
    assert duration_bounds(cfg, 'MAIN') == (.04, 360)
    assert duration_bounds(cfg, 'SHORT') == (.04, 175)
