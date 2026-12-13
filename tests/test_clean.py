import os
import sys

import pandas as pd

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from clean import score, tidy


def test_tidy_trims_titles_and_dedupes():
    df = pd.DataFrame({"name": [" ada ", "Ada", "bo"], "city": ["Leeds", "Leeds", "York"]})
    out = tidy(df)
    assert list(out["name"]) == ["Ada", "Bo"]


def test_score_is_high_on_training_data():
    assert score() > 0.9
