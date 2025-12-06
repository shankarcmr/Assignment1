import psutil
import time

THRESHOLD = 80  # CPU usage alert limit (%)

print("Monitoring CPU usage...\n")

try:
    while True:
        cpu_usage = psutil.cpu_percent(interval=1)

        if cpu_usage > THRESHOLD:
            print(f"Alert! CPU usage exceeds threshold: {cpu_usage}%")

        time.sleep(1)  # Monitor every 1 second

except KeyboardInterrupt:
    print("\nMonitoring stopped by user.")

except Exception as e:
    print(f"An error occurred: {e}")
