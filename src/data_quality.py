
def run_data_quality_checks(df):
    print("\n=== DATA QUALITY CHECK ===")

    check_dataset_overview(df)
    check_categorical_values(df)
    check_numeric_ranges(df)

def check_dataset_overview(df):
    print("\n--- Dataset overview ---")
    print(f"Rows: {df.shape[0]}")
    print(f"Columns: {df.shape[1]}")

    print("\n--- Missing values ---")

    missing_values = df.isna().sum()
    total_missing = missing_values.sum()

    print(f"Total missing values: {total_missing}")

    if total_missing == 0:
        print("Result: No missing values found.")
    else:
        print("Result: Missing values detected.")
        print(missing_values[missing_values > 0])

    print("\n--- Duplicates ---")

    duplicate_rows = df.duplicated().sum()
    duplicate_players = df["PlayerID"].duplicated().sum()

    print(f"Duplicate rows: {duplicate_rows}")
    print(f"Duplicate PlayerIDs: {duplicate_players}")

    if duplicate_rows == 0 and duplicate_players == 0:
        print("Result: No duplicates found.")
    else:
        print("Result: Duplicates detected.")


def check_categorical_values(df):
    print("\n--- Categorical values ---")

    expected_values = {
        "Gender": {"Male", "Female"},
        "Location": {"USA", "Europe", "Asia", "Other"},
        "GameGenre": {"Action", "Strategy", "Sports", "Simulation", "RPG"},
        "GameDifficulty": {"Easy", "Medium", "Hard"},
        "EngagementLevel": {"Low", "Medium", "High"},
    }

    for column, expected in expected_values.items():
        actual = set(df[column].unique())
        unexpected = actual - expected

        if unexpected:
            print(f"{column}: Unexpected values found: {unexpected}")
        else:
            print(f"{column}: All values are valid.")


def check_numeric_ranges(df):
    print("\n--- Numeric ranges ---")

    expected_ranges = {
        "Age": (15, 49),
        "PlayTimeHours": (0, 24),
        "InGamePurchases": (0, 1),
        "SessionsPerWeek": (0, 19),
        "AvgSessionDurationMinutes": (10, 179),
        "PlayerLevel": (1, 99),
        "AchievementsUnlocked": (0, 49),
    }

    for column, (min_value, max_value) in expected_ranges.items():
        invalid_values = df[
            (df[column] < min_value) |
            (df[column] > max_value)
        ]

        if invalid_values.empty:
            print(
                f"{column}: All values are within "
                f"the expected range ({min_value}-{max_value})."
            )
        else:
            print(
                f"{column}: {len(invalid_values)} "
                f"values are outside the expected range."
            )