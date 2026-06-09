SORA - Real Time Network Threat Detection System

========================================
SYSTEM REQUIREMENTS
===================

Operating System:

* Windows 10 / Windows 11

Software Required:

1. Python 3.12
2. Wireshark
3. Npcap (Installed along with Wireshark)

Minimum RAM:

* 4 GB

Recommended RAM:

* 8 GB or Above

========================================
STEP 1 - INSTALL PYTHON
=======================

Download Python:

https://www.python.org/downloads/

During installation:

✓ Add Python to PATH

Verify Installation:

Open Command Prompt

Command:

python --version

Expected Output:

Python 3.12.x

========================================
STEP 2 - INSTALL WIRESHARK
==========================

Download Wireshark:

https://www.wireshark.org/download.html

During Installation:

✓ Install Npcap
✓ Install WinPcap Compatibility

After installation restart the system.

========================================
STEP 3 - INSTALL REQUIRED PYTHON LIBRARIES
==========================================

Open Command Prompt

Run:

pip install pandas

pip install numpy

pip install scapy

pip install scikit-learn

pip install joblib

OR

pip install pandas numpy scapy scikit-learn joblib

Verify:

pip list

========================================
STEP 4 - COPY PROJECT FILES
===========================

Create Folder:

Desktop\SORA

Place the following files inside:

sora_live_capture.py

sora_feature_engine.py

sora_threat_analyzer.py

sora_incident_engine.py

sora_realtime_model.pkl

========================================
STEP 5 - OPEN PROJECT FOLDER
============================

Open Command Prompt

Run:

cd %USERPROFILE%\OneDrive\Desktop\SORA

If SORA is not inside OneDrive:

cd Desktop\SORA

Verify:

dir

All project files should be visible.

========================================
STEP 6 - RUN LIVE PACKET CAPTURE
================================

Open Command Prompt Window 1

Run:

cd %USERPROFILE%\OneDrive\Desktop\SORA

python sora_live_capture.py

Expected Output:

SORA Live Capture Started

Packets will start appearing.

Do NOT close this window.

========================================
STEP 7 - RUN FEATURE ENGINE
===========================

Open Command Prompt Window 2

Run:

cd %USERPROFILE%\OneDrive\Desktop\SORA

python sora_feature_engine.py

Expected Output:

LIVE FEATURES GENERATED

Every 5 seconds network statistics will be generated.

Do NOT close this window.

========================================
STEP 8 - RUN THREAT ANALYZER
============================

Open Command Prompt Window 3

Run:

cd %USERPROFILE%\OneDrive\Desktop\SORA

python sora_threat_analyzer.py

Expected Output:

SORA INCIDENT REPORT

Threat Type

Risk Score

Recommendation

Do NOT close this window.

========================================
STEP 9 - RUN INCIDENT ENGINE
============================

Open Command Prompt Window 4

Run:

cd %USERPROFILE%\OneDrive\Desktop\SORA

python sora_incident_engine.py

Expected Output:

INCIDENT GENERATED

Source IP

Destination IP

Protocol

Action

Do NOT close this window.

========================================
STEP 10 - GENERATE NETWORK TRAFFIC
==================================

Open:

Google Chrome

Visit:

YouTube

Google

Wikipedia

Speedtest

Download any file

Watch videos

Browse websites

This will generate network traffic.

========================================
EXPECTED OUTPUT
===============

Window 1:

Live Packets

Window 2:

Live Features

Window 3:

Threat Reports

Window 4:

Incident Reports

========================================
STOPPING THE SYSTEM
===================

Press:

CTRL + C

In each command prompt window.

========================================
TROUBLESHOOTING
===============

Problem:

ModuleNotFoundError

Solution:

Install missing library using pip.

---

Problem:

Permission Denied

Solution:

Close Excel or CSV files that are currently open.

---

Problem:

No packets captured

Solution:

Run Command Prompt as Administrator.

Verify Wireshark and Npcap installation.

---

Problem:

current_features.csv not found

Solution:

Start sora_feature_engine.py before starting threat analyzer.

========================================
PROJECT FLOW
============

Network Traffic
↓
Live Packet Capture
↓
Feature Extraction
↓
Threat Analysis
↓
Incident Generation
↓
Incident Logging

========================================
PROJECT NAME
============

SORA

Real-Time AI Based Network Threat Detection and Incident Analysis System
