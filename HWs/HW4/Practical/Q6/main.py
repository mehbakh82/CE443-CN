from scapy.all import sr1, IP, ICMP
import time


def send_ping_request(destination, packet_id=2000, seq_num=10):
    try:
        packet = IP(dst=destination) / ICMP(id=packet_id, seq=seq_num)
        print(f"Sending ICMP Echo Request to {destination}...")

        start_time = time.time()

        response = sr1(packet, timeout=2, verbose=0)

        end_time = time.time()

        if response:
            round_trip_time = (end_time - start_time) * 1000
            print(f"\nReceived reply from: {response.src}")
            print(f"ICMP Type: {response[ICMP].type}")
            print(f"ICMP Code: {response[ICMP].code}")
            print(f"Checksum: {response[ICMP].chksum}")
            print(f"ID: {response[ICMP].id}")
            print(f"Sequence Number: {response[ICMP].seq}")
            print(f"Round Trip Time: {round_trip_time:.2f} ms")
        else:
            print("No response received.")

    except PermissionError:
        print("Please run with sudo privileges.")
    except Exception as error:
        print(f"An error occurred: {error}")


target = "8.8.8.8"

send_ping_request(target)
