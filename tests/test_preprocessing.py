import os
import sys

import pandas as pd

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from preprocessing import check_missing_values, clean_data


def test_check_missing_values():
    data = pd.DataFrame({"a": [1, None], "b": [None, None]})
    result = check_missing_values(data)
    assert result["a"] == 1
    assert result["b"] == 2


def test_clean_data():
    data = pd.DataFrame({"a": [1, None, 3], "b": [4, 5, None]})
    assert len(clean_data(data)) == 1
