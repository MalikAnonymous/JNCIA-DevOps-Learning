import yaml
from check_devices import find_missing, inventory
import logging


class Router:
    def __init__(self, hostname, vendor, ip):
        self.hostname = hostname
        self.vendor = vendor
        self.ip = ip

    def summary(self):
        return f"{self.hostname} ({self.vendor}) at {self.ip}"


def main():
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(message)s",
    )
    with open(inventory) as f:
        devices = yaml.safe_load(f)
        logging.info(f"Loaded {len(devices)} devices")

    for device in devices:
        result = find_missing(device)
        if result:
            logging.warning(f"Device {device.get('hostname', 'Unknown')} is missing required fields: {', '.join(result)}")
        else:
            router = Router(device["hostname"], device["vendor"], device["ip"])
            print(router.summary())

if __name__ == "__main__":
    main() 














