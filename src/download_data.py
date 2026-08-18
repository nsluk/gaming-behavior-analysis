from pathlib import Path
import kagglehub
import shutil


DATA_PATH = Path("data/raw/online_gaming_behavior_insights.csv")


def get_dataset():
    if DATA_PATH.exists():
        return DATA_PATH

    print("Dataset not found. Downloading from Kaggle...")

    kaggle_path = kagglehub.dataset_download(
        "wasiqaliyasir/online-gaming-behavior-insight"
    )

    source_file = Path(kaggle_path) / "online_gaming_behavior_insights.csv"

    DATA_PATH.parent.mkdir(parents=True, exist_ok=True)

    shutil.copy2(source_file, DATA_PATH)

    return DATA_PATH