import os
import netmiko
import xmltodict

mx = {"ip":"10.10.10.10", "port":2002, "device_type":"juniper_junos", "username": "os.environ['JUNOS_USER']", "password": "os.environ['JUNOS_PASS']"}

SSHConnect = netmiko.ssh_dispatcher(device_type=mx['device_type'])

connect_device = SSHConnect(**mx)

hardware = connect_device.send_command('show chassis hardware | display xml')

device_dict = xmltodict.parse(hardware)

print("Device model is: {} and serial number is: {}".format(
    device_dict['rpc-reply']['chassis-inventory']['chassis']['description'],
    device_dict['rpc-reply']['chassis-inventory']['chassis']['serial-number']))





