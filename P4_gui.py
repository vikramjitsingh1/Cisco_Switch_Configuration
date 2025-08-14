import tkinter as tk
from tkinter import ttk
import paramiko
import time

class SwitchPortMonitor:
    def __init__(self, master):
        self.master = master
        master.title("Switch Port Monitor")

        # Connection frame
        self.conn_frame = ttk.LabelFrame(master, text="Connection")
        self.conn_frame.pack(padx=10, pady=5, fill="x")

        ttk.Label(self.conn_frame, text="IP:").grid(row=0, column=0)
        self.ip_entry = ttk.Entry(self.conn_frame)
        self.ip_entry.grid(row=0, column=1)

        ttk.Label(self.conn_frame, text="Username:").grid(row=1, column=0)
        self.user_entry = ttk.Entry(self.conn_frame)
        self.user_entry.grid(row=1, column=1)

        ttk.Label(self.conn_frame, text="Password:").grid(row=2, column=0)
        self.pass_entry = ttk.Entry(self.conn_frame, show="*")
        self.pass_entry.grid(row=2, column=1)

        self.connect_btn = ttk.Button(self.conn_frame, text="Check Ports", command=self.check_ports)
        self.connect_btn.grid(row=3, columnspan=2, pady=5)

        self.error_label = tk.Label(master, text="", fg="red")
        self.error_label.pack()

        # Results frame
        self.result_frame = ttk.LabelFrame(master, text="Port Status")
        self.result_frame.pack(padx=10, pady=5, fill="both", expand=True)

        self.tree = ttk.Treeview(self.result_frame, columns=("Port", "Status"), show="headings")
        self.tree.heading("Port", text="Port")
        self.tree.heading("Status", text="Status")
        self.tree.pack(fill="both", expand=True)

    def check_ports(self):
        ip = self.ip_entry.get()
        username = self.user_entry.get()
        password = self.pass_entry.get()

        try:
            ssh = paramiko.SSHClient()
            ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
            ssh.connect(ip, username=username, password=password, look_for_keys=False)

            # Clear error label
            self.error_label.config(text="")

            # Clear previous results
            for item in self.tree.get_children():
                self.tree.delete(item)

            # Use shell and run command with terminal length 0
            shell = ssh.invoke_shell()
            shell.send("terminal length 0\n")
            time.sleep(1)
            shell.send("show interfaces status\n")
            time.sleep(2)
            output = shell.recv(65535).decode()

            # Parse and display port status
            lines = output.splitlines()
            for line in lines:
                if line and not line.startswith("Port"):
                    parts = line.split()
                    if len(parts) >= 2:
                        port = parts[0]
                        status = parts[1]
                        self.tree.insert("", "end", values=(port, status))

            ssh.close()

        except Exception as e:
            self.error_label.config(text=f"Error: {e}")

# Run the GUI
root = tk.Tk()
app = SwitchPortMonitor(root)
root.mainloop()
