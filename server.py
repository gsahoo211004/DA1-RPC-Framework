import socket
from rpc import unmarshal_request, validate_types

def calculate_grade_average(profile):
    grades = profile["grades"]
    return sum(grades) / len(grades)


HOST = '127.0.0.1'
PORT = 5000

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen(1)

print("Server listening on port 5000...")

conn, addr = server.accept()
print("Connected by", addr)

data = conn.recv(4096).decode()

request = unmarshal_request(data)

if request["method"] == "calculate_grade_average":
    try:
        validate_types(request["params"])  # 🔥 Important part

        result = calculate_grade_average(request["params"])

        conn.send(str(result).encode())

    except TypeError as e:
        conn.send(f"TypeError: {str(e)}".encode())

conn.close()
server.close()
