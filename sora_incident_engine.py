import pandas as pd
import time
import os

print("🚨 SORA Incident Engine Started")

while True:

    try:

        if not os.path.exists("current_features.csv"):
            print("Waiting for current_features.csv...")
            time.sleep(5)
            continue

        if not os.path.exists("current_connections.csv"):
            print("Waiting for current_connections.csv...")
            time.sleep(5)
            continue

        # Read Files
        features = pd.read_csv("current_features.csv")
        connections = pd.read_csv("current_connections.csv")

        # Latest Records
        feature = features.iloc[-1]
        connection = connections.iloc[-1]

        # Values
        flow_duration = feature["Flow Duration"]
        packet_mean = feature["Packet Length Mean"]
        packet_std = feature["Packet Length Std"]
        packet_max = feature["Packet Length Max"]
        packet_min = feature["Packet Length Min"]
        flow_packets = feature["Flow Packets/s"]

        source_ip = connection["Source IP"]
        destination_ip = connection["Destination IP"]
        protocol = connection["Protocol"]

        # Threat Logic
        threat = "Normal"
        reason = "No abnormal activity"
        risk = 10
        recommendation = "Continue Monitoring"

        if packet_max > 5000 and flow_packets > 100:
            threat = "Traffic Burst"
            reason = "High packet size and traffic rate"
            risk = 75
            recommendation = "Investigate Host"

        if flow_packets > 300:
            threat = "Possible DDoS"
            reason = "Abnormally high packet rate"
            risk = 92
            recommendation = "Block Source IP"

        # Incident Data
        incident = pd.DataFrame([{
            "Timestamp": pd.Timestamp.now(),
            "Threat Type": threat,
            "Reason": reason,
            "Risk Score": risk,
            "Source IP": source_ip,
            "Destination IP": destination_ip,
            "Protocol": protocol,
            "Recommendation": recommendation
        }])

        incident.to_csv(
            "incident_log.csv",
            mode="a",
            header=not os.path.exists("incident_log.csv"),
            index=False
        )

        print("\n====================================")
        print("🚨 INCIDENT GENERATED")
        print("====================================")
        print("Threat Type :", threat)
        print("Reason      :", reason)
        print("Risk Score  :", str(risk) + "%")
        print("Source IP   :", source_ip)
        print("Destination :", destination_ip)
        print("Protocol    :", protocol)
        print("Action      :", recommendation)
        print("====================================")

        time.sleep(5)

    except Exception as e:
        print("Error:", e)
        time.sleep(5)
