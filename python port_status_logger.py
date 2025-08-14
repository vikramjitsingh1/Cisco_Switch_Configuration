import paramiko

# Step 1: SSH login credentials
host = "192.168.1.1"        # Replace with your switch IP
username = "vikramjit"          # Replace with your SSH username
password = "vikram@47"  # Replace with your SSH password

# Step 2: Command to run
command = "show interfaces status"

# Step 3: SSH Connection setup
ssh = paramiko.SSHClient()
ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())

try:
    print("[*] Connecting to switch...")
    ssh.connect(hostname=host, username=username, password=password, look_for_keys=False)

    print("[*] Connected! Running command...")
    stdin, stdout, stderr = ssh.exec_command(command)

    output = stdout.read().decode()
    print("[*] Command output:\n", output)

    # Step 4: Save to a text file
    with open("port_status_log.txt", "w") as f:
        f.write(output)

    print("[*] Output saved to port_status_log.txt")

except Exception as e:
    print("[!] Error:", str(e))

finally:
    ssh.close()
