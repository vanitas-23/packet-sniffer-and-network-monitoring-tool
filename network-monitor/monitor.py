import psutil
import time
import os
from datetime import datetime

LOG_FILE = "system_stats.log"


def clear_screen():

    os.system("cls" if os.name == "nt" else "clear")


def bytes_to_mb(value):

    return round(value / (1024 * 1024), 2)


def log_stats(message):

    with open(LOG_FILE, "a") as f:
        f.write(message + "\n")


# Number of dashboard iterations
ITERATIONS = int(input("Enter number of iterations: "))

# Duration of each monitoring cycle
DURATION = 10

for iteration in range(1, ITERATIONS + 1):

    clear_screen()

    print("=" * 70)
    print(f"NETWORK & SYSTEM MONITOR - ITERATION {iteration}")
    print("=" * 70)

    start_net = psutil.net_io_counters()

    start_sent = start_net.bytes_sent
    start_recv = start_net.bytes_recv

    start_time = time.time()

    print("\nMonitoring network traffic for 10 seconds...\n")

    # Live monitoring during 10 seconds
    while time.time() - start_time < DURATION:

        elapsed = int(time.time() - start_time)

        current_net = psutil.net_io_counters()

        current_sent = current_net.bytes_sent
        current_recv = current_net.bytes_recv

        upload_mb = bytes_to_mb(current_sent - start_sent)
        download_mb = bytes_to_mb(current_recv - start_recv)

        print(
            f"\rTime: {elapsed}s | "
            f"Uploaded: {upload_mb} MB | "
            f"Downloaded: {download_mb} MB",
            end=""
        )

        time.sleep(1)

    print("\n")

    end_net = psutil.net_io_counters()

    total_uploaded = end_net.bytes_sent - start_sent
    total_downloaded = end_net.bytes_recv - start_recv

    avg_upload_speed = bytes_to_mb(total_uploaded / DURATION)
    avg_download_speed = bytes_to_mb(total_downloaded / DURATION)

    cpu = psutil.cpu_percent()

    memory = psutil.virtual_memory().percent

    disk = psutil.disk_usage("/").percent

    process_count = len(psutil.pids())

    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    print("=" * 70)
    print("FINAL SYSTEM REPORT")
    print("=" * 70)

    print(f"Timestamp          : {current_time}")

    print(f"CPU Usage          : {cpu}%")

    print(f"Memory Usage       : {memory}%")

    print(f"Disk Usage         : {disk}%")

    print(f"Running Processes  : {process_count}")

    print()

    print(f"Total Uploaded     : {bytes_to_mb(total_uploaded)} MB")

    print(f"Total Downloaded   : {bytes_to_mb(total_downloaded)} MB")

    print()

    print(f"Average Upload Speed   : {avg_upload_speed} MB/s")

    print(f"Average Download Speed : {avg_download_speed} MB/s")

    print()

    # Alerts
    if cpu > 80:
        print("WARNING: High CPU Usage")

    if memory > 80:
        print("WARNING: High Memory Usage")

    if disk > 90:
        print("WARNING: Disk Almost Full")

    print()

    # Top processes
    print("Top 5 CPU Consuming Processes")
    print("-" * 70)

    process_list = []

    for proc in psutil.process_iter(['pid', 'name', 'cpu_percent']):

        try:
            process_list.append(proc.info)

        except:
            pass

    process_list = sorted(
        process_list,
        key=lambda x: x['cpu_percent'],
        reverse=True
    )

    for proc in process_list[:5]:

        print(
            f"PID={proc['pid']} | "
            f"{proc['name']} | "
            f"CPU={proc['cpu_percent']}%"
        )

    # Logging
    log_message = (
        f"{current_time} | "
        f"CPU={cpu}% | "
        f"MEM={memory}% | "
        f"DISK={disk}% | "
        f"UPLOAD={avg_upload_speed} MB/s | "
        f"DOWNLOAD={avg_download_speed} MB/s"
    )

    log_stats(log_message)

    print("\nSleeping for 3 seconds before next iteration...")
    time.sleep(3)

print("\nMonitoring Completed.")