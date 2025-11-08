# Statistical Tables Documentation

## Overview

The `tables.py` module generates comprehensive statistical tables analyzing all aspects of the federated learning system. All tables are provided in **CSV format**, with **LaTeX** versions available for key tables, and a complete **Markdown report** for easy viewing.

---

## Generated Tables

### Table 1: Aggregator Performance (PQC Decryption)
**File**: `table1_aggregator_performance.csv`  
**LaTeX**: `latex_table1_aggregator.tex`

**Purpose**: Analyze post-quantum cryptographic decryption performance on the aggregator side.

**Columns**:
- `client_id`: Client identifier
- `total_updates`: Number of updates received from this client
- `mean_decrypt_ms`: Average decryption time (milliseconds)
- `std_decrypt_ms`: Standard deviation of decryption time
- `min_decrypt_ms`: Minimum decryption time
- `max_decrypt_ms`: Maximum decryption time
- `median_decrypt_ms`: Median decryption time
- `cv_percent`: Coefficient of variation (%)
- `cipher_len_bytes`: ML-KEM-512 ciphertext size (always 768 bytes)
- `duration_seconds`: Time from first to last update

**Key Insights**:
- Lower mean decrypt time = better crypto performance
- Lower CV% = more consistent performance
- Expected range: 0.05 - 0.5 ms for ML-KEM-512

---

### Table 2: Client Resource Utilization
**File**: `table2_client_resources.csv`  
**LaTeX**: `latex_table2_resources.tex`

**Purpose**: Comprehensive resource usage analysis for each client.

**Columns** (per client):
- CPU metrics: mean, std, min, max (percentage)
- RAM metrics: mean, std, min, max (percentage)
- Latency metrics: mean, std, min, max (seconds)
- `total_rounds`: Number of training rounds completed

**Key Insights**:
- Identify resource-intensive clients
- Detect anomalies (high std dev)
- Resource balancing across federation

---

### Table 3: Per-Round Analysis
**File**: `table3_per_round_analysis.csv`

**Purpose**: Analyze how system performance evolves across training rounds.

**Columns** (per round):
- CPU/RAM/Latency statistics across all clients
- `num_clients`: Number of clients participating in this round

**Key Insights**:
- First round typically slower (initialization)
- Subsequent rounds should stabilize
- Detect performance degradation over time

---

### Table 4: Individual Client Details (4 files)
**Files**: 
- `table4_client1_detailed.csv`
- `table4_client2_detailed.csv`
- `table4_client3_detailed.csv`
- `table4_client4_detailed.csv`

**Purpose**: Round-by-round detailed metrics for each client.

**Columns**:
- `round`: Training round number
- `latency`: Training time for this round
- `cpu_percent`: CPU usage during this round
- `ram_percent`: RAM usage during this round
- `cpu_efficiency`: Latency normalized by CPU (lower = better)
- `ram_efficiency`: Latency normalized by RAM (lower = better)
- `timestamp`: Unix epoch timestamp

**Use Cases**:
- Debugging specific client issues
- Identifying performance bottlenecks
- Temporal analysis of client behavior

---

### Table 5: Communication Overhead
**File**: `table5_communication_overhead.csv`

**Purpose**: Analyze communication patterns and cryptographic overhead.

**Columns**:
- `total_updates`: Number of model updates sent
- `total_data_bytes`: Total encrypted data transferred
- `avg_cipher_len_bytes`: Average ciphertext size (constant for ML-KEM-512)
- `total_training_sec`: Total time spent training
- `avg_training_sec`: Average training time per round
- `total_decrypt_sec`: Total time spent decrypting
- `avg_decrypt_ms`: Average decryption time
- `crypto_overhead_percent`: Crypto time as % of training time

**Includes**: TOTAL row summarizing all clients

**Key Insights**:
- Crypto overhead should be < 5% for efficient system
- Balanced data transfer indicates good federation
- Identify communication bottlenecks

---

### Table 6: Comparative Performance & Rankings
**File**: `table6_comparative_performance.csv`

**Purpose**: Compare and rank clients across all metrics.

**Columns**:
- Average metrics: CPU, RAM, latency, decrypt time
- Efficiency scores: CPU/RAM/Overall (lower = better)
- `throughput_rounds_per_sec`: Processing rate
- Rankings: 1 (best) to 4 (worst) for each metric

**Key Insights**:
- Identify best/worst performing clients
- Efficiency scores combine resource usage and performance
- Use for client selection in federated learning

---

### Table 7: System Summary Statistics
**File**: `table7_system_summary.csv`

**Purpose**: High-level overview of entire system performance.

**Categories**:
1. **Configuration**: Clients, rounds, algorithm details
2. **Performance**: Average CPU/RAM/latency/decrypt metrics
3. **Totals**: Aggregate training/decryption times
4. **Efficiency**: Throughput, data transfer, overhead ratio
5. **Variability**: Standard deviations for all metrics

**Format**: Three columns (Metric, Value, Unit)

**Use Cases**:
- Executive summary
- Quick system health check
- Baseline for comparison across experiments

---

## Additional Outputs

### Markdown Report
**File**: `analysis_report.md`

Complete analysis report with all tables formatted in Markdown for easy reading. Perfect for:
- GitHub documentation
- Quick reviews without opening CSV files
- Integration into larger reports

### LaTeX Tables
**Files**: 
- `latex_table1_aggregator.tex`
- `latex_table2_resources.tex`

Publication-ready LaTeX tables for:
- Academic papers
- Technical reports
- Conference presentations

**Usage in LaTeX**:
```latex
\input{tables/latex_table1_aggregator.tex}
```

---

## Usage Examples

