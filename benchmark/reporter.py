import pandas as pd
import os
from benchmark.plots import plot_latency, plot_throughput

def save_results(results, output_dir):
    os.makedirs(output_dir, exist_ok=True)

    df = pd.DataFrame(results)
    df.to_csv(os.path.join(output_dir, "results.csv"), index=False)

    print("\nResults saved to outputs/results.csv")

    print("\n===== BENCHMARK SUMMARY =====")
    print(df.groupby("model")[["latency", "tokens_per_sec"]].mean())

    # 📊 Generate plots
    plot_latency(df, output_dir)
    plot_throughput(df, output_dir)

    print("\nPlots saved:")
    print("- outputs/latency.png")
    print("- outputs/throughput.png")
