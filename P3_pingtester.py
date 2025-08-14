import paramiko
import time

# SSH credentials
host = "192.168.1.2"          # IP of your switch
username = "vikramjit"        # Your username
password = "vikram@47"    # Your password

# Ping command to test from the switch
ping_command = "ping 8.8.8.8"

# Start SSH session
client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())

try:
    print("[*] Connecting to switch via SSH...")
    client.connect(hostname=host, username=username, password=password, look_for_keys=False)

    shell = client.invoke_shell()
    time.sleep(1)

    shell.send("terminal length 0\n")
    time.sleep(1)

    shell.send(ping_command + "\n")
    time.sleep(5)  # wait for ping output

    output = shell.recv(5000).decode()
    print("[*] Ping output:\n")
    print(output)

    with open("ping_result.txt", "w") as f:
        f.write(output)

    print("[*] Output saved to ping_result.txt")

except Exception as e:
    print("[!] SSH connection failed:", str(e))

finally:
    client.close()
