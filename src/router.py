import yaml
from check_devices import find_missing, inventory


class Router:
    def __init__(self, hostname, vendor, ip):
        self.hostname = hostname
        self.vendor = vendor
        self.ip = ip

    def summary(self):
        return f"{self.hostname} ({self.vendor}) at {self.ip}"


def main():
    with open(inventory) as f:
        devices = yaml.safe_load(f)

    for device in devices:
        result = find_missing(device)
        if result:
            print(f"Device {device.get('hostname', 'Unknown')} is missing required fields: {', '.join(result)}")
        else:
            router = Router(device["hostname"], device["vendor"], device["ip"])
            print(router.summary())

if __name__ == "__main__":
    main() 














