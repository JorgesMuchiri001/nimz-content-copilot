import os
import pandas as pd
from pathlib import Path


def load_csv_context(data_dir: str = "data") -> str:
    """Simple lightweight context loader for Colab/testing."""
    parts = []
    for csv_file in Path(data_dir).glob("*.csv"):
        try:
            df = pd.read_csv(csv_file)
            parts.append(f"DATASET: {csv_file.name}\n{df.head(20).to_string(index=False)}")
        except Exception as exc:
            parts.append(f"Could not load {csv_file.name}: {exc}")
    return "\n\n".join(parts)


def save_concept_note(results: dict, output_dir: str = "outputs") -> str:
    Path(output_dir).mkdir(exist_ok=True)
    path = Path(output_dir) / "nimz_content_concept_note.txt"
    with open(path, "w", encoding="utf-8") as f:
        for section, value in results.items():
            f.write("\n" + "=" * 70 + "\n")
            f.write(section.upper() + "\n")
            f.write("=" * 70 + "\n")
            f.write(str(value) + "\n")
    return str(path)
