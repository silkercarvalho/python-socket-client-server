import socket

HOST = "localhost"
PORT = 50000

sock = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
sock.bind((HOST,PORT))
sock.listen()
print("Aguardando Conexão de um Cliente")

conn, ender = sock.accept()

print(f"Conectando em", {ender})
while True:
    data = conn.recv(1024)
    if not data:
        print("Fechando conexão")
        conn.close()
        break
    conn.sendall(data)