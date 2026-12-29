import os
from jnpr.junos import Device
from jnpr.junos.utils.config import Config 


#Get Device address, username and password from the user

host = input("Device IP address: ")
user = os.environ["JUNOS_USER"]  # Username is stored in an environment variable called JUNOS_USER
password = os.environ["JUNOS_PASS"]  # Password is stored in an environment variable called JUNOS_PASS

with Device(host=host, user=user, passwd=password) as dev: # Function to connect to the device 
    cu = Config(dev)
    cu.rescue(action="save") # Save the current configuration as a rescue configuration 
    print(dev.facts["hostname"], dev.facts["model"])

