import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os
import glob
import numpy as np

# Set style
sns.set_style("whitegrid")
plt.rcParams['figure.dpi'] = 100

# Support both Docker and local paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOG_DIR = os.getenv("LOG_DIR", os.path.join(BASE_DIR, "shared/logs"))
GRAPHICS_DIR = os.path.join(LOG_DIR, "graphics")

# Create graphics directory
os.makedirs(GRAPHICS_DIR, exist_ok=True)

def load_aggregator_data():
    """Load aggregator log data"""
    agg_log = os.path.join(LOG_DIR, "aggregator_log.csv")
    if os.path.exists(agg_log):
        return pd.read_csv(agg_log)
    return None

def load_client_data(client_id):
    """Load individual client CPU/metrics data"""
    client_log = os.path.join(LOG_DIR, f"{client_id}_cpu_log.csv")
    if os.path.exists(client_log):
        return pd.read_csv(client_log)
    return None

def load_all_client_data():
    """Load all client data"""
    metrics_files = glob.glob(os.path.join(LOG_DIR, "client*_cpu_log.csv"))
    all_data = []
    for f in metrics_files:
        df = pd.read_csv(f)
        all_data.append(df)
    if all_data:
        return pd.concat(all_data, ignore_index=True)
    return None

def plot_aggregator_decryption_times():
    """Plot aggregator decryption times per client"""
    df = load_aggregator_data()
    if df is None:
        print("No aggregator data found")
        return
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))
    
    # Bar plot of average decryption time
    summary = df.groupby("client_id")["decrypt_time"].agg(['mean', 'std']).reset_index()
    ax1.bar(summary["client_id"], summary["mean"] * 1000, 
            yerr=summary["std"] * 1000, capsize=5, color='steelblue', alpha=0.7)
    ax1.set_xlabel("Client ID", fontsize=12)
    ax1.set_ylabel("Decryption Time (ms)", fontsize=12)
    ax1.set_title("Average PQC Decryption Time per Client", fontsize=14, fontweight='bold')
    ax1.grid(axis='y', alpha=0.3)
    
    # Box plot of decryption times
    clients = df['client_id'].unique()
    data_to_plot = [df[df['client_id'] == client]['decrypt_time'].values * 1000 for client in clients]
    bp = ax2.boxplot(data_to_plot, labels=clients, patch_artist=True)
    for patch in bp['boxes']:
        patch.set_facecolor('lightcoral')
        patch.set_alpha(0.7)
    ax2.set_xlabel("Client ID", fontsize=12)
    ax2.set_ylabel("Decryption Time (ms)", fontsize=12)
    ax2.set_title("PQC Decryption Time Distribution", fontsize=14, fontweight='bold')
    ax2.grid(axis='y', alpha=0.3)
    
    plt.tight_layout()
    output_path = os.path.join(GRAPHICS_DIR, "aggregator_decryption_analysis.png")
    plt.savefig(output_path, bbox_inches='tight')
    print(f"✓ Saved: {output_path}")
    plt.close()

