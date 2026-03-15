import sys
import os
import pandas as pd
import matplotlib.pyplot as plt

def save_histogram(data, title, xlabel, output_path, bins=50):
    plt.figure(figsize=(8, 5))
    plt.hist(data, bins=bins, edgecolor="black")
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel("Frequency")
    plt.tight_layout()
    plt.savefig(output_path)
    plt.close()

def main(input_csv, output_dir):
    os.makedirs(output_dir, exist_ok=True)

    df = pd.read_csv(input_csv)

    save_histogram(
        df["gc_content"],
        "GC Content Distribution",
        "GC Content (%)",
        os.path.join(output_dir, "gc_content_distribution.png")
    )

    save_histogram(
        df["read_length"],
        "Read Length Distribution",
        "Read Length",
        os.path.join(output_dir, "read_length_distribution.png")
    )

    save_histogram(
        df["mean_quality_score"],
        "Mean Read Quality Score Distribution",
        "Mean Quality Score",
        os.path.join(output_dir, "quality_score_distribution.png")
    )

    summary = {
        "metric": ["gc_content", "read_length", "mean_quality_score"],
        "mean": [
            df["gc_content"].mean(),
            df["read_length"].mean(),
            df["mean_quality_score"].mean()
        ],
        "median": [
            df["gc_content"].median(),
            df["read_length"].median(),
            df["mean_quality_score"].median()
        ]
    }

    summary_df = pd.DataFrame(summary)
    summary_df.to_csv(os.path.join(output_dir, "summary_statistics.csv"), index=False)

    print("\nSummary Statistics:")
    print(summary_df.to_string(index=False))

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python plot_metrics.py metrics.csv output_dir")
        sys.exit(1)

    main(sys.argv[1], sys.argv[2])