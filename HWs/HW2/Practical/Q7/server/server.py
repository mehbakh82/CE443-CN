import base64
import socket
from dnslib import DNSRecord

PORT = 53
BUFFER_SIZE = 1024


def decode_message(encoded_message):
    return base64.b64decode(encoded_message.encode()).decode()


def start_server():
    received_chunks = {}

    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
        sock.bind(("0.0.0.0", PORT))
        print(f"DNS Server running on port {PORT}...")

        while True:
            data, addr = sock.recvfrom(BUFFER_SIZE)
            dns_request = DNSRecord.parse(data)
            question = dns_request.q.qname
            chunk, index, total_chunks = question.label[0], int(question.label[1]), int(question.label[2])

            received_chunks[index] = chunk.decode()
            print(f"Received chunk {index}: {chunk.decode()}")

            response = dns_request.reply()
            sock.sendto(response.pack(), addr)

            if len(received_chunks) == total_chunks + 1:
                full_message = "".join(received_chunks[i] for i in sorted(received_chunks))
                print(f"Complete message received: {decode_message(full_message)}")
                break


if __name__ == "__main__":
    start_server()