def plot_client_resource_usage():
    """Plot CPU and RAM usage for all clients"""
    df = load_all_client_data()
    if df is None:
        print("No client data found")
        return
    
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    
    # CPU usage per client per round
    for client_id in df['client_id'].unique():
        client_df = df[df['client_id'] == client_id]
        axes[0, 0].plot(client_df['round'], client_df['cpu_percent'], 
                       marker='o', label=client_id, linewidth=2)
    axes[0, 0].set_xlabel("Round", fontsize=12)
    axes[0, 0].set_ylabel("CPU Usage (%)", fontsize=12)
    axes[0, 0].set_title("CPU Usage per Round", fontsize=14, fontweight='bold')
    axes[0, 0].legend()
    axes[0, 0].grid(alpha=0.3)
    
    # RAM usage per client per round
    for client_id in df['client_id'].unique():
        client_df = df[df['client_id'] == client_id]
        axes[0, 1].plot(client_df['round'], client_df['ram_percent'], 
                       marker='s', label=client_id, linewidth=2)
    axes[0, 1].set_xlabel("Round", fontsize=12)
    axes[0, 1].set_ylabel("RAM Usage (%)", fontsize=12)
    axes[0, 1].set_title("RAM Usage per Round", fontsize=14, fontweight='bold')
    axes[0, 1].legend()
    axes[0, 1].grid(alpha=0.3)
    
    # Average CPU per client
    cpu_summary = df.groupby('client_id')['cpu_percent'].mean().reset_index()
    axes[1, 0].bar(cpu_summary['client_id'], cpu_summary['cpu_percent'], 
                  color='darkorange', alpha=0.7)
    axes[1, 0].set_xlabel("Client ID", fontsize=12)
    axes[1, 0].set_ylabel("Average CPU (%)", fontsize=12)
    axes[1, 0].set_title("Average CPU Usage per Client", fontsize=14, fontweight='bold')
    axes[1, 0].grid(axis='y', alpha=0.3)
    
    # Average RAM per client
    ram_summary = df.groupby('client_id')['ram_percent'].mean().reset_index()
    axes[1, 1].bar(ram_summary['client_id'], ram_summary['ram_percent'], 
                  color='mediumseagreen', alpha=0.7)
    axes[1, 1].set_xlabel("Client ID", fontsize=12)
    axes[1, 1].set_ylabel("Average RAM (%)", fontsize=12)
    axes[1, 1].set_title("Average RAM Usage per Client", fontsize=14, fontweight='bold')
    axes[1, 1].grid(axis='y', alpha=0.3)
    
    plt.tight_layout()
    output_path = os.path.join(GRAPHICS_DIR, "client_resource_usage.png")
    plt.savefig(output_path, bbox_inches='tight')
    print(f"✓ Saved: {output_path}")
    plt.close()

def plot_client_latency():
    """Plot training latency for each client"""
    df = load_all_client_data()
    if df is None:
        print("No client data found")
        return
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))
    
    # Latency per round for each client
    for client_id in df['client_id'].unique():
        client_df = df[df['client_id'] == client_id]
        ax1.plot(client_df['round'], client_df['latency'], 
                marker='D', label=client_id, linewidth=2)
    ax1.set_xlabel("Round", fontsize=12)
    ax1.set_ylabel("Latency (seconds)", fontsize=12)
    ax1.set_title("Training Latency per Round", fontsize=14, fontweight='bold')
    ax1.legend()
    ax1.grid(alpha=0.3)
    
    # Average latency comparison
    latency_summary = df.groupby('client_id')['latency'].agg(['mean', 'std']).reset_index()
    ax2.bar(latency_summary['client_id'], latency_summary['mean'], 
           yerr=latency_summary['std'], capsize=5, color='mediumpurple', alpha=0.7)
    ax2.set_xlabel("Client ID", fontsize=12)
    ax2.set_ylabel("Average Latency (seconds)", fontsize=12)
    ax2.set_title("Average Training Latency per Client", fontsize=14, fontweight='bold')
    ax2.grid(axis='y', alpha=0.3)
    
    plt.tight_layout()
    output_path = os.path.join(GRAPHICS_DIR, "client_latency_analysis.png")
    plt.savefig(output_path, bbox_inches='tight')
    print(f"✓ Saved: {output_path}")
    plt.close()

