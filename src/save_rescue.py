import os
from jnpr.junos import Device
from jnpr.junos.utils.config import Config 
from jnpr.junos.exception import ConnectAuthError, ConnectError



#Get Device address, username and password from the user

host = input("Device IP address: ")
user = os.environ["JUNOS_USER"]  # Username is stored in an environment variable called JUNOS_USER
password = os.environ["JUNOS_PASS"]  # Password is stored in an environment variable called JUNOS_PASS

try:
    with Device(host=host, user=user, passwd=password) as dev: # Function to connect to the device
        print(dev.facts["hostname"])
        cu = Config(dev)
        cu.rescue(action="save") # Save the current configuration as a rescue configuration
        print(f"Rescue configuration saved on {dev.facts['hostname']}")
except ConnectAuthError:
    print(f"Error: wrong username or password for {host}")
except ConnectError as err:
    print(f"Error: could not connect to {host}: {err}")


