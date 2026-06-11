import random
import time
from datetime import datetime, timedelta

# Output file
log_file = "C:/elk-project/logs/sample.log"

# Normal activities
normal_users = ["john_doe", "jane_doe", "bob_smith", "alice_jones"]
normal_ips = ["192.168.1.1", "192.168.1.2", "192.168.1.3", "192.168.1.4"]
endpoints = ["/home", "/dashboard", "/profile", "/settings"]

# Anomalous activities
attack_ip = "45.33.32.156"
attack_users = ["admin", "root", "administrator"]

def generate_timestamp(base_time, offset_seconds):
    t = base_time + timedelta(seconds=offset_seconds)
    return t.strftime("%Y-%m-%dT%H:%M:%S")

def write_log(f, timestamp, level, message):
    f.write(f"{timestamp} {level} {message}\n")

base_time = datetime.now()
offset = 0

with open(log_file, "a") as f:
    print("Generating normal logs...")
    for i in range(20):
        ts = generate_timestamp(base_time, offset)
        user = random.choice(normal_users)
        ip = random.choice(normal_ips)
        endpoint = random.choice(endpoints)
        response_time = random.randint(100, 150)

        write_log(f, ts, "INFO", f"User login successful - user: {user} IP: {ip}")
        offset += 30
        ts = generate_timestamp(base_time, offset)
        write_log(f, ts, "INFO", f"Page request completed - endpoint: {endpoint} response_time: {response_time}ms")
        offset += 30

    print("Generating anomalous logs (brute force attack)...")
    for i in range(15):
        ts = generate_timestamp(base_time, offset)
        user = random.choice(attack_users)
        write_log(f, ts, "ERROR", f"Failed login attempt - user: {user} IP: {attack_ip}")
        offset += 1

    print("Generating anomalous logs (unauthorized access)...")
    for i in range(10):
        ts = generate_timestamp(base_time, offset)
        write_log(f, ts, "ERROR", f"Unauthorized access attempt - endpoint: /admin IP: {attack_ip}")
        offset += 2

    print("Generating system warning logs...")
    for i in range(5):
        ts = generate_timestamp(base_time, offset)
        cpu = random.randint(85, 99)
        write_log(f, ts, "WARN", f"CPU usage critical - usage: {cpu}%")
        offset += 60

print("✅ Logs generated successfully at C:/elk-project/logs/sample.log")