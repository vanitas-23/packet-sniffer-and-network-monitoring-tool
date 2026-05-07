from scapy.all import sniff
from scapy.layers.inet import IP, TCP, UDP, ICMP
from datetime import datetime

packet_count = 0

LOG_FILE = "packets.log"

# Number of unique destination IPs to track
DESTINATION_LIMIT = 5

# Store unique destinations
unique_destinations = set()


def log_to_file(message):

    with open(LOG_FILE, "a") as f:
        f.write(message + "\n")


def process_packet(packet):

    global packet_count

    if IP in packet:

        packet_count += 1

        timestamp = datetime.now().strftime("%H:%M:%S")

        src_ip = packet[IP].src
        dst_ip = packet[IP].dst

        packet_size = len(packet)

        # Add destination IP
        unique_destinations.add(dst_ip)

        protocol = "OTHER"
        extra_info = ""

        # TCP
        if TCP in packet:

            protocol = "TCP"

            sport = packet[TCP].sport
            dport = packet[TCP].dport

            extra_info = f"SRC_PORT={sport} DST_PORT={dport}"

        # UDP
        elif UDP in packet:

            protocol = "UDP"

            sport = packet[UDP].sport
            dport = packet[UDP].dport

            extra_info = f"SRC_PORT={sport} DST_PORT={dport}"

        # ICMP
        elif ICMP in packet:

            protocol = "ICMP"

        message = (
            f"[{packet_count}] "
            f"{timestamp} | "
            f"{protocol} | "
            f"{src_ip} -> {dst_ip} | "
            f"SIZE={packet_size} bytes | "
            f"{extra_info}"
        )

        print(message)

        log_to_file(message)

        print(
            f"Unique Destinations Found: "
            f"{len(unique_destinations)}/{DESTINATION_LIMIT}"
        )

        print("-" * 70)


def stop_filter(packet):

    # Stop when destination limit reached
    return len(unique_destinations) >= DESTINATION_LIMIT


print("=" * 70)
print("Starting Packet Sniffer...")
print(f"Tracking {DESTINATION_LIMIT} unique destination IPs")
print("Press CTRL+C to stop manually")
print("=" * 70)

sniff(
    prn=process_packet,
    stop_filter=stop_filter,
    store=False
)

print("\nCapture Finished")
print("Unique Destination IPs:")

for ip in unique_destinations:
    print(ip)