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
    """Returns the primary IPv4 address."""
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        subnet = s.getsockname()[1]
        s.close()
        return f"""IPv4:               {ip}
"""
    except Exception:
        return "Unknown"
    
def get_logged_users():
    users = psutil.users()
    if not users:
        return "None"
    return ", ".join(sorted(set(u.name for u in users)))


def get_host_name():
    return f"Hostname:           {socket.gethostname()}"

def get_logged_acc():
    return f"Logged users:       {get_logged_users()}"

def get_times():
    return f"Time:               {datetime.datetime.now()}"

def get_OS():
    oper_sys = f"""Operating system:   {platform.system(), platform.release()} 
Kernel:             {platform.version()}"""
    return oper_sys

def get_resources():
    mem = psutil.virtual_memory()
    disk = psutil.disk_usage("/")

    resources = f"""CPU usage:          {psutil.cpu_percent(interval=1)}% 
Memory usage:       {mem.percent}% ({mem.used // (1024**3)} / {mem.total // (1024**3)} GB) 
Disk usage:         {disk.percent}% ({disk.used // (1024**3)} / {disk.total // (1024**3)} GB) """
    return resources


