import socket

server = socket.socket(socket.AF_INET,socket.SOCK_STREAM) # WE will create first tcp socket

# AF = Address Family and INET = ipv4 address and the Sock stream use tcp communication
# socket type can be udp and also tcp tcp is reliable and udp is not reliable use for real time applications
# socket is the progrramming interface used by the applications to comunicate over the network

# next we allow the server port to reuse

server.setsockopt(socket.SOL_SOCKET,socket.SO_REUSEADDR,1) # ENABLE Option true

# SOL socket apply the configuration at socket level and reuse the socket 

server.bind(("127.0.0.1",8000))

server.listen() # start the server connection

print("PyServe is running on http://127.0.0.1:8000")

while True: # we want infinite loop so that it listens to multiple request rather then listen to 1 and then stop
        
        client_socket,client_address = server.accept() # wait for someone to connect client socket communiate with indiviusal clien[ro]

        print("Connection comes from ",client_address)

        request = client_socket.recv(1024) # maximum bytes to receive from client

        print("Receive Bytes",request)
        print("Decoding Byte..")
        print(request.decode("utf-8")) # request ati haa bytes mein hum use text python string mein krdiya

        # create response body

        body = "Hello from PyServe !"

        response = (
                "HTTP/1.1 200 OK\r\n"
                "Content-Type: text/plain\r\n"
                f"Content-Length: {len(body.encode('utf-8'))}\r\n"
                "Connection: close\r\n"
                "\r\n"
                + body
)
        client_socket.sendall(response.encode("utf-8"))

        client_socket.close()

        print("CLient  Connection closed")


