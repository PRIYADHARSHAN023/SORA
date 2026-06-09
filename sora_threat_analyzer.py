import pandas as pd
import time
import os

print("🧠 SORA Threat Analyzer Started")

while True:

    try:

        if not os.path.exists("current_features.csv"):
            print("Waiting for current_features.csv...")
            time.sleep(3)
            continue

        data = pd.read_csv("current_features.csv")

        flow_duration = float(data["Flow Duration"][0])
        mean_len = float(data["Packet Length Mean"][0])
        std_len = float(data["Packet Length Std"][0])
        max_len = float(data["Packet Length Max"][0])
        min_len = float(data["Packet Length Min"][0])
        packets_sec = float(data["Flow Packets/s"][0])

        threat = "Normal"
        reason = "No abnormal activity"
        risk = 10
        recommendation = "Continue Monitoring"

        # DDoS
        if packets_sec > 200:

            threat = "Possible DDoS"
            reason = "Flow Packets/s extremely high"
            risk = 92
            recommendation = "Block source IP"

        # Large traffic burst
        elif max_len > 4000:

            threat = "Traffic Burst"
            reason = "Packet Length Max unusually high"
            risk = 75
            recommendation = "Investigate Host"

        # Suspicious encrypted transfer
        elif mean_len > 1000:

            threat = "Suspicious Encrypted Traffic"
            reason = "Packet Length Mean unusually high"
            risk = 80
            recommendation = "Deep Packet Inspection"

        print("\n====================================")
        print("🚨 SORA INCIDENT REPORT")
        print("====================================")
        print("Threat Type :", threat)
        print("Reason      :", reason)
        print("Risk Score  :", str(risk) + "%")

        print("\n📊 LIVE STATS")
        print("Flow Duration      :", flow_duration)
        print("Packet Mean Length :", mean_len)
        print("Packet Std Dev     :", std_len)
        print("Packet Max Length  :", max_len)
        print("Packet Min Length  :", min_len)
        print("Flow Packets/s     :", packets_sec)

        print("\nRecommendation :", recommendation)
        print("====================================")

        time.sleep(5)

    except Exception as e:

        print("Error:", e)
        time.sleep(3)
