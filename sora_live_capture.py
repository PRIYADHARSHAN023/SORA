from scapy.all import sniff

print("🔥 SORA Live Capture Started...")
print("Waiting for packets...\n")

def process_packet(packet):
    print(packet.summary())

sniff(
    iface="Wi-Fi",
    prn=process_packet,
    store=False
)
