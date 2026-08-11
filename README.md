## Descrtion: Python script files that report system health checks.

Features: This app reports network interfaces and their ip addresses, Current logged users, Host name, Current time, Operating system, Resources, temperatures of CPU GPU and NVMe.

Used pythonnd and libraries; Flask, platform, socket, datetime, psutil, os.


## Project stuructrure
├Branch main: this has the file that prints to stdout the system healthcheck
├Branch Feature\Flask-Dashboard: has the flask web dashboard that reports the system health check

## Instllation:
1-git clone git@github.com:Mohammed420/Server-Monitor-Homework-.git
2-python -m venv .venv
3-Import avobe libraries
4-For timed reporting, In cron "0 * * * * /bin/bash -c '/usr/bin/python3 /path/to/application/monitor.py > /path/to/reports/report_$(date +\%Y-\%m-\%d_\%H-\%M).txt'"

This makes reports the system health every hour then makes a file called report precedded by the current date and time.

## Screenshots

![stdout healthcheck](2.png)
![Flask dashboard](1.png)


Authored by Mohammed Abdulatiff

Email: mxo5616@gmail.com
