import socket
from participant_pb2 import ParticipantList

HOST = "0.0.0.0"
PORT = 50051
OUTPUT_FILE = "output/participants.txt"

print("Waiting for connection...")

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen(1)

conn, addr = server.accept()
print("Connected:", addr)

try:
    data = conn.recv(4096)
    print("Raw data:", data)

    plist = ParticipantList()
    plist.ParseFromString(data)

    print("Received participants (sorted by priority):")
    
    with open(OUTPUT_FILE, "w") as f:
        for p in plist.participants:
            line = f"ID: {p.id}, Importance: {p.importance}, Speed: {p.speed:.2f}, Distance: {p.distance:.2f}"
            f.write(line + "\n")
            print(line)

    print(f"Participants saved to {OUTPUT_FILE}")

finally:
    conn.close()
    server.close()

