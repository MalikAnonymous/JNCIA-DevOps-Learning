import yaml
from pathlib import Path

inventory = Path(__file__).parent.parent / "lab-inventory" / "devices.yml"

required = ["hostname", "vendor", "ip", "platform"]

def find_missing(device):
    missing = []
    for field in required:
        if field not in device:
            missing.append(field)
    return missing


def main():
    try:
        with open(inventory) as f:
            devices = yaml.safe_load(f)
    except FileNotFoundError:
        print(f"Error: {inventory} was not found")
    else:
        print(f"Loaded {len(devices)} devices from {inventory.name}")
        for device in devices:
            result = find_missing(device)
            if result:
                print(f"Device {device.get('hostname', 'Unknown')} is missing required fields: {', '.join(result)}")
            else:
                print(f"Device {device['hostname']} has all required fields.")


if __name__ == "__main__":
    main()






