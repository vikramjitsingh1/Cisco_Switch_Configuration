import socket

sock = socket.socket()
try:
    sock.connect(("192.168.1.1", 22))
    print("SSH port is open!")
except Exception as e:
    print("Connection failed:", e)
finally:
    sock.close()