def plot_individual_client_details(client_id):
    """Create detailed plot for a specific client"""
    df = load_client_data(client_id)
    if df is None:
        print(f"No data found for {client_id}")
        return
    
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle(f"Detailed Analysis: {client_id.upper()}", fontsize=16, fontweight='bold')
    
    # CPU per round
    axes[0, 0].plot(df['round'], df['cpu_percent'], marker='o', 
                   color='orangered', linewidth=2, markersize=8)
    axes[0, 0].fill_between(df['round'], df['cpu_percent'], alpha=0.3, color='orangered')
    axes[0, 0].set_xlabel("Round", fontsize=11)
    axes[0, 0].set_ylabel("CPU Usage (%)", fontsize=11)
    axes[0, 0].set_title("CPU Usage Progression", fontsize=12, fontweight='bold')
    axes[0, 0].grid(alpha=0.3)
    
    # RAM per round
    axes[0, 1].plot(df['round'], df['ram_percent'], marker='s', 
                   color='dodgerblue', linewidth=2, markersize=8)
    axes[0, 1].fill_between(df['round'], df['ram_percent'], alpha=0.3, color='dodgerblue')
    axes[0, 1].set_xlabel("Round", fontsize=11)
    axes[0, 1].set_ylabel("RAM Usage (%)", fontsize=11)
    axes[0, 1].set_title("RAM Usage Progression", fontsize=12, fontweight='bold')
    axes[0, 1].grid(alpha=0.3)
    
    # Latency per round
    axes[1, 0].bar(df['round'], df['latency'], color='forestgreen', alpha=0.7)
    axes[1, 0].set_xlabel("Round", fontsize=11)
    axes[1, 0].set_ylabel("Latency (seconds)", fontsize=11)
    axes[1, 0].set_title("Training Latency per Round", fontsize=12, fontweight='bold')
    axes[1, 0].grid(axis='y', alpha=0.3)
    
    # Combined metrics normalized
    df_norm = df.copy()
    df_norm['cpu_norm'] = df_norm['cpu_percent'] / df_norm['cpu_percent'].max()
    df_norm['ram_norm'] = df_norm['ram_percent'] / df_norm['ram_percent'].max()
    df_norm['latency_norm'] = df_norm['latency'] / df_norm['latency'].max()
    
    x = df_norm['round']
    width = 0.25
    axes[1, 1].bar(x - width, df_norm['cpu_norm'], width, label='CPU', alpha=0.8)
    axes[1, 1].bar(x, df_norm['ram_norm'], width, label='RAM', alpha=0.8)
    axes[1, 1].bar(x + width, df_norm['latency_norm'], width, label='Latency', alpha=0.8)
    axes[1, 1].set_xlabel("Round", fontsize=11)
    axes[1, 1].set_ylabel("Normalized Value", fontsize=11)
    axes[1, 1].set_title("Normalized Metrics Comparison", fontsize=12, fontweight='bold')
    axes[1, 1].legend()
    axes[1, 1].grid(axis='y', alpha=0.3)
    
    plt.tight_layout()
    output_path = os.path.join(GRAPHICS_DIR, f"{client_id}_detailed_analysis.png")
    plt.savefig(output_path, bbox_inches='tight')
    print(f"✓ Saved: {output_path}")
    plt.close()

