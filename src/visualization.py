from pathlib import Path

import matplotlib.pyplot as plt

FIGURES_PATH = Path("reports/figures")
FIGURES_PATH.mkdir(parents=True, exist_ok=True)


def run_visualizations(df):
    plot_sessions_by_engagement(df)
    plot_session_duration_by_engagement(df)
    plot_playtime_by_engagement(df)


def plot_sessions_by_engagement(df): 
    engagement_order = ["Low", "Medium", "High"]

    avg_sessions = (
        df.groupby("EngagementLevel")["SessionsPerWeek"]
        .mean()
        .reindex(engagement_order)
    )

    show_bar_plot(
        avg_sessions,
        "Average Sessions per Week by Engagement Level",
        "Engagement Level",
        "Average Sessions per Week",
        "sessions_by_engagement.png"
    )


def plot_session_duration_by_engagement(df):
    engagement_order = ["Low", "Medium", "High"]

    avg_duration = (
        df.groupby("EngagementLevel")["AvgSessionDurationMinutes"]
        .mean()
        .reindex(engagement_order)
    )

    show_bar_plot(
        avg_duration,
        "Average Session Duration by Engagement Level",
        "Engagement Level",
        "Average Session Duration (Minutes)",
        "session_duration_by_engagement.png"
    )


def plot_playtime_by_engagement(df):
    engagement_order = ["Low", "Medium", "High"]

    avg_playtime = (
        df.groupby("EngagementLevel")["PlayTimeHours"]
        .mean()
        .reindex(engagement_order)
    )

    show_bar_plot(
        avg_playtime,
        "Average Play Time by Engagement Level",
        "Engagement Level",
        "Average Play Time (Hours)",
        "playtime_by_engagement.png"
    )


def show_bar_plot(data, title, x_name, y_name, filename):
    colors = ["lightcoral", "lightyellow", "lightblue"]

    plt.figure(figsize=(8, 5))

    bars = plt.bar(
        data.index,
        data.values,
        color=colors
    )

    plt.title(title)
    plt.xlabel(x_name)
    plt.ylabel(y_name)

    for bar in bars:
        height = bar.get_height()

        plt.text(
            bar.get_x() + bar.get_width() / 2,
            height,
            f"{height:.2f}",
            ha="center",
            va="bottom"
        )

    plt.tight_layout()

    plt.savefig(
        FIGURES_PATH / filename,
        dpi=300,
        bbox_inches="tight"
    )

    plt.show()
    plt.close()