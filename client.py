import socket
from rpc import marshal_request

HOST = '127.0.0.1'
PORT = 5000

student = {
    "name": "Gaurav",
    "id": 101,
    "grades": [85, 90, 88]
}

request = marshal_request("calculate_grade_average", student)

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))

client.send(request.encode())

response = client.recv(4096).decode()

print("Server Response:", response)

client.close()
