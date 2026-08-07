### Python script files that report system health checks.

In cron "0 * * * * /bin/bash -c '/usr/bin/python3 /home/mabdulatiff/Documents/server-monitor/monitor.py > /home/mabdulatiff/Documents/server-monitor/reports/report_$(date +\%Y-\%m-\%d_\%H-\%M).txt'"

This makes reports the system health every hour then makes a file called report precedded by the current date and time


The modules.py folder has function, then monitor.py does the printning

Authored by Mohammed Abdulatiff

Email: mxo5616@gmail.com