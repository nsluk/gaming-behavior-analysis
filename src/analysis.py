import pandas as pd


def run_analysis(df):
    engagement_stats = engagement_analysis(df)
    engagement_by_genre_stats = engagement_by_genre(df)
    purchase_stats = purchase_analysis(df)
    difficulty_stats = engagement_by_difficulty(df) 

    return {
        "engagement": engagement_stats,
        "engagement_by_genre": engagement_by_genre_stats,
        "purchase": purchase_stats,
        "engagement_by_difficulty": difficulty_stats,
    }

def engagement_analysis(df):
    engagement_stats = (
        df.groupby("EngagementLevel")
        .agg(
            Players=("PlayerID", "count"),
            AvgPlayTimeHours=("PlayTimeHours", "mean"),
            AvgSessionsPerWeek=("SessionsPerWeek", "mean"),
            AvgSessionDuration=("AvgSessionDurationMinutes", "mean"),
            AvgPlayerLevel=("PlayerLevel", "mean"),
            AvgAchievements=("AchievementsUnlocked", "mean"),
        )
        .round(2)
    )

    print("\n=== ENGAGEMENT ANALYSIS ===")
    print(engagement_stats)

    return engagement_stats

 
def engagement_by_genre(df):
    engagement_by_genre_stats = (
        pd.crosstab(
            df["GameGenre"],
            df["EngagementLevel"],
            normalize="index"
        )
        .mul(100)
        .round(2)
    )

    print("\n=== ENGAGEMENT BY GENRE ===")
    print(engagement_by_genre_stats)

    return engagement_by_genre_stats

def purchase_analysis(df):
    purchase_stats = (
        pd.crosstab(
            df["EngagementLevel"],
            df["InGamePurchases"],
            normalize="index"
        )
        .mul(100)
        .round(2)
    )

    purchase_stats = purchase_stats.rename(
        columns={
            0: "NoPurchase",
            1: "Purchase"
        }
    )

    print("\n=== PURCHASE BY ENGAGEMENT ===")
    print(purchase_stats)

    return purchase_stats

def engagement_by_difficulty(df):
    difficulty_stats = (
        pd.crosstab(
            df["GameDifficulty"],
            df["EngagementLevel"],
            normalize="index"
        )
        .mul(100)
        .round(2)
    )

    print("\n=== ENGAGEMENT BY DIFFICULTY ===")
    print(difficulty_stats)

    return difficulty_stats