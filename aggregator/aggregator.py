from flask import Flask, request, jsonify
from pqcrypto.kem.ml_kem_512 import generate_keypair, decrypt
import time, csv, os

app = Flask(__name__)
agg_pk, agg_sk = generate_keypair()

# Support both Docker and local paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOG_DIR = os.getenv("LOG_DIR", os.path.join(BASE_DIR, "shared/logs"))
LOG_FILE = os.path.join(LOG_DIR, "aggregator_log.csv")

os.makedirs(LOG_DIR, exist_ok=True)
with open(LOG_FILE, "w", newline="") as f:
    csv.writer(f).writerow(["client_id", "decrypt_time", "cipher_len", "timestamp"])

@app.route("/update", methods=["POST"])
def receive_update():
    data = request.get_json()
    cid = data.get("client_id")
    cipher = bytes.fromhex(data.get("cipher"))
    t0 = time.time()
    _ = decrypt(agg_sk, cipher)
    t1 = time.time()
    latency = t1 - t0
    with open(LOG_FILE, "a", newline="") as f:
        csv.writer(f).writerow([cid, latency, len(cipher), t1])
    return jsonify({"status": "ok", "latency": latency})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
