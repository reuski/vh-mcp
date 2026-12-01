"""Forecast the next observation in a tiny synthetic time series."""

import json
from pathlib import Path
from statistics import mean

if __name__ == "__main__":
    observations = [8, 10, 12, 15, 18]
    result = json.dumps({"forecast": mean(observations[-3:])})
    print(result)
    outputs = Path("/valohai/outputs")
    if outputs.is_dir():
        (outputs / "forecast.json").write_text(result + "\n", encoding="utf-8")
