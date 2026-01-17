import matplotlib.pyplot as plt

def plot_latency(df, output_dir):
    avg_latency = df.groupby("model")["latency"].mean()

    avg_latency.plot(kind="bar")
    plt.ylabel("Average Latency (seconds)")
    plt.title("Model Latency Comparison")
    plt.tight_layout()
    plt.savefig(f"{output_dir}/latency.png")
    plt.close()

def plot_throughput(df, output_dir):
    avg_tps = df.groupby("model")["tokens_per_sec"].mean()

    avg_tps.plot(kind="bar")
    plt.ylabel("Tokens per Second")
    plt.title("Model Throughput Comparison")
    plt.tight_layout()
    plt.savefig(f"{output_dir}/throughput.png")
    plt.close()
