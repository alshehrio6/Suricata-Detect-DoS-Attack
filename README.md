# Suricata DDoS Detection

## Overview

This project demonstrates how Suricata can be used as an Intrusion Detection System (IDS) to detect DDoS attacks in a network environment.

The project was implemented in a virtual lab environment where network traffic was generated and monitored using Suricata. The purpose of the project was to observe how Suricata detects suspicious or malicious traffic and generates alerts.

## Tools Used

- Suricata
- Kali Linux
- Ubuntu Linux
- VMware
- Network Security Tools

## Project Implementation

Suricata was installed and configured on the monitoring system.

The network interfaces and Suricata configuration were prepared to monitor network traffic.

Traffic was then generated from another machine to simulate a DDoS attack.

Suricata monitored the traffic and generated alerts when suspicious activity was detected.

The generated alerts and network activity were observed to confirm that the attack could be detected successfully.

## Screenshots

The screenshots included in this repository show the main steps of the project, including:

- Virtual machine configuration
- Network configuration
- Suricata installation and setup
- Suricata configuration
- Attack simulation
- Network traffic monitoring
- Detection alerts
- Results of the experiment

## Result

The experiment demonstrated that Suricata can monitor network traffic and successfully detect SYN flood traffic.

During the attack simulation, Suricata generated alerts for the suspicious SYN packets, confirming that the custom detection rules were working correctly.

This project demonstrates the practical use of Suricata as an Intrusion Detection System (IDS) for detecting network attacks.
