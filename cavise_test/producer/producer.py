from participant_pb2 import Participant, ParticipantList
import random
import socket

HOST = "consumer"
PORT = 50051

def calculate_priority(p):
    return p.importance * 2 + p.speed - p.distance * 0.1

participants = []
for i in range(10):
    p = Participant(
        id=i,
        importance=random.randint(1, 5),
        distance=random.uniform(10, 200),
        speed=random.uniform(5, 30)
    )
    participants.append(p)

participants_sorted = sorted(participants, key=calculate_priority, reverse=True)

plist = ParticipantList()
plist.participants.extend(participants_sorted)

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.connect((HOST, PORT))
    data = plist.SerializeToString()
    s.sendall(data)
    print("Data sent:", len(data))
