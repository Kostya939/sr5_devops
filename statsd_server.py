import socket

HOST = "127.0.0.1"
PORT = 9999

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind((HOST, PORT))

print(f"StatsD imitation server running on {HOST}:{PORT}")

while True:
    data, addr = sock.recvfrom(1024)
    print(f"[StatsD] {data.decode()} від {addr}")
