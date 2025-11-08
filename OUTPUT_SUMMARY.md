# Federated Learning System - Output Summary

## Complete System Output Structure

```
shared/logs/
├── Raw Logs
│   ├── aggregator_log.csv              # Aggregator decryption times & timestamps
│   ├── aggregator_output.log           # Aggregator server console output
│   ├── client1_cpu_log.csv             # Client 1 resource metrics
│   ├── client2_cpu_log.csv             # Client 2 resource metrics
│   ├── client3_cpu_log.csv             # Client 3 resource metrics
│   ├── client4_cpu_log.csv             # Client 4 resource metrics
│   ├── client1_output.log              # Client 1 console output
│   ├── client2_output.log              # Client 2 console output
│   ├── client3_output.log              # Client 3 console output
│   └── client4_output.log              # Client 4 console output
│
├── Analysis Results
│   ├── aggregator_summary.csv          # Statistical summary per client
│   ├── analyzer_output.log             # Analysis tool output
│   ├── graphics_output.log             # Graphics generation log
│   └── latency_barplot.png             # Quick latency visualization
│
└── graphics/                           # Comprehensive visualizations
    ├── aggregator_decryption_analysis.png    # PQC performance
    ├── client_resource_usage.png             # CPU/RAM usage
    ├── client_latency_analysis.png           # Training times
    ├── client1_detailed_analysis.png         # Client 1 deep dive
    ├── client2_detailed_analysis.png         # Client 2 deep dive
    ├── client3_detailed_analysis.png         # Client 3 deep dive
    ├── client4_detailed_analysis.png         # Client 4 deep dive
    ├── communication_analysis.png            # Network patterns
    └── overall_system_summary.png            # Complete dashboard
```

## Quick Reference

### Raw Data Files

| File | Contents | Use Case |
|------|----------|----------|
| `aggregator_log.csv` | client_id, decrypt_time, cipher_len, timestamp | Crypto performance analysis |
| `client*_cpu_log.csv` | client_id, round, latency, cpu_percent, ram_percent, timestamp | Resource monitoring |
| `aggregator_summary.csv` | Per-client statistics (mean, std, count) | Quick metrics overview |

### Visualization Files

| Graphic | Key Insights | Best For |
|---------|--------------|----------|
| `overall_system_summary.png` | Complete system dashboard | Executive summary |
| `aggregator_decryption_analysis.png` | PQC overhead | Crypto performance |
| `client_resource_usage.png` | CPU/RAM patterns | Resource planning |
| `client_latency_analysis.png` | Training efficiency | Optimization |
| `client[1-4]_detailed_analysis.png` | Individual client deep-dive | Debugging |
| `communication_analysis.png` | Network & crypto patterns | Communication overhead |

## Common Analysis Tasks

### 1. Check Overall System Health
```bash
# View the comprehensive dashboard
xdg-open shared/logs/graphics/overall_system_summary.png
```

### 2. Investigate Performance Issues
```bash
# Check client-specific problems
xdg-open shared/logs/graphics/client1_detailed_analysis.png

# Review resource usage trends
xdg-open shared/logs/graphics/client_resource_usage.png
```

### 3. Analyze Cryptographic Overhead
```bash
# PQC decryption performance
xdg-open shared/logs/graphics/aggregator_decryption_analysis.png

# Communication patterns
xdg-open shared/logs/graphics/communication_analysis.png
```

### 4. Export Results
```bash
# Copy all results to external location
cp -r shared/logs /path/to/backup/experiment_$(date +%Y%m%d_%H%M%S)
```

### 5. Quick Statistics
```bash
# View aggregator summary
cat shared/logs/aggregator_summary.csv

# Count total updates
wc -l shared/logs/aggregator_log.csv

# Check client completion
grep "Round 3" shared/logs/client*_output.log
```

## Data Format Specifications

### aggregator_log.csv
```csv
client_id,decrypt_time,cipher_len,timestamp
client1,0.000107,768,1762586388.1859713
```
- **decrypt_time**: Seconds (float)
- **cipher_len**: Bytes (int) - Always 768 for ML-KEM-512
- **timestamp**: Unix epoch (float)

### client_cpu_log.csv
```csv
client_id,round,latency,cpu_percent,ram_percent,timestamp
client1,1,0.01,36.23,30.97,1762586388.2
```
- **latency**: Training time in seconds (float)
- **cpu_percent**: 0-100 (float)
- **ram_percent**: 0-100 (float)

### aggregator_summary.csv
```csv
client_id,avg_decrypt_time,std_decrypt_time,avg_cipher_len,count
client1,0.000083,0.000021,768.0,3
```
- **count**: Number of updates received

## Regenerating Outputs

### Full Run (All Steps)
```bash
./run_local.sh        # Sequential execution
# OR
./run_parallel.sh     # Parallel execution
```

### Analysis Only (After Experiment)
```bash
source venv/bin/activate
python3 aggregator/analyzer.py
```

### Graphics Only (After Analysis)
```bash
source venv/bin/activate
python3 aggregator/graphics.py
```

## Performance Baselines

### Expected Values (ML-KEM-512)
- **Decryption Time**: 0.05 - 0.3 ms
- **Cipher Size**: 768 bytes (fixed)
- **CPU Usage**: 15 - 40% during training
- **RAM Usage**: 25 - 35%
- **Training Latency**: 0.01 - 0.05 seconds/round

### Warning Signs
- ⚠️ Decryption > 1 ms (crypto bottleneck)
- ⚠️ CPU > 80% sustained (overload)
- ⚠️ RAM increasing per round (memory leak)
- ⚠️ Latency increasing per round (inefficiency)
- ⚠️ Unequal update counts (federation imbalance)

## Troubleshooting

### Missing Outputs?
```bash
# Check if experiment completed
tail shared/logs/aggregator_output.log
tail shared/logs/client1_output.log

# Verify log directory
ls -lh shared/logs/
```

### Graphics Not Generated?
```bash
# Manual regeneration
source venv/bin/activate
python3 aggregator/graphics.py

# Check for errors
cat shared/logs/graphics_output.log
```

### Incomplete Data?
```bash
# Verify all clients sent updates
grep "Sent update" shared/logs/client*.log

# Check aggregator received all updates
wc -l shared/logs/aggregator_log.csv  # Should be 13 (header + 12 updates)
```

## Integration with Research

### For Papers/Presentations
1. Use `overall_system_summary.png` for high-level overview
2. Use `aggregator_decryption_analysis.png` for crypto performance
3. Export raw CSVs for custom statistical analysis
4. Reference all metrics in `aggregator_summary.csv`

### For Further Analysis
```python
import pandas as pd

# Load aggregator data
agg_df = pd.read_csv('shared/logs/aggregator_log.csv')

# Load client data
client1_df = pd.read_csv('shared/logs/client1_cpu_log.csv')

# Custom analysis...
```

---

**System**: Federated Learning with Post-Quantum Cryptography  
**Crypto**: ML-KEM-512 (NIST FIPS 203)  
**Clients**: 4 parallel/sequential  
**Rounds**: 3 per client  
**Total Updates**: 12  
