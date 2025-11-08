import pandas as pd
import matplotlib.pyplot as plt
import os, glob

# Support both Docker and local paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOG_DIR = os.getenv("LOG_DIR", os.path.join(BASE_DIR, "shared/logs"))
LOG_FILE = os.path.join(LOG_DIR, "aggregator_log.csv")
OUTPUT_SUMMARY = os.path.join(LOG_DIR, "aggregator_summary.csv")

def analyze_logs():
    if not os.path.exists(LOG_FILE):
        print("No log file found.")
        return

    df = pd.read_csv(LOG_FILE)
    print("=== Raw log preview ===")
    print(df.head())

    # Summary statistics
    summary = df.groupby("client_id").agg(
        avg_decrypt_time=("decrypt_time", "mean"),
        std_decrypt_time=("decrypt_time", "std"),
        avg_cipher_len=("cipher_len", "mean"),
        count=("client_id", "count"),
    ).reset_index()

    print("\n=== Summary per client ===")
    print(summary)
    summary.to_csv(OUTPUT_SUMMARY, index=False)
    print(f"\nSaved summary -> {OUTPUT_SUMMARY}")

    # Visualization
    plt.figure(figsize=(7, 4))
    plt.bar(summary["client_id"], summary["avg_decrypt_time"], color="gray")
    plt.xlabel("Client ID")
    plt.ylabel("Avg Decrypt Time (s)")
    plt.title("Aggregator PQC Decryption Latency per Client")
    plt.tight_layout()
    plot_path = os.path.join(LOG_DIR, "latency_barplot.png")
    plt.savefig(plot_path)
    print(f"Plot saved to {plot_path}")

    # Analyze client CPU/energy logs
    metrics_files = glob.glob(os.path.join(LOG_DIR, "client*_cpu_log.csv"))
    for f in metrics_files:
        dfm = pd.read_csv(f)
        avg_cpu = dfm["cpu_percent"].mean()
        avg_ram = dfm["ram_percent"].mean()
        avg_latency = dfm["latency"].mean()
        print(f"{f}: Avg CPU={avg_cpu:.2f}%, Avg RAM={avg_ram:.2f}%, Avg Latency={avg_latency:.2f}s")

if __name__ == "__main__":
    analyze_logs()