def plot_overall_system_summary():
    """Create comprehensive system overview"""
    agg_df = load_aggregator_data()
    client_df = load_all_client_data()
    
    if agg_df is None or client_df is None:
        print("Insufficient data for overall summary")
        return
    
    fig = plt.figure(figsize=(16, 10))
    gs = fig.add_gridspec(3, 3, hspace=0.3, wspace=0.3)
    
    # Title
    fig.suptitle("Federated Learning System - Overall Performance Summary", 
                 fontsize=18, fontweight='bold', y=0.98)
    
    # 1. Total updates timeline
    ax1 = fig.add_subplot(gs[0, :])
    agg_df['timestamp_rel'] = agg_df['timestamp'] - agg_df['timestamp'].min()
    for client_id in agg_df['client_id'].unique():
        client_agg = agg_df[agg_df['client_id'] == client_id]
        ax1.scatter(client_agg['timestamp_rel'], 
                   client_agg['decrypt_time'] * 1000,
                   label=client_id, s=100, alpha=0.7)
    ax1.set_xlabel("Time (seconds)", fontsize=12)
    ax1.set_ylabel("Decryption Time (ms)", fontsize=12)
    ax1.set_title("Update Timeline - PQC Decryption", fontsize=13, fontweight='bold')
    ax1.legend()
    ax1.grid(alpha=0.3)
    
    # 2. Client CPU comparison
    ax2 = fig.add_subplot(gs[1, 0])
    cpu_data = client_df.groupby('client_id')['cpu_percent'].mean().sort_values()
    colors = plt.cm.viridis(np.linspace(0.3, 0.9, len(cpu_data)))
    ax2.barh(cpu_data.index, cpu_data.values, color=colors, alpha=0.8)
    ax2.set_xlabel("Average CPU (%)", fontsize=11)
    ax2.set_title("CPU Usage Comparison", fontsize=12, fontweight='bold')
    ax2.grid(axis='x', alpha=0.3)
    
    # 3. Client RAM comparison
    ax3 = fig.add_subplot(gs[1, 1])
    ram_data = client_df.groupby('client_id')['ram_percent'].mean().sort_values()
    colors = plt.cm.plasma(np.linspace(0.3, 0.9, len(ram_data)))
    ax3.barh(ram_data.index, ram_data.values, color=colors, alpha=0.8)
    ax3.set_xlabel("Average RAM (%)", fontsize=11)
    ax3.set_title("RAM Usage Comparison", fontsize=12, fontweight='bold')
    ax3.grid(axis='x', alpha=0.3)
    
    # 4. Client Latency comparison
    ax4 = fig.add_subplot(gs[1, 2])
    lat_data = client_df.groupby('client_id')['latency'].mean().sort_values()
    colors = plt.cm.coolwarm(np.linspace(0.3, 0.9, len(lat_data)))
    ax4.barh(lat_data.index, lat_data.values, color=colors, alpha=0.8)
    ax4.set_xlabel("Average Latency (s)", fontsize=11)
    ax4.set_title("Training Latency Comparison", fontsize=12, fontweight='bold')
    ax4.grid(axis='x', alpha=0.3)
    
    # 5. Aggregator performance heatmap
    ax5 = fig.add_subplot(gs[2, 0])
    pivot_data = agg_df.pivot_table(values='decrypt_time', 
                                     index='client_id', 
                                     aggfunc='mean')
    sns.heatmap(pivot_data * 1000, annot=True, fmt='.3f', cmap='YlOrRd', 
                ax=ax5, cbar_kws={'label': 'Decryption Time (ms)'})
    ax5.set_title("Aggregator Decryption Heatmap", fontsize=12, fontweight='bold')
    
    # 6. Resource utilization over rounds
    ax6 = fig.add_subplot(gs[2, 1])
    round_cpu = client_df.groupby('round')['cpu_percent'].mean()
    round_ram = client_df.groupby('round')['ram_percent'].mean()
    x_rounds = round_cpu.index
    ax6.plot(x_rounds, round_cpu.values, marker='o', label='CPU', linewidth=2)
    ax6.plot(x_rounds, round_ram.values, marker='s', label='RAM', linewidth=2)
    ax6.set_xlabel("Round", fontsize=11)
    ax6.set_ylabel("Usage (%)", fontsize=11)
    ax6.set_title("System Resources per Round", fontsize=12, fontweight='bold')
    ax6.legend()
    ax6.grid(alpha=0.3)
    
    # 7. Statistics summary table
    ax7 = fig.add_subplot(gs[2, 2])
    ax7.axis('off')
    
    stats_text = [
        ["Metric", "Value"],
        ["Total Clients", f"{client_df['client_id'].nunique()}"],
        ["Total Rounds", f"{client_df['round'].max()}"],
        ["Total Updates", f"{len(agg_df)}"],
        ["Avg CPU Usage", f"{client_df['cpu_percent'].mean():.2f}%"],
        ["Avg RAM Usage", f"{client_df['ram_percent'].mean():.2f}%"],
        ["Avg Decrypt Time", f"{agg_df['decrypt_time'].mean()*1000:.3f} ms"],
        ["Avg Training Time", f"{client_df['latency'].mean():.3f} s"],
        ["Cipher Size", f"{agg_df['cipher_len'].iloc[0]} bytes"],
    ]
    
    table = ax7.table(cellText=stats_text, cellLoc='left', loc='center',
                     colWidths=[0.6, 0.4])
    table.auto_set_font_size(False)
    table.set_fontsize(10)
    table.scale(1, 2)
    
    # Style header row
    for i in range(2):
        table[(0, i)].set_facecolor('#4CAF50')
        table[(0, i)].set_text_props(weight='bold', color='white')
    
    ax7.set_title("System Statistics", fontsize=12, fontweight='bold', pad=20)
    
    output_path = os.path.join(GRAPHICS_DIR, "overall_system_summary.png")
    plt.savefig(output_path, bbox_inches='tight', dpi=150)
    print(f"✓ Saved: {output_path}")
    plt.close()

