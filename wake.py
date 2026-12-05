import socket
import struct

HOST = "india3.freegamehost.xyz"
PORT = 26886
USERNAME = "gauzy"

def pack_varint(val: int) -> bytes:
    out = bytearray()
    while True:
        byte = val & 0x7F
        val >>= 7
        if val != 0:
            out.append(byte | 0x80)
        else:
            out.append(byte)
            break
    return bytes(out)

def pack_string(s: str) -> bytes:
    b = s.encode("utf-8")
    return pack_varint(len(b)) + b

def send_login_wake(host: str = HOST, port: int = PORT, username: str = USERNAME):
    try:
        with socket.create_connection((host, port), timeout=6) as sock:
            handshake_data = (
                pack_varint(0x00)
                + pack_varint(765)
                + pack_string(host)
                + struct.pack(">H", port)
                + pack_varint(2)
            )
            sock.sendall(pack_varint(len(handshake_data)) + handshake_data)

            login_data = pack_varint(0x00) + pack_string(username)
            sock.sendall(pack_varint(len(login_data)) + login_data)

            sock.settimeout(3)
            try:
                sock.recv(1024)
            except socket.timeout:
                pass
        print("Wake signal sent!")
    except Exception as e:
        print("Error:", e)

if __name__ == "__main__":
    send_login_wake()
              
