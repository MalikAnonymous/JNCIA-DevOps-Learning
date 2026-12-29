import yaml

required = ["hostname", "vendor", "ip", "platform"]

def find_missing(device):
    missing = []
    for field in required:
        if field not in device:
            missing.append(field)
    return missing


with open("lab-inventory/devices.yml", "r") as f:
    devices = yaml.safe_load(f)
    print(f"Loaded {len(devices)} devices from devices.yaml")
    for device in devices:
        result = find_missing(device)
        if result:
            print(f"Device {device.get('hostname', 'Unknown')} is missing required fields: {', '.join(result)}")
        else:
            print(f"Device {device['hostname']} has all required fields.")




