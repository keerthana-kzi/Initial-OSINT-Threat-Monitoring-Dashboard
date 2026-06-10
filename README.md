# OSINT Threat Monitoring Dashboard

## Overview

OSINT Threat Monitoring Dashboard is a Python-based threat intelligence platform built using Streamlit and Pandas. The dashboard monitors threat-related information, classifies threat severity, and generates intelligence reports for analysis.

## Features

- Threat Monitoring Dashboard
- Threat Severity Classification
- Threat Intelligence Reporting
- Data Visualization using Streamlit
- Threat Statistics Dashboard
- CSV-based Threat Feed Analysis

## Technologies Used

- Python
- Streamlit
- Pandas

## Project Structure

```text
OSINT-Threat-Monitoring-Dashboard
│
├── data
│   └── threat_posts.csv
│
├── reports
│   └── intelligence_report.txt
│
├── src
│   ├── app.py
│   ├── analyzer.py
│   └── report_generator.py
│
├── requirements.txt
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/keerthana-kzi/Initial-OSINT-Threat-Monitoring-Dashboard.git
```

Navigate to the project:

```bash
cd Initial-OSINT-Threat-Monitoring-Dashboard
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Running the Application

Navigate to the src folder:

```bash
cd src
```

Run Streamlit:

```bash
streamlit run app.py
```

## Dashboard Capabilities

- Displays threat intelligence data
- Identifies potential threats
- Classifies severity levels
- Generates intelligence reports
- Visualizes threat information

## Sample Threat Categories

- Ransomware
- Malware
- Phishing
- Data Breach
- Cyber Attack

## Future Enhancements

- Reddit API Integration
- Live Threat Feed Collection
- Sentiment Analysis
- PDF Report Generation
- IOC Tracking
- Threat Intelligence Automation

## Author

Keerthana M

GitHub:
https://github.com/keerthana-kzi
