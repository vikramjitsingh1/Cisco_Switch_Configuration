import paramiko
import time

def test_connectivity_from_switch(switch_ip, switch_user, switch_pass, test_hosts):
    ssh = paramiko.SSHClient()
    ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    ssh.connect(switch_ip, username=switch_user, password=switch_pass)

    shell = ssh.invoke_shell()
    time.sleep(1)
    shell.send("terminal length 0\n")
    time.sleep(1)

    results = {}

    for host in test_hosts:
        shell.send(f"ping {host}\n")
        time.sleep(5)
        output = shell.recv(5000).decode()

        if "Success rate is 100 percent" in output or "!!" in output:
            results[host] = "Reachable"
        else:
            results[host] = "Unreachable"

    ssh.close()

    print("\nConnectivity Test Results:")
    for host, status in results.items():
        print(f"{host}: {status}")

    return results

# Example usage
test_hosts = ["8.8.8.8", "192.168.1.1", "10.0.0.1"]
test_connectivity_from_switch("192.168.1.2", "vikramjit", "vikram@47", test_hosts)