def plot_communication_analysis():
    """Analyze communication patterns and PQC overhead"""
    agg_df = load_aggregator_data()
    if agg_df is None:
        print("No aggregator data found")
        return
    
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle("Communication & Cryptography Analysis", fontsize=16, fontweight='bold')
    
    # 1. Updates per client
    ax = axes[0, 0]
    update_counts = agg_df['client_id'].value_counts().sort_index()
    ax.bar(update_counts.index, update_counts.values, color='teal', alpha=0.7)
    ax.set_xlabel("Client ID", fontsize=11)
    ax.set_ylabel("Number of Updates", fontsize=11)
    ax.set_title("Updates Sent per Client", fontsize=12, fontweight='bold')
    ax.grid(axis='y', alpha=0.3)
    
    # 2. Decryption time distribution
    ax = axes[0, 1]
    ax.hist(agg_df['decrypt_time'] * 1000, bins=20, color='coral', alpha=0.7, edgecolor='black')
    ax.axvline(agg_df['decrypt_time'].mean() * 1000, color='red', 
              linestyle='--', linewidth=2, label=f'Mean: {agg_df["decrypt_time"].mean()*1000:.3f} ms')
    ax.set_xlabel("Decryption Time (ms)", fontsize=11)
    ax.set_ylabel("Frequency", fontsize=11)
    ax.set_title("PQC Decryption Time Distribution", fontsize=12, fontweight='bold')
    ax.legend()
    ax.grid(alpha=0.3)
    
    # 3. Cumulative updates over time
    ax = axes[1, 0]
    agg_df_sorted = agg_df.sort_values('timestamp')
    agg_df_sorted['cumulative'] = range(1, len(agg_df_sorted) + 1)
    agg_df_sorted['time_rel'] = agg_df_sorted['timestamp'] - agg_df_sorted['timestamp'].min()
    ax.plot(agg_df_sorted['time_rel'], agg_df_sorted['cumulative'], 
           marker='o', linewidth=2, color='darkblue')
    ax.fill_between(agg_df_sorted['time_rel'], agg_df_sorted['cumulative'], alpha=0.3)
    ax.set_xlabel("Time (seconds)", fontsize=11)
    ax.set_ylabel("Cumulative Updates", fontsize=11)
    ax.set_title("Cumulative Updates Timeline", fontsize=12, fontweight='bold')
    ax.grid(alpha=0.3)
    
    # 4. Cipher size consistency
    ax = axes[1, 1]
    cipher_stats = agg_df.groupby('client_id')['cipher_len'].agg(['mean', 'std', 'count'])
    x = range(len(cipher_stats))
    ax.bar(x, cipher_stats['mean'], color='mediumpurple', alpha=0.7)
    ax.set_xticks(x)
    ax.set_xticklabels(cipher_stats.index)
    ax.set_xlabel("Client ID", fontsize=11)
    ax.set_ylabel("Cipher Length (bytes)", fontsize=11)
    ax.set_title("ML-KEM-512 Ciphertext Size", fontsize=12, fontweight='bold')
    ax.grid(axis='y', alpha=0.3)
    
    # Add text annotation
    ax.text(0.5, 0.95, f"Consistent size: {agg_df['cipher_len'].iloc[0]} bytes", 
           transform=ax.transAxes, ha='center', va='top',
           bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))
    
    plt.tight_layout()
    output_path = os.path.join(GRAPHICS_DIR, "communication_analysis.png")
    plt.savefig(output_path, bbox_inches='tight')
    print(f"✓ Saved: {output_path}")
    plt.close()

def generate_all_graphics():
    """Generate all visualization reports"""
    print("\n" + "="*60)
    print("  FEDERATED LEARNING - COMPREHENSIVE GRAPHICS GENERATOR")
    print("="*60 + "\n")
    
    print("Generating graphics...")
    print("-" * 60)
    
    # Aggregator analysis
    print("\n[1/7] Aggregator decryption analysis...")
    plot_aggregator_decryption_times()
    
    # Client resource usage
    print("[2/7] Client resource usage analysis...")
    plot_client_resource_usage()
    
    # Client latency
    print("[3/7] Client latency analysis...")
    plot_client_latency()
    
    # Individual client details
    print("[4/7] Individual client detailed analysis...")
    client_df = load_all_client_data()
    if client_df is not None:
        for client_id in client_df['client_id'].unique():
            plot_individual_client_details(client_id)
    
    # Overall system summary
    print("[5/7] Overall system summary...")
    plot_overall_system_summary()
    
    # Communication analysis
    print("[6/7] Communication & cryptography analysis...")
    plot_communication_analysis()
    
    print("\n" + "="*60)
    print(f"✓ All graphics generated successfully!")
    print(f"✓ Output directory: {GRAPHICS_DIR}")
    print("="*60 + "\n")
    
    # List all generated files
    graphics_files = sorted(glob.glob(os.path.join(GRAPHICS_DIR, "*.png")))
    print("Generated files:")
    for i, f in enumerate(graphics_files, 1):
        print(f"  {i}. {os.path.basename(f)}")
    print()

if __name__ == "__main__":
    generate_all_graphics()
