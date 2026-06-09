from scapy.all import *
from scapy.layers.inet import IP
import pandas as pd
import time
import os

packet_lengths = []
start_time = time.time()

print("🔥 SORA Feature Engine Started")

def process(packet):

    global start_time

    if packet.haslayer(IP):

        packet_lengths.append(len(packet))

        current_time = time.time()

        if current_time - start_time >= 5:

            flow_duration = current_time - start_time
            packet_count = len(packet_lengths)

            if packet_count == 0:
                return

            avg_len = sum(packet_lengths) / packet_count
            max_len = max(packet_lengths)
            min_len = min(packet_lengths)

            flow_packets_sec = packet_count / flow_duration

            features = pd.DataFrame([{
                "Flow Duration": round(flow_duration, 2),
                "Packet Length Mean": round(avg_len, 2),
                "Packet Length Std": round(pd.Series(packet_lengths).std(), 2),
                "Packet Length Max": max_len,
                "Packet Length Min": min_len,
                "Flow Packets/s": round(flow_packets_sec, 2)
            }])

            try:
                features.to_csv(
                    "current_features.csv",
                    index=False
                )

                print("\n📊 LIVE FEATURES GENERATED")
                print(features)

            except Exception as e:
                print("❌ CSV Save Error:", e)

            packet_lengths.clear()
            start_time = current_time

sniff(
    iface="Wi-Fi",
    prn=process,
    store=False
)
