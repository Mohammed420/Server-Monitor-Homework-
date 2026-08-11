from flask import Flask, render_template
import modules

app = Flask(__name__)


print("Static folder:", app.static_folder)
print("Static URL:", app.static_url_path)

@app.route("/")
def log_on():
    return render_template("login.html")


@app.route("/monitor")
def monitor():

    # Things to monitor
    ipv4 = modules.get_ipv4()
    logged_users = modules.get_logged_users()
    hostname = modules.get_host_name()
    times = modules.get_times()
    os = modules.get_OS()
    resouruces = modules.get_temps()
    tmps = modules.get_temps()


    return render_template("monitor.html", ipv4 = ipv4, 
                            logged_users =logged_users,
                            hostname =hostname, 
                            times =times, 
                            os =os, 
                            resouruces =resouruces, 
                            tmps =tmps, 
                        )


if __name__ == "__main__":
    app.run()
