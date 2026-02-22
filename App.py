import psutil
import time
import platform
from datetime import datetime

CPU_THRESHOLD = 80
MEMORY_THRESHOLD = 80
DISK_THRESHOLD = 90
CHECK_INTERVAL = 5

def get_system_info():
    return {
        "OS": platform.system(),
        "OS Version": platform.version(),
        "Processor": platform.processor()
    }

def check_cpu():
    return psutil.cpu_percent(interval=1)

def check_memory():
    return psutil.virtual_memory().percent

def check_disk():
    return psutil.disk_usage('/').percent

def log_alert(message):
    with open("pulse_guard.log", "a") as f:
        f.write(f"[{datetime.now()}] {message}\n")

def monitor():
    print("Pulse Guard Activated...")
    print("Monitoring system health...\n")

    system_info = get_system_info()
    for key, value in system_info.items():
        print(f"{key}: {value}")
    print("-" * 40)

    while True:
        cpu = check_cpu()
        memory = check_memory()
        disk = check_disk()

        print(f"CPU: {cpu}% | Memory: {memory}% | Disk: {disk}%")

        if cpu > CPU_THRESHOLD:
            alert = f"⚠ High CPU Usage: {cpu}%"
            print(alert)
            log_alert(alert)

        if memory > MEMORY_THRESHOLD:
            alert = f"⚠ High Memory Usage: {memory}%"
            print(alert)
            log_alert(alert)

        if disk > DISK_THRESHOLD:
            alert = f"⚠ High Disk Usage: {disk}%"
            print(alert)
            log_alert(alert)

        time.sleep(CHECK_INTERVAL)

if __name__ == "__main__":
    monitor()
