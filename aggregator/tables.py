import pandas as pd
import numpy as np
import os
import glob
from datetime import datetime

# Support both Docker and local paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOG_DIR = os.getenv("LOG_DIR", os.path.join(BASE_DIR, "shared/logs"))
TABLES_DIR = os.path.join(LOG_DIR, "tables")

# Create tables directory
os.makedirs(TABLES_DIR, exist_ok=True)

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

def create_aggregator_performance_table():
    """Create detailed aggregator performance table"""
    df = load_aggregator_data()
    if df is None:
        print("No aggregator data found")
        return None
    
    # Per-client statistics
    stats = df.groupby('client_id').agg({
        'decrypt_time': ['count', 'mean', 'std', 'min', 'max', 'median'],
        'cipher_len': 'first',
        'timestamp': ['min', 'max']
    }).reset_index()
    
    # Flatten column names
    stats.columns = ['client_id', 'total_updates', 'mean_decrypt_ms', 'std_decrypt_ms', 
                     'min_decrypt_ms', 'max_decrypt_ms', 'median_decrypt_ms',
                     'cipher_len_bytes', 'first_update_time', 'last_update_time']
    
    # Convert to milliseconds
    for col in ['mean_decrypt_ms', 'std_decrypt_ms', 'min_decrypt_ms', 'max_decrypt_ms', 'median_decrypt_ms']:
        stats[col] = stats[col] * 1000
    
    # Calculate duration
    stats['duration_seconds'] = stats['last_update_time'] - stats['first_update_time']
    
    # Add variance coefficient
    stats['cv_percent'] = (stats['std_decrypt_ms'] / stats['mean_decrypt_ms']) * 100
    
    # Reorder columns
    stats = stats[['client_id', 'total_updates', 'mean_decrypt_ms', 'std_decrypt_ms', 
                   'min_decrypt_ms', 'max_decrypt_ms', 'median_decrypt_ms', 'cv_percent',
                   'cipher_len_bytes', 'duration_seconds']]
    
    # Save to CSV
    output_path = os.path.join(TABLES_DIR, "table1_aggregator_performance.csv")
    stats.to_csv(output_path, index=False, float_format='%.6f')
    print(f"✓ Table 1: {output_path}")
    
    return stats

def create_client_resource_table():
    """Create client resource utilization table"""
    df = load_all_client_data()
    if df is None:
        print("No client data found")
        return None
    
    # Per-client statistics
    stats = df.groupby('client_id').agg({
        'cpu_percent': ['mean', 'std', 'min', 'max'],
        'ram_percent': ['mean', 'std', 'min', 'max'],
        'latency': ['mean', 'std', 'min', 'max'],
        'round': 'count'
    }).reset_index()
    
    # Flatten column names
    stats.columns = ['client_id', 
                     'mean_cpu_percent', 'std_cpu_percent', 'min_cpu_percent', 'max_cpu_percent',
                     'mean_ram_percent', 'std_ram_percent', 'min_ram_percent', 'max_ram_percent',
                     'mean_latency_sec', 'std_latency_sec', 'min_latency_sec', 'max_latency_sec',
                     'total_rounds']
    
    # Save to CSV
    output_path = os.path.join(TABLES_DIR, "table2_client_resources.csv")
    stats.to_csv(output_path, index=False, float_format='%.6f')
    print(f"✓ Table 2: {output_path}")
    
    return stats

def create_per_round_analysis_table():
    """Create per-round analysis across all clients"""
    df = load_all_client_data()
    if df is None:
        print("No client data found")
        return None
    
    # Per-round statistics
    stats = df.groupby('round').agg({
        'cpu_percent': ['mean', 'std', 'min', 'max'],
        'ram_percent': ['mean', 'std', 'min', 'max'],
        'latency': ['mean', 'std', 'min', 'max'],
        'client_id': 'count'
    }).reset_index()
    
    # Flatten column names
    stats.columns = ['round',
                     'mean_cpu_percent', 'std_cpu_percent', 'min_cpu_percent', 'max_cpu_percent',
                     'mean_ram_percent', 'std_ram_percent', 'min_ram_percent', 'max_ram_percent',
                     'mean_latency_sec', 'std_latency_sec', 'min_latency_sec', 'max_latency_sec',
                     'num_clients']
    
    # Save to CSV
    output_path = os.path.join(TABLES_DIR, "table3_per_round_analysis.csv")
    stats.to_csv(output_path, index=False, float_format='%.6f')
    print(f"✓ Table 3: {output_path}")
    
    return stats

def create_individual_client_tables():
    """Create detailed table for each client"""
    df = load_all_client_data()
    if df is None:
        print("No client data found")
        return None
    
    tables = {}
    for client_id in sorted(df['client_id'].unique()):
        client_df = df[df['client_id'] == client_id].copy()
        
        # Add computed columns
        client_df['cpu_efficiency'] = client_df['latency'] / (client_df['cpu_percent'] / 100 + 0.01)
        client_df['ram_efficiency'] = client_df['latency'] / (client_df['ram_percent'] / 100 + 0.01)
        
        # Reorder columns
        client_df = client_df[['client_id', 'round', 'latency', 'cpu_percent', 'ram_percent', 
                               'cpu_efficiency', 'ram_efficiency', 'timestamp']]
        
        # Save to CSV
        output_path = os.path.join(TABLES_DIR, f"table4_{client_id}_detailed.csv")
        client_df.to_csv(output_path, index=False, float_format='%.6f')
        print(f"✓ Table 4.{client_id[-1]}: {output_path}")
        
        tables[client_id] = client_df
    
    return tables

def create_communication_overhead_table():
    """Create communication and cryptographic overhead table"""
    agg_df = load_aggregator_data()
    client_df = load_all_client_data()
    
    if agg_df is None or client_df is None:
        print("Insufficient data for communication analysis")
        return None
    
    # Calculate per-client metrics
    results = []
    
    for client_id in sorted(agg_df['client_id'].unique()):
        agg_client = agg_df[agg_df['client_id'] == client_id]
        client_data = client_df[client_df['client_id'] == client_id]
        
        total_updates = len(agg_client)
        total_decrypt_time = agg_client['decrypt_time'].sum()
        avg_decrypt_time = agg_client['decrypt_time'].mean()
        total_training_time = client_data['latency'].sum()
        avg_training_time = client_data['latency'].mean()
        
        # Calculate overhead percentage
        crypto_overhead_percent = (total_decrypt_time / total_training_time) * 100 if total_training_time > 0 else 0
        
        # Data transferred (cipher_len * num_updates)
        total_data_bytes = agg_client['cipher_len'].iloc[0] * total_updates
        
        results.append({
            'client_id': client_id,
            'total_updates': total_updates,
            'total_data_bytes': total_data_bytes,
            'avg_cipher_len_bytes': agg_client['cipher_len'].iloc[0],
            'total_training_sec': total_training_time,
            'avg_training_sec': avg_training_time,
            'total_decrypt_sec': total_decrypt_time,
            'avg_decrypt_ms': avg_decrypt_time * 1000,
            'crypto_overhead_percent': crypto_overhead_percent
        })
    
    stats = pd.DataFrame(results)
    
    # Add totals row
    totals = {
        'client_id': 'TOTAL',
        'total_updates': stats['total_updates'].sum(),
        'total_data_bytes': stats['total_data_bytes'].sum(),
        'avg_cipher_len_bytes': stats['avg_cipher_len_bytes'].mean(),
        'total_training_sec': stats['total_training_sec'].sum(),
        'avg_training_sec': stats['avg_training_sec'].mean(),
        'total_decrypt_sec': stats['total_decrypt_sec'].sum(),
        'avg_decrypt_ms': stats['avg_decrypt_ms'].mean(),
        'crypto_overhead_percent': stats['crypto_overhead_percent'].mean()
    }
    stats = pd.concat([stats, pd.DataFrame([totals])], ignore_index=True)
    
    # Save to CSV
    output_path = os.path.join(TABLES_DIR, "table5_communication_overhead.csv")
    stats.to_csv(output_path, index=False, float_format='%.6f')
    print(f"✓ Table 5: {output_path}")
    
    return stats

