from src.check_devices import find_missing


def test_complete_device():
    device = {"hostname": "R1", "vendor": "Juniper", "ip": "192.168.1.1", "platform": "MX"}
    assert find_missing(device) == []


def test_missing_ip():
    device = {"hostname": "R2", "vendor": "Cisco", "platform": "ISR"}
    assert find_missing(device) == ["ip"]


