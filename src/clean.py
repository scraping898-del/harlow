"""Clean a customer list and score who is likely to come back."""
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier


def tidy(df):
    out = df.copy()
    out["name"] = out["name"].str.strip().str.title()
    out = out.drop_duplicates(subset=["name", "city"])
    return out.reset_index(drop=True)


def score(rows=150000, seed=7):
    rng = np.random.default_rng(seed)
    visits = rng.integers(0, 30, rows)
    spend = rng.normal(40, 15, rows).clip(0)
    returned = (visits * 2 + spend + rng.normal(0, 10, rows)) > 70
    model = RandomForestClassifier(n_estimators=300, random_state=seed, n_jobs=1)
    model.fit(np.column_stack([visits, spend]), returned)
    return model.score(np.column_stack([visits, spend]), returned)
