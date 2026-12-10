# Concept: Real TCP (connection-oriented) vs. UDP (connectionless) sockets
# What to observe:
#   - Both servers bind to 127.0.0.1 (loopback) on a free port.
#   - TCP server must `listen()` + `accept()` a connection before reading data.
#   - UDP server skips `listen()`/`accept()` and uses `recvfrom()` directly.
#   - Notice the client's OS-assigned ephemeral port in both outputs!
# How to run: python ComputerNetworks/code/06_tcp_vs_udp_sockets.py
# Try this:
#   1. Comment out `conn.sendall(...)` in TCP and see the client wait for data.
#   2. Send 2 messages from the UDP client and observe each arrives independently.

import socket
import threading

def run_tcp_demo():
    srv = socket.socket(socket.AF_INET, socket.SOCK_STREAM)  # SOCK_STREAM = TCP
    srv.bind(("127.0.0.1", 0))  # Port 0 asks OS for any free port
    srv.listen(1)
    port = srv.getsockname()[1]

    def server():
        conn, addr = srv.accept()  # Wait for 3-way handshake
        data = conn.recv(1024).decode()
        print(f"  [TCP Server :{port}] Accepted {addr}, got: '{data}'")
        conn.sendall(b"ACK via TCP")
        conn.close()
        srv.close()

    t = threading.Thread(target=server); t.start()
    cli = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    cli.connect(("127.0.0.1", port))
    cli.sendall(b"Hello TCP")
    print(f"  [TCP Client :{cli.getsockname()[1]}] Reply: '{cli.recv(1024).decode()}'")
    cli.close(); t.join()

def run_udp_demo():
    srv = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)  # SOCK_DGRAM = UDP
    srv.bind(("127.0.0.1", 0))
    port = srv.getsockname()[1]

    def server():
        data, addr = srv.recvfrom(1024)  # No listen() or accept()!
        print(f"  [UDP Server :{port}] Datagram from {addr}, got: '{data.decode()}'")
        srv.sendto(b"Reply via UDP", addr)
        srv.close()

    t = threading.Thread(target=server); t.start()
    cli = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    cli.sendto(b"Hello UDP", ("127.0.0.1", port))
    reply, _ = cli.recvfrom(1024)
    print(f"  [UDP Client :{cli.getsockname()[1]}] Reply: '{reply.decode()}'")
    cli.close(); t.join()

if __name__ == "__main__":
    print("=== TCP Demo (127.0.0.1) ===")
    run_tcp_demo()
    print("\n=== UDP Demo (127.0.0.1) ===")
    run_udp_demo()
