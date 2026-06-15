class FlowRule:
    def __init__(self, src_ip, dest_ip, protocol, action):
        self.src_ip = src_ip
        self.dest_ip = dest_ip
        self.protocol = protocol
        self.action = action

    def matches(self, packet):
        return (self.src_ip == packet['src_ip'] and
                self.dest_ip == packet['dest_ip'] and
                self.protocol == packet['protocol'])


def process_packets(flow_table, packets):
    results = []
    for packet in packets:
        matched = False
        for rule in flow_table:
            if rule.matches(packet):
                results.append(f"Packet {packet} => Action: {rule.action}")
                matched = True
                break
        if not matched:
            results.append(f"Packet {packet} => Action: DROPPED")
    return results


if __name__ == "__main__":
    flow_table = [
        FlowRule("192.168.1.1", "192.168.1.2", "TCP", "FORWARD TO PORT 8080"),
        FlowRule("10.0.0.1", "10.0.0.2", "UDP", "FORWARD TO PORT 9090"),
        FlowRule("172.16.0.1", "172.16.0.2", "ICMP", "ALLOW")
    ]

    packets = [
        {"src_ip": "192.168.1.1", "dest_ip": "192.168.1.2", "protocol": "TCP"},
        {"src_ip": "10.0.0.1", "dest_ip": "10.0.0.2", "protocol": "UDP"},
        {"src_ip": "172.16.0.1", "dest_ip": "172.16.0.3", "protocol": "ICMP"},
        {"src_ip": "192.168.1.3", "dest_ip": "192.168.1.4", "protocol": "TCP"},
        {"src_ip": "172.16.0.1", "dest_ip": "172.16.0.2", "protocol": "ICMP"}
    ]

    results = process_packets(flow_table, packets)

    print("\n".join(results))
