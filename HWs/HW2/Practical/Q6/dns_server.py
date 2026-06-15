import socket
import struct
import threading

HOSTS_FILE = '/etc/myhosts'
PORT = 5353
HOST = '0.0.0.0'


def load_mappings():
    mappings = {}
    try:
        with open(HOSTS_FILE, 'r') as file:
            for line in file:
                if line.strip() and not line.startswith('#'):
                    parts = line.split()
                    if len(parts) >= 2:
                        mappings[parts[1].strip()] = parts[0].strip()
    except FileNotFoundError:
        print(f"Error: Hosts file '{HOSTS_FILE}' not found.")
    return mappings


def parse_query(data):
    domain_parts = []
    i = 12
    length = data[i]
    while length != 0:
        domain_parts.append(data[i + 1:i + 1 + length].decode())
        i += length + 1
        length = data[i]
    domain_name = '.'.join(domain_parts)
    query_type = struct.unpack('>H', data[i + 1:i + 3])[0]
    return domain_name, query_type


def build_response(query, domain_name, ip_address):
    header = query[:2] + b'\x81\x80'
    header += query[4:6] + query[4:6] + b'\x00\x00\x00\x00'
    question = query[12:]
    answer = b''
    for part in domain_name.split('.'):
        answer += struct.pack('B', len(part)) + part.encode()
    answer += b'\x00'
    answer += struct.pack('>HHI', 1, 1, 60)
    answer += struct.pack('>H4s', 4, socket.inet_aton(ip_address))
    return header + question + answer


def handle_client(data, addr, mappings, server_socket):
    domain_name, query_type = parse_query(data)
    if query_type == 1 and domain_name in mappings:
        response = build_response(data, domain_name, mappings[domain_name])
    else:
        response = data[:2] + b'\x81\x83' + data[4:6] + b'\x00\x00\x00\x00\x00\x00'
    server_socket.sendto(response, addr)


def start_server():
    mappings = load_mappings()
    if not mappings:
        print("No valid mappings found. Exiting.")
        return

    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as server_socket:
        server_socket.bind((HOST, PORT))
        print(f"DNS server listening on {HOST}:{PORT}...")
        while True:
            try:
                data, addr = server_socket.recvfrom(512)
                threading.Thread(target=handle_client, args=(data, addr, mappings, server_socket)).start()
            except Exception as e:
                print(f"Error handling request: {e}")


if __name__ == '__main__':
    start_server()