### 1. Quick System Check
```bash
# View overall system summary
cat shared/logs/tables/table7_system_summary.csv

# Check if any client has issues
cat shared/logs/tables/table6_comparative_performance.csv
```

### 2. Performance Analysis
```bash
# Analyze crypto overhead
cat shared/logs/tables/table5_communication_overhead.csv

# Per-round progression
cat shared/logs/tables/table3_per_round_analysis.csv
```

### 3. Research & Publications
```bash
# View formatted report
cat shared/logs/tables/analysis_report.md

# Copy LaTeX tables for paper
cp shared/logs/tables/latex_*.tex /path/to/paper/tables/
```

### 4. Custom Analysis (Python)
```python
import pandas as pd

# Load aggregator performance
agg_perf = pd.read_csv('shared/logs/tables/table1_aggregator_performance.csv')

# Find client with best crypto performance
best_client = agg_perf.loc[agg_perf['mean_decrypt_ms'].idxmin()]
print(f"Best client: {best_client['client_id']}")

# Load resource utilization
resources = pd.read_csv('shared/logs/tables/table2_client_resources.csv')

# Calculate efficiency metric
resources['efficiency'] = resources['mean_latency_sec'] / resources['mean_cpu_percent']
print(resources[['client_id', 'efficiency']].sort_values('efficiency'))
```

### 5. Automated Comparison
```python
import pandas as pd
import glob

# Compare multiple experiments
experiments = glob.glob('experiments/*/shared/logs/tables/table7_system_summary.csv')

for exp in experiments:
    df = pd.read_csv(exp)
    exp_name = exp.split('/')[1]
    
    # Extract key metrics
    avg_cpu = df[df['Metric'] == 'Avg CPU Usage']['Value'].values[0]
    avg_latency = df[df['Metric'] == 'Avg Training Latency']['Value'].values[0]
    
    print(f"{exp_name}: CPU={avg_cpu}%, Latency={avg_latency}s")
```

---

## Table Generation

### Automatic (via run scripts)
```bash
./run_local.sh      # or ./run_parallel.sh
# Tables automatically generated in Step 6
```

### Manual (after experiment)
```bash
source venv/bin/activate
python3 aggregator/tables.py
```

### Regenerate specific tables
Tables are generated programmatically. To customize:
1. Edit `aggregator/tables.py`
2. Modify individual table functions
3. Run: `python3 aggregator/tables.py`

---

## Interpretation Guidelines

### Aggregator Performance (Table 1)
- **Good**: Mean < 0.3 ms, CV < 50%
- **Acceptable**: Mean < 0.5 ms, CV < 80%
- **Issue**: Mean > 1 ms, CV > 100%

### Resource Utilization (Table 2)
- **Balanced**: Similar means across clients (±10%)
- **Efficient**: Low CPU/RAM with low latency
- **Concern**: High std dev (unstable performance)

### Communication Overhead (Table 5)
- **Excellent**: < 2% crypto overhead
- **Good**: 2-5% crypto overhead
- **High**: > 10% crypto overhead (optimization needed)

### Rankings (Table 6)
- **Rank 1**: Best performing client
- **Rank 4**: Needs optimization or more resources
- **Efficiency score**: Lower is better (less resource per unit work)

---

## File Formats

### CSV Format
- Standard comma-separated values
- Headers included
- Floating point: 6 decimal places
- Compatible with Excel, Python pandas, R

### LaTeX Format
- Ready to `\input{}` into documents
- Professional table formatting
- Includes captions and labels
- Uses standard `tabular` environment

### Markdown Format
- GitHub-compatible tables
- Easy to read in text editors
- Preserves formatting for documentation

---

## Troubleshooting

### Missing Tables?
```bash
# Check if tables.py ran
cat shared/logs/tables_output.log

# Manual generation
source venv/bin/activate
python3 aggregator/tables.py
```

### Empty/Incomplete Tables?
```bash
# Verify data exists
ls -lh shared/logs/*.csv

# Check for errors
grep -i error shared/logs/tables_output.log
```

### LaTeX Compilation Issues?
```latex
% Add to preamble if table doesn't compile
\usepackage{booktabs}  % For better table formatting
\usepackage{multirow}  % For multi-row cells
```

---

## Integration with Other Tools

### With Graphics
Tables provide quantitative data; graphics provide visual insights. Use together:
- Table 1 → `aggregator_decryption_analysis.png`
- Table 2 → `client_resource_usage.png`
- Table 5 → `communication_analysis.png`
- Table 7 → `overall_system_summary.png`

### With Raw Logs
Tables are derived from:
- `aggregator_log.csv`
- `client*_cpu_log.csv`

Access raw data for custom analysis when needed.

---

## Best Practices

1. **Always generate after experiment**: Tables summarize logs
2. **Use Markdown report first**: Quick overview before diving into CSVs
3. **LaTeX tables for papers**: Publication-ready formatting
4. **CSV for custom analysis**: Load into Python/R/Excel
5. **Compare across experiments**: Track improvements over time
6. **Archive with experiment**: Keep tables with corresponding logs

---

## Summary

**13 Total Files Generated**:
- 7 Main analysis tables (CSV)
- 4 Individual client tables (CSV)
- 1 Comprehensive report (Markdown)
- 2 Publication tables (LaTeX)

**Coverage**:
- ✅ Aggregator performance
- ✅ Client resource usage
- ✅ Round-by-round analysis
- ✅ Communication overhead
- ✅ Comparative rankings
- ✅ System-wide summary

**Formats**: CSV, LaTeX, Markdown  
**Generated by**: `aggregator/tables.py`  
**Automatically**: Via `run_local.sh` and `run_parallel.sh`

---

**Last Updated**: November 7, 2025  
**System**: Federated Learning with ML-KEM-512 PQC
