import os, json, requests, time, random, csv
import numpy as np
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.linear_model import LogisticRegression
from blockchain import Blockchain
from pqc import generate_keys, encrypt_message, decrypt_message
import psutil

CLIENT_ID = os.getenv("CLIENT_ID", "clientX")
AGGREGATOR_URL = os.getenv("AGGREGATOR_URL", "http://localhost:8000")

# Support both Docker and local paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.getenv("DATA_DIR", os.path.join(BASE_DIR, "shared/openmedtext"))
LOG_DIR = os.getenv("LOG_DIR", os.path.join(BASE_DIR, "shared/logs"))
LOG_CPU_FILE = os.path.join(LOG_DIR, f"{CLIENT_ID}_cpu_log.csv")
os.makedirs(LOG_DIR, exist_ok=True)

# Initialize CPU/energy CSV
with open(LOG_CPU_FILE, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["client_id", "round", "latency", "cpu_percent", "ram_percent", "timestamp"])

# --- Blockchain ---
blockchain = Blockchain()

# --- PQC setup
pk, sk = generate_keys()
print(f"[{CLIENT_ID}] Keypair generated")

# --- Data Loader ---
def load_text_data():
    docs = []
    for root, _, files in os.walk(DATA_DIR):
        for f in files:
            if f.endswith(".txt"):
                docs.append(os.path.join(root, f))
    random.seed(hash(CLIENT_ID))
    selected = random.sample(docs, 50)
    texts, labels = [], []
    for i, path in enumerate(selected):
        with open(path, "r", encoding="utf-8", errors="ignore") as fp:
            texts.append(fp.read())
        labels.append(i % 2)
    return texts, labels

# --- Training ---
def train_local(round_no):
    texts, labels = load_text_data()
    vec = CountVectorizer(max_features=50)
    X = vec.fit_transform(texts).toarray()
    y = np.array(labels)
    clf = LogisticRegression(max_iter=100)
    clf.fit(X, y)
    params = {
        "vocab": vec.get_feature_names_out().tolist(),
        "coef": clf.coef_.tolist(),
        "intercept": clf.intercept_.tolist(),
        "round": round_no,
        "client": CLIENT_ID,
    }
    return params

# --- Send update to aggregator ---
def send_update(params):
    payload = json.dumps(params).encode()
    ct, _ = encrypt_message(pk, payload)
    blockchain.add_block({"client": CLIENT_ID, "round": params["round"], "cipher_len": len(ct)})
    r = requests.post(f"{AGGREGATOR_URL}/update", json={
        "client_id": CLIENT_ID,
        "cipher": ct.hex(),
    })
    print(f"[{CLIENT_ID}] Sent update, status {r.status_code}")

# --- Log system metrics ---
def log_system_metrics(round_no, latency):
    cpu = psutil.cpu_percent(interval=0.5)
    ram = psutil.virtual_memory().percent
    ts = time.time()
    with open(LOG_CPU_FILE, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([CLIENT_ID, round_no, latency, cpu, ram, ts])

# --- Main loop ---
def main():
    for rnd in range(1, 4):
        start = time.time()
        params = train_local(rnd)
        send_update(params)
        end = time.time()
        latency = end - start
        print(f"[{CLIENT_ID}] Round {rnd} done in {latency:.2f}s")
        log_system_metrics(rnd, latency)

if __name__ == "__main__":
    main()
