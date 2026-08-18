import pandas as pd

from download_data import get_dataset
from data_quality import run_data_quality_checks
from analysis import run_analysis
from visualization import run_visualizations


data_path = get_dataset()

df = pd.read_csv(data_path)

run_data_quality_checks(df)
analysis_results = run_analysis(df)

run_visualizations(df)

