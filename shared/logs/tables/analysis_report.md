# Federated Learning System - Statistical Analysis Report

**Generated**: 2025-11-07 23:40:52

---

## Table 1: Aggregator Performance (PQC Decryption)

| client_id   |   total_updates |   mean_decrypt_ms |   std_decrypt_ms |   min_decrypt_ms |   max_decrypt_ms |   median_decrypt_ms |   cv_percent |   cipher_len_bytes |   duration_seconds |
|:------------|----------------:|------------------:|-----------------:|-----------------:|-----------------:|--------------------:|-------------:|-------------------:|-------------------:|
| client1     |               3 |          0.133276 |         0.059758 |         0.065804 |         0.179529 |            0.154495 |    44.838134 |                768 |           1.020618 |
| client2     |               3 |          0.080427 |         0.014308 |         0.066280 |         0.094891 |            0.080109 |    17.789855 |                768 |           1.032279 |
| client3     |               3 |          0.171105 |         0.158635 |         0.063896 |         0.353336 |            0.096083 |    92.712236 |                768 |           1.049005 |
| client4     |               3 |          0.078917 |         0.010149 |         0.067949 |         0.087976 |            0.080824 |    12.860300 |                768 |           1.016424 |

## Table 2: Client Resource Utilization

| client_id   |   mean_cpu_percent |   std_cpu_percent |   min_cpu_percent |   max_cpu_percent |   mean_ram_percent |   std_ram_percent |   min_ram_percent |   max_ram_percent |   mean_latency_sec |   std_latency_sec |   min_latency_sec |   max_latency_sec |   total_rounds |
|:------------|-------------------:|------------------:|------------------:|------------------:|-------------------:|------------------:|------------------:|------------------:|-------------------:|------------------:|------------------:|------------------:|---------------:|
| client1     |           7.766667 |          1.274101 |          6.300000 |          8.600000 |          31.200000 |          0.000000 |         31.200000 |         31.200000 |           0.008622 |          0.002278 |          0.006563 |          0.011070 |              3 |
| client2     |          13.366667 |          0.057735 |         13.300000 |         13.400000 |          31.333333 |          0.115470 |         31.200000 |         31.400000 |           0.012197 |          0.008021 |          0.006438 |          0.021359 |              3 |
| client3     |          12.400000 |          0.519615 |         11.800000 |         12.700000 |          31.200000 |          0.000000 |         31.200000 |         31.200000 |           0.017623 |          0.009918 |          0.006434 |          0.025332 |              3 |
| client4     |           7.833333 |          0.461880 |          7.300000 |          8.100000 |          31.200000 |          0.000000 |         31.200000 |         31.200000 |           0.007057 |          0.002101 |          0.005297 |          0.009383 |              3 |

## Table 3: Per-Round Analysis

|    round |   mean_cpu_percent |   std_cpu_percent |   min_cpu_percent |   max_cpu_percent |   mean_ram_percent |   std_ram_percent |   min_ram_percent |   max_ram_percent |   mean_latency_sec |   std_latency_sec |   min_latency_sec |   max_latency_sec |   num_clients |
|---------:|-------------------:|------------------:|------------------:|------------------:|-------------------:|------------------:|------------------:|------------------:|-------------------:|------------------:|------------------:|------------------:|--------------:|
| 1.000000 |          10.100000 |          3.437053 |          6.300000 |         13.300000 |          31.250000 |          0.100000 |         31.200000 |         31.400000 |           0.006481 |          0.000060 |          0.006434 |          0.006563 |      4.000000 |
| 2.000000 |          10.475000 |          2.547384 |          8.100000 |         13.400000 |          31.250000 |          0.100000 |         31.200000 |         31.400000 |           0.012935 |          0.008278 |          0.008234 |          0.025332 |      4.000000 |
| 3.000000 |          10.450000 |          3.049044 |          7.300000 |         13.400000 |          31.200000 |          0.000000 |         31.200000 |         31.200000 |           0.014707 |          0.007894 |          0.005297 |          0.021359 |      4.000000 |