def create_comparative_performance_table():
    """Create comparative performance metrics across all clients"""
    df = load_all_client_data()
    agg_df = load_aggregator_data()
    
    if df is None or agg_df is None:
        print("Insufficient data for comparative analysis")
        return None
    
    results = []
    
    for client_id in sorted(df['client_id'].unique()):
        client_data = df[df['client_id'] == client_id]
        agg_data = agg_df[agg_df['client_id'] == client_id]
        
        # Performance metrics
        avg_cpu = client_data['cpu_percent'].mean()
        avg_ram = client_data['ram_percent'].mean()
        avg_latency = client_data['latency'].mean()
        avg_decrypt = agg_data['decrypt_time'].mean() * 1000
        
        # Efficiency scores (lower is better)
        cpu_efficiency_score = avg_latency * avg_cpu
        ram_efficiency_score = avg_latency * avg_ram
        overall_efficiency = cpu_efficiency_score + ram_efficiency_score
        
        # Throughput (updates per second)
        duration = client_data['timestamp'].max() - client_data['timestamp'].min()
        throughput = len(client_data) / duration if duration > 0 else 0
        
        results.append({
            'client_id': client_id,
            'avg_cpu_percent': avg_cpu,
            'avg_ram_percent': avg_ram,
            'avg_latency_sec': avg_latency,
            'avg_decrypt_ms': avg_decrypt,
            'cpu_efficiency_score': cpu_efficiency_score,
            'ram_efficiency_score': ram_efficiency_score,
            'overall_efficiency_score': overall_efficiency,
            'throughput_rounds_per_sec': throughput
        })
    
    stats = pd.DataFrame(results)
    
    # Add rankings
    stats['cpu_rank'] = stats['avg_cpu_percent'].rank()
    stats['ram_rank'] = stats['avg_ram_percent'].rank()
    stats['latency_rank'] = stats['avg_latency_sec'].rank()
    stats['decrypt_rank'] = stats['avg_decrypt_ms'].rank()
    stats['efficiency_rank'] = stats['overall_efficiency_score'].rank()
    
    # Save to CSV
    output_path = os.path.join(TABLES_DIR, "table6_comparative_performance.csv")
    stats.to_csv(output_path, index=False, float_format='%.6f')
    print(f"✓ Table 6: {output_path}")
    
    return stats

def create_summary_statistics_table():
    """Create overall system summary statistics"""
    agg_df = load_aggregator_data()
    client_df = load_all_client_data()
    
    if agg_df is None or client_df is None:
        print("Insufficient data for summary")
        return None
    
    # Calculate system-wide statistics
    summary = {
        'Metric': [],
        'Value': [],
        'Unit': []
    }
    
    # System configuration
    summary['Metric'].extend([
        'Total Clients',
        'Total Rounds',
        'Total Updates Received',
        'PQC Algorithm',
        'Cipher Size'
    ])
    summary['Value'].extend([
        client_df['client_id'].nunique(),
        client_df['round'].max(),
        len(agg_df),
        'ML-KEM-512',
        agg_df['cipher_len'].iloc[0]
    ])
    summary['Unit'].extend(['count', 'count', 'count', 'algorithm', 'bytes'])
    
    # Performance metrics
    summary['Metric'].extend([
        'Avg CPU Usage',
        'Avg RAM Usage',
        'Avg Training Latency',
        'Avg Decryption Time',
        'Total Training Time',
        'Total Decryption Time'
    ])
    summary['Value'].extend([
        f"{client_df['cpu_percent'].mean():.2f}",
        f"{client_df['ram_percent'].mean():.2f}",
        f"{client_df['latency'].mean():.4f}",
        f"{agg_df['decrypt_time'].mean() * 1000:.4f}",
        f"{client_df['latency'].sum():.4f}",
        f"{agg_df['decrypt_time'].sum():.4f}"
    ])
    summary['Unit'].extend(['%', '%', 'seconds', 'milliseconds', 'seconds', 'seconds'])
    
    # Efficiency metrics
    total_data = agg_df['cipher_len'].iloc[0] * len(agg_df)
    duration = client_df['timestamp'].max() - client_df['timestamp'].min()
    
    summary['Metric'].extend([
        'Total Data Transferred',
        'Experiment Duration',
        'System Throughput',
        'Crypto Overhead Ratio'
    ])
    summary['Value'].extend([
        f"{total_data}",
        f"{duration:.2f}",
        f"{len(agg_df) / duration:.4f}" if duration > 0 else "0",
        f"{(agg_df['decrypt_time'].sum() / client_df['latency'].sum()) * 100:.4f}"
    ])
    summary['Unit'].extend(['bytes', 'seconds', 'updates/sec', '%'])
    
    # Variability metrics
    summary['Metric'].extend([
        'CPU Std Dev',
        'RAM Std Dev',
        'Latency Std Dev',
        'Decrypt Time Std Dev'
    ])
    summary['Value'].extend([
        f"{client_df['cpu_percent'].std():.2f}",
        f"{client_df['ram_percent'].std():.2f}",
        f"{client_df['latency'].std():.4f}",
        f"{agg_df['decrypt_time'].std() * 1000:.4f}"
    ])
    summary['Unit'].extend(['%', '%', 'seconds', 'milliseconds'])
    
    stats = pd.DataFrame(summary)
    
    # Save to CSV
    output_path = os.path.join(TABLES_DIR, "table7_system_summary.csv")
    stats.to_csv(output_path, index=False)
    print(f"✓ Table 7: {output_path}")
    
    return stats

