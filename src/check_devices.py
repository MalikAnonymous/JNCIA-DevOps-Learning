from jnpr.junos import device


devices = [
    {"hostname": "R1", "vendor": "Juniper", "ip": "192.168.1.1"},
    {"hostname": "R2", "vendor": "Cisco"},
    {"hostname": "R3", "vendor": "Huawei", "ip": "192.168.1.3"},
    {"hostname": "R4", "vendor": "Unknown"}
]

for device in devices:
    if "vendor" in device:
        ip = device.get("ip")
        if device["vendor"] == "Juniper":
            if ip is not None:
                print(f"Connecting to Juniper device: {device['hostname']} at IP {ip}")
                # Add code to connect to the Juniper device and perform actions
            else:
                print(f"Connecting to Juniper device: {device['hostname']} (IP not specified)")
                # Add code to connect to the Juniper device and perform actions
        elif device["vendor"] == "Cisco":
            if ip is not None:
                print(f"Connecting to Cisco device: {device['hostname']} at IP {ip}")
                # Add code to connect to the Cisco device and perform actions
            else:
                print(f"Connecting to Cisco device: {device['hostname']} (IP not specified)")
                # Add code to connect to the Cisco device and perform actions
        elif device["vendor"] == "Huawei":
            if ip is not None:
                print(f"Connecting to Huawei device: {device['hostname']} at IP {ip}")
                # Add code to connect to the Huawei device and perform actions
            else:
                print(f"Connecting to Huawei device: {device['hostname']} (IP not specified)")
                # Add code to connect to the Huawei device and perform actions
        else:
            print(f"Unknown vendor for device: {device['hostname']}")