## Table 5: Communication Overhead

| client_id   |   total_updates |   total_data_bytes |   avg_cipher_len_bytes |   total_training_sec |   avg_training_sec |   total_decrypt_sec |   avg_decrypt_ms |   crypto_overhead_percent |
|:------------|----------------:|-------------------:|-----------------------:|---------------------:|-------------------:|--------------------:|-----------------:|--------------------------:|
| client1     |               3 |               2304 |             768.000000 |             0.025867 |           0.008622 |            0.000400 |         0.133276 |                  1.545736 |
| client2     |               3 |               2304 |             768.000000 |             0.036591 |           0.012197 |            0.000241 |         0.080427 |                  0.659395 |
| client3     |               3 |               2304 |             768.000000 |             0.052869 |           0.017623 |            0.000513 |         0.171105 |                  0.970918 |
| client4     |               3 |               2304 |             768.000000 |             0.021170 |           0.007057 |            0.000237 |         0.078917 |                  1.118344 |
| TOTAL       |              12 |               9216 |             768.000000 |             0.136496 |           0.011375 |            0.001391 |         0.115931 |                  1.073598 |

## Table 6: Comparative Performance & Rankings

| client_id   |   avg_cpu_percent |   avg_ram_percent |   avg_latency_sec |   avg_decrypt_ms |   cpu_efficiency_score |   ram_efficiency_score |   overall_efficiency_score |   throughput_rounds_per_sec |   cpu_rank |   ram_rank |   latency_rank |   decrypt_rank |   efficiency_rank |
|:------------|------------------:|------------------:|------------------:|-----------------:|-----------------------:|-----------------------:|---------------------------:|----------------------------:|-----------:|-----------:|---------------:|---------------:|------------------:|
| client1     |          7.766667 |         31.200000 |          0.008622 |         0.133276 |               0.066966 |               0.269012 |                   0.335977 |                    2.937663 |   1.000000 |   2.000000 |       2.000000 |       3.000000 |          2.000000 |
| client2     |         13.366667 |         31.333333 |          0.012197 |         0.080427 |               0.163033 |               0.382173 |                   0.545207 |                    2.905923 |   4.000000 |   4.000000 |       3.000000 |       2.000000 |          3.000000 |
| client3     |         12.400000 |         31.200000 |          0.017623 |         0.171105 |               0.218526 |               0.549838 |                   0.768364 |                    2.860090 |   3.000000 |   2.000000 |       4.000000 |       4.000000 |          4.000000 |
| client4     |          7.833333 |         31.200000 |          0.007057 |         0.078917 |               0.055276 |               0.220164 |                   0.275441 |                    2.953254 |   2.000000 |   2.000000 |       1.000000 |       1.000000 |          1.000000 |

## Table 7: System Summary Statistics

| Metric                 | Value      | Unit         |
|:-----------------------|:-----------|:-------------|
| Total Clients          | 4          | count        |
| Total Rounds           | 3          | count        |
| Total Updates Received | 12         | count        |
| PQC Algorithm          | ML-KEM-512 | algorithm    |
| Cipher Size            | 768        | bytes        |
| Avg CPU Usage          | 10.34      | %            |
| Avg RAM Usage          | 31.23      | %            |
| Avg Training Latency   | 0.0114     | seconds      |
| Avg Decryption Time    | 0.1159     | milliseconds |
| Total Training Time    | 0.1365     | seconds      |
| Total Decryption Time  | 0.0014     | seconds      |
| Total Data Transferred | 9216       | bytes        |
| Experiment Duration    | 14.22      | seconds      |
| System Throughput      | 0.8441     | updates/sec  |
| Crypto Overhead Ratio  | 1.0192     | %            |
| CPU Std Dev            | 2.75       | %            |
| RAM Std Dev            | 0.08       | %            |
| Latency Std Dev        | 0.0070     | seconds      |
| Decrypt Time Std Dev   | 0.0831     | milliseconds |

---

**Note**: All tables are also available in CSV format in the `tables/` directory.
LaTeX-formatted versions are available for Tables 1 and 2.
