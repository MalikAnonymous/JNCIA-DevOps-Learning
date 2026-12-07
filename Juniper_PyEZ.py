from jnpr.junos import Device
from jnpr.junos.utils.sw import SW
from jnpr.junos.utils.scp import SCP

device  = input("Enter the device IP address: ")

with SCP(dev, progress=True) as scp:
    scp.put("/home/tmp/junos-install-mx-x86-64-20.2R1.10.tgz", "/var/tmp/junos-install-mx-x86-64-20.2R1.10.tgz")

with Device(host=device) as dev:
    sw = SW(dev)
    sw.install(package="/var/tmp/junos-install-mx-x86-64-20.2R1.10.tgz", progress=True, no_copy=False, validate=True, reboot=True)
    print("Junos installation completed successfully on device: {}".format(device))

---------------------------------------------------------------------------------------------------------------------------------

#Rollback configuration to previous state

from jnpr.junos import Device
from jnpr.junos.utils.config import Config

with Device(host=device) as dev:
    with Config(dev, mode='exclusive') as cu:
        print("Rolling back to device configuration")
        cu.rollback(rb_id=1)
        cu.commit()
        print("Device configuration rolled back successfully")

# Saving Rescue Configuration 

from jnpr.junos import Device
from jnpr.junos.utils.config import Config

with Device(host=device) as dev:
    cu = Config(dev)
    cu.rescue(action='save')
    print("Rescue Configuration created successfully")

#reload Rescue Configurations

from jnpr.junos import Device
from jnpr.junos.utils.config import Config

with Device(host=device) as dev:
    with Config(dev, mode='exclusive') as cu:
        rescue = cu.rescue(action='reload')
        if rescue is False:
            print("No rescue configuration found on the device")
        else:
            print("Rescue configuration successfully loaded")

#loading Configuration Using Junos Hierarchical Configuration

from jnpr.junos import Device
from jnpr.junos.utils.config import Config

dev = Device(host=device)
dev.open()
conf = Config(dev)
data = """interfaces {
    ge-0/0/0 {
        unit 0 {
            family inet {
                address 172.17.1.150/24:
                }
            }
        }
}"""

conf.lock()
conf.load(data, format='text')
conf.pdiff()
if conf.commit_check() == True:
    conf.commit()
    print("Configuration committed successfully")
else:
    print("Configuration check failed")

==========================================

# Exception Handling

===========================================

from jnpr.junos import Device
from jnpr.junos.utils.config import Config
from jnpr.junos.exception import ConnectError, LockError, CommitError, ConfigLoadError

try:
    print("Loading device configuration")
    dev = Device(host="172.25.11.1")
    dev.open()
    conf = Config(dev)
    conf.lock()
    conf.lock(url="/var/tmp/config.conf", overwrite=True)
    conf.commit()
    conf.unlock()
    print("Device configuration loaded successfully")
except ConnectError:
    print("could not connect to device")
except LockError:
    print("could not lock configuration")
except ConfigLoadError:
    print("could not load configuration")
except CommitError:
    print("could not commit configuration")
finally:
    dev.close()


=========================================

#Jinja2 Template for Configuration Generation

=========================================

from jnpr.junos import Device
from jnpr.junos
import yaml

junos_hosts = ['vsrx1', 'vsrx2', 'vsrx3']

for host in junos_hosts:
    filename = host + '.yml'
    with open(filename) as f:
        data = yaml.safe_load(f)
        with Device(host) as dev:
            with Config(dev, mode='exclusive') as conf:
                conf.load(template_path='example.j2', template_vars=data, format='text')
                conf.pdiff()
                conf.commit()
            print("Configuration loaded successfully on device: {}".format(host))


=============================

#junos XML API Automation using PyEZ

=============================

from jnpr.junos import Device
from jnpr.junos.utils.config import Config

load_config = Config(dev)

data = """<security>
    <zones>
        <security-zone>
            <name>untrust</name>
            <interfaces>
                <name>loopback.0</name>
                <host-inbound-traffic>
                    <system-services>
                        <name>all</name>
                    </system-services>
                    <protocols>
                        <name>all</name>
                    </protocols>
                </host-inbound-traffic>
            </interfaces>
        </security-zone>
    </zones>
</security>"""

load_config.load(data)
if load_config.commit_check():
    load_config.commit()
else:
    load_config.rollback()
dev.close()

