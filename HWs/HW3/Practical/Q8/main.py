import json


class Firewall:
    def __init__(self, rules):
        self.rules = rules

    def check_packet(self, packet):
        for rule in self.rules:
            if (rule["src_ip"] == "*" or rule["src_ip"] == packet["src_ip"]) and \
               (rule["dst_ip"] == "*" or rule["dst_ip"] == packet["dst_ip"]) and \
               (rule["port"] == "*" or rule["port"] == packet["port"]) and \
               (rule["protocol"] == "*" or rule["protocol"] == packet["protocol"]):
                return rule["action"]
        return "allow"

    def process_packets(self, packets):
        results = {"allowed": [], "blocked": []}
        for packet in packets:
            action = self.check_packet(packet)
            if action == "allow":
                results["allowed"].append(packet)
            else:
                results["blocked"].append(packet)
        return results


def load_rules(file_path):
    with open(file_path, 'r') as file:
        return json.load(file)


def load_packets(file_path):
    with open(file_path, 'r') as file:
        return json.load(file)


def save_results(results, file_path):
    with open(file_path, 'w') as file:
        json.dump(results, file, indent=4)


if __name__ == "__main__":
    rules = load_rules("rules.json")
    packets = load_packets("packets.json")

    firewall = Firewall(rules)

    results = firewall.process_packets(packets)

    save_results(results, "results.json")
