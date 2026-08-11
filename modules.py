import platform
import socket 
import datetime
import psutil
import os


# Information needed: Hostname, Logged users, Date and time, OS
# Kernel Version, CPU Memory Disk Usage, IPv4, System Uptime

# Get hostname from socket. date time from datetime. OS and Kernel from platform. CPU Memory Disk from psutil
# Ip address from socket

## IPv4
def get_ipv4():
    interfaces = []
    for interface, addresses in psutil.net_if_addrs().items():
        for addr in addresses:
            if addr.family == socket.AF_INET:
                if interface is not None:
                    interfaces.append(f"""\
Interface          :{interface}
IP Address         :{addr.address}
Netmask            :{addr.netmask}""")
    return "\n".join(interfaces)
    
def get_logged_users():
    users = psutil.users()
    if not users:
        return "None"
    return f"Logged Users       :{", ".join(sorted(set(u.name for u in users)))}"
    pass


def get_host_name():
    return f"Hostname           :{socket.gethostname()}"

def get_times():
    return f"Time               :{datetime.datetime.now()}"

def get_OS():
    oper_sys = f"""Operating system   :{platform.system(), platform.release()} 
Kernel             :{platform.version()}"""
    return oper_sys

def get_resources():
    mem = psutil.virtual_memory()
    disk = psutil.disk_usage("/")

    resources = f"""CPU usage          :{psutil.cpu_percent(interval=1)}% 
Memory usage       :{mem.percent}% ({mem.used // (1024**3)} / {mem.total // (1024**3)} GB) 
Disk usage         :{disk.percent}% ({disk.used // (1024**3)} / {disk.total // (1024**3)} GB) """
    return resources


def get_temps():
    temps = psutil.sensors_temperatures()
    cpu_temp = temps["amdgpu"][0].current
    gpu_temp = temps["amdgpu"][0].current
    nvme_temp = temps["nvme"][0].current
    
    return f"""\
CPU temperature    :{cpu_temp}C°
GPU temperature    :{gpu_temp}C°
NVMe temperature   :{nvme_temp}C°"""

