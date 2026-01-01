import psutil
import time
from plyer import notification

def monitor_power():
    last_plugged = True

    while True:
        battery = psutil.sensors_battery()
        if battery is None:
            time.sleep(5)
            continue

        if not battery.power_plugged and last_plugged:
            notification.notify(
                title="Power Disconnected",
                message="Laptop charger has been unplugged.",
                app_name="Power Alert",
                timeout=5
            )
            last_plugged = False

        if battery.power_plugged:
            last_plugged = True

        time.sleep(5)

if __name__ == "__main__":
    monitor_power()