def create_latex_formatted_tables():
    """Generate LaTeX-formatted versions of key tables"""
    
    # Table 1: Aggregator Performance (LaTeX)
    stats = create_aggregator_performance_table()
    if stats is not None:
        latex_path = os.path.join(TABLES_DIR, "latex_table1_aggregator.tex")
        with open(latex_path, 'w') as f:
            f.write("\\begin{table}[htbp]\n")
            f.write("\\centering\n")
            f.write("\\caption{Aggregator PQC Decryption Performance}\n")
            f.write("\\label{tab:aggregator_performance}\n")
            f.write("\\begin{tabular}{lcccccc}\n")
            f.write("\\hline\n")
            f.write("Client & Updates & Mean (ms) & Std (ms) & Min (ms) & Max (ms) & CV (\\%) \\\\\n")
            f.write("\\hline\n")
            for _, row in stats.iterrows():
                f.write(f"{row['client_id']} & {row['total_updates']:.0f} & {row['mean_decrypt_ms']:.3f} & "
                       f"{row['std_decrypt_ms']:.3f} & {row['min_decrypt_ms']:.3f} & "
                       f"{row['max_decrypt_ms']:.3f} & {row['cv_percent']:.2f} \\\\\n")
            f.write("\\hline\n")
            f.write("\\end{tabular}\n")
            f.write("\\end{table}\n")
        print(f"✓ LaTeX Table 1: {latex_path}")
    
    # Table 2: Client Resources (LaTeX)
    stats = pd.read_csv(os.path.join(TABLES_DIR, "table2_client_resources.csv"))
    latex_path = os.path.join(TABLES_DIR, "latex_table2_resources.tex")
    with open(latex_path, 'w') as f:
        f.write("\\begin{table}[htbp]\n")
        f.write("\\centering\n")
        f.write("\\caption{Client Resource Utilization}\n")
        f.write("\\label{tab:client_resources}\n")
        f.write("\\begin{tabular}{lcccc}\n")
        f.write("\\hline\n")
        f.write("Client & Rounds & CPU (\\%) & RAM (\\%) & Latency (s) \\\\\n")
        f.write("\\hline\n")
        for _, row in stats.iterrows():
            f.write(f"{row['client_id']} & {row['total_rounds']:.0f} & "
                   f"{row['mean_cpu_percent']:.2f} $\\pm$ {row['std_cpu_percent']:.2f} & "
                   f"{row['mean_ram_percent']:.2f} $\\pm$ {row['std_ram_percent']:.2f} & "
                   f"{row['mean_latency_sec']:.4f} $\\pm$ {row['std_latency_sec']:.4f} \\\\\n")
        f.write("\\hline\n")
        f.write("\\end{tabular}\n")
        f.write("\\end{table}\n")
    print(f"✓ LaTeX Table 2: {latex_path}")

def create_markdown_report():
    """Generate a comprehensive Markdown report with all tables"""
    report_path = os.path.join(TABLES_DIR, "analysis_report.md")
    
    with open(report_path, 'w') as f:
        f.write("# Federated Learning System - Statistical Analysis Report\n\n")
        f.write(f"**Generated**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        f.write("---\n\n")
        
        # Table 1
        f.write("## Table 1: Aggregator Performance (PQC Decryption)\n\n")
        if os.path.exists(os.path.join(TABLES_DIR, "table1_aggregator_performance.csv")):
            df = pd.read_csv(os.path.join(TABLES_DIR, "table1_aggregator_performance.csv"))
            f.write(df.to_markdown(index=False, floatfmt=".6f"))
            f.write("\n\n")
        
        # Table 2
        f.write("## Table 2: Client Resource Utilization\n\n")
        if os.path.exists(os.path.join(TABLES_DIR, "table2_client_resources.csv")):
            df = pd.read_csv(os.path.join(TABLES_DIR, "table2_client_resources.csv"))
            f.write(df.to_markdown(index=False, floatfmt=".6f"))
            f.write("\n\n")
        
        # Table 3
        f.write("## Table 3: Per-Round Analysis\n\n")
        if os.path.exists(os.path.join(TABLES_DIR, "table3_per_round_analysis.csv")):
            df = pd.read_csv(os.path.join(TABLES_DIR, "table3_per_round_analysis.csv"))
            f.write(df.to_markdown(index=False, floatfmt=".6f"))
            f.write("\n\n")
        
        # Table 5
        f.write("## Table 5: Communication Overhead\n\n")
        if os.path.exists(os.path.join(TABLES_DIR, "table5_communication_overhead.csv")):
            df = pd.read_csv(os.path.join(TABLES_DIR, "table5_communication_overhead.csv"))
            f.write(df.to_markdown(index=False, floatfmt=".6f"))
            f.write("\n\n")
        
        # Table 6
        f.write("## Table 6: Comparative Performance & Rankings\n\n")
        if os.path.exists(os.path.join(TABLES_DIR, "table6_comparative_performance.csv")):
            df = pd.read_csv(os.path.join(TABLES_DIR, "table6_comparative_performance.csv"))
            f.write(df.to_markdown(index=False, floatfmt=".6f"))
            f.write("\n\n")
        
        # Table 7
        f.write("## Table 7: System Summary Statistics\n\n")
        if os.path.exists(os.path.join(TABLES_DIR, "table7_system_summary.csv")):
            df = pd.read_csv(os.path.join(TABLES_DIR, "table7_system_summary.csv"))
            f.write(df.to_markdown(index=False))
            f.write("\n\n")
        
        f.write("---\n\n")
        f.write("**Note**: All tables are also available in CSV format in the `tables/` directory.\n")
        f.write("LaTeX-formatted versions are available for Tables 1 and 2.\n")
    
    print(f"✓ Markdown Report: {report_path}")

def generate_all_tables():
    """Generate all statistical tables"""
    print("\n" + "="*70)
    print("  FEDERATED LEARNING - STATISTICAL TABLES GENERATOR")
    print("="*70 + "\n")
    
    print("Generating tables...")
    print("-" * 70)
    
    # Generate all tables
    print("\n[1/8] Aggregator performance table...")
    create_aggregator_performance_table()
    
    print("[2/8] Client resource utilization table...")
    create_client_resource_table()
    
    print("[3/8] Per-round analysis table...")
    create_per_round_analysis_table()
    
    print("[4/8] Individual client tables...")
    create_individual_client_tables()
    
    print("[5/8] Communication overhead table...")
    create_communication_overhead_table()
    
    print("[6/8] Comparative performance table...")
    create_comparative_performance_table()
    
    print("[7/8] System summary statistics...")
    create_summary_statistics_table()
    
    print("[8/8] LaTeX formatted tables...")
    create_latex_formatted_tables()
    
    print("\n[Bonus] Generating Markdown report...")
    create_markdown_report()
    
    print("\n" + "="*70)
    print(f"✓ All tables generated successfully!")
    print(f"✓ Output directory: {TABLES_DIR}")
    print("="*70 + "\n")
    
    # List all generated files
    table_files = sorted(glob.glob(os.path.join(TABLES_DIR, "*")))
    print("Generated files:")
    for i, f in enumerate(table_files, 1):
        size = os.path.getsize(f)
        print(f"  {i:2d}. {os.path.basename(f):<45} ({size:>6d} bytes)")
    print()

if __name__ == "__main__":
    generate_all_tables()
