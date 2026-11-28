from pathlib import Path
import csv
import paramiko

CSV_FILE = Path("C:/Users/ohana/Downloads/data.csv")
DHCP_SERVER = "ROUTER1"
DHCP_COMMAND = "/opt/vyatta/bin/vyatta-op-cmd-wrapper show dhcp server leases"

def csv_reader():
    devices = {}

    with open(CSV_FILE, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            device_name = row["Device Name"]
            devices[device_name] = {
                "ip_address" : row["IP Address"],
                "username" : row["Username"],
                "password" : row["Password"]
            }

    return devices
print(csv_reader())
def command_runner(device_name, command):
    ssh = None

    try:
        ssh = paramiko.SSHClient()
        ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
        ssh.connect(
            hostname = device_name["ip_address"],
            username = device_name["username"],
            password = device_name["password"],
            allow_agent = False,
            look_for_keys = False,
            timeout = 10
        )
        stdin, stdout, stderr = ssh.exec_command(command)
        output = stdout.read().decode("utf-8").strip()
        error = stderr.read().decode("utf-8").strip()

        if error:
            return error
        return output

    except paramiko.AuthenticationException:
        return None, f"Authentication failure"
    except paramiko.SSHException as e:
        return None, f"SSH error: {e}"
    except Exception as e:
        return None, str(e)

    finally:
        if ssh:
            ssh.close()

