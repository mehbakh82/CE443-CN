import base64
import socket
from dnslib import DNSRecord, QTYPE

SERVER_IP = "127.0.0.1"
MESSAGE = "Hello, Reliable DNS over UDP!"


def encode_message(message):
    return base64.b64encode(message.encode()).decode()


def send_message(message, server_ip):
    encoded_message = encode_message(message)
    chunks = [encoded_message[i:i+50] for i in range(0, len(encoded_message), 50)]
    max_retries = 3
    timeout = 2

    for index, chunk in enumerate(chunks):
        question = f"{chunk}.{index}.{len(chunks)-1}.example.com"
        dns_query = DNSRecord.question(question, qtype=QTYPE.TXT)

        for attempt in range(max_retries):
            with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
                sock.settimeout(timeout)
                try:
                    sock.sendto(dns_query.pack(), (server_ip, 53))
                    response, _ = sock.recvfrom(512)
                    print(f"Chunk {index} acknowledged by server")
                    break
                except socket.timeout:
                    print(f"Timeout! Retrying chunk {index} (Attempt {attempt + 1})")
                    if attempt == max_retries - 1:
                        print(f"Failed to send chunk {index} after {max_retries} attempts.")
                        return False
    return True


if __name__ == "__main__":
    if send_message(MESSAGE, SERVER_IP):
        print("Message sent successfully!")
    else:
        print("Message delivery failed.")
