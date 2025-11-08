#!/bin/bash
# ============================================
# Federated PQC+Blockchain experiment runner
# Single-machine simulation with 1 server + 4 clients
# ============================================

BASE_DIR="$(pwd)"
AGG_DIR="$BASE_DIR/aggregator"
CLI_DIR="$BASE_DIR/client"
LOG_DIR="$BASE_DIR/shared/logs"
DATA_DIR="$BASE_DIR/shared/openmedtext"

# Clean old logs
rm -rf "$LOG_DIR"
mkdir -p "$LOG_DIR"
mkdir -p "$DATA_DIR"

echo "=== Step 1: Starting Aggregator ==="
cd "$AGG_DIR"
source ../shared/docker_pythorch/bin/activate
nohup python3 aggregator.py > "$LOG_DIR/aggregator_output.log" 2>&1 &
AGG_PID=$!
sleep 3
echo "Aggregator started with PID $AGG_PID"

# Aggregator URL
export AGGREGATOR_URL="http://localhost:8000"

echo "=== Step 2: Running 4 clients sequentially ==="
cd "$CLI_DIR"

for ID in client1 client2 client3 client4
do
    echo "----> Running $ID ..."
    export CLIENT_ID="$ID"
    python3 client.py > "$LOG_DIR/${ID}_output.log" 2>&1
    echo "$ID completed."
    sleep 2
done

echo "=== Step 3: Stopping Aggregator ==="
kill $AGG_PID
sleep 2

echo "=== Step 4: Analyzing Logs ==="
cd "$AGG_DIR"
python3 analyzer.py > "$LOG_DIR/analyzer_output.log" 2>&1
echo "Analysis complete."

echo "=== Step 5: Generating Graphics ==="
python3 graphics.py > "$LOG_DIR/graphics_output.log" 2>&1
echo "Graphics generation complete."

echo "=== Step 6: Generating Statistical Tables ==="
python3 tables.py > "$LOG_DIR/tables_output.log" 2>&1
echo "Tables generation complete."

echo "=== All done ==="
echo "Results stored in: $LOG_DIR"
echo "Graphics stored in: $LOG_DIR/graphics"
echo "Tables stored in: $LOG_DIR/tables"
ls -lh "$LOG_DIR"
