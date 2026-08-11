# Suricata DoS Detection

## Overview

This project demonstrates how Suricata can be used as an Intrusion Detection System (IDS) to detect a SYN Flood Denial-of-Service (DoS) attack in a virtual network environment.

The lab uses two VMware virtual machines:
- Ubuntu Linux as the target and monitoring machine
- Kali Linux as the attack/testing machine

Suricata monitors the network traffic on Ubuntu, while Kali Linux generates SYN Flood traffic using hping3.

---

## Tools Used

- VMware Workstation
- Ubuntu Linux
- Kali Linux
- Suricata 8.0.6
- hping3
- Custom Suricata Rules
- Linux networking tools

---

## Setup

Ubuntu connectivity was tested, Suricata was installed, and the installation was verified.  
On Kali Linux, hping3 was checked before starting the traffic tests.

![Ubuntu Ping Test](01-ubuntu-ping-test.jpeg)

![Suricata Installation](02-suricata-installation.jpeg)

![hping3 Version](03-kali-hping3-version.jpeg)

---

## Detection Rules

A custom rule file called `detect-dos.rules` was created to detect inbound and outbound TCP SYN Flood traffic.

The rules use SYN flags with a threshold of 5000 packets within 5 seconds.

During setup, the required rules directory had to be created and permissions were handled before the rules could be verified.

![DoS Rule Configuration](04-ddos-rule-config.jpeg)

![Detect DoS Rule File](05-detect-dos-rule-file.jpeg)

![Suricata Rules Folder](06-suricata-rules-folder.jpeg)

---

## Network Configuration

The Ubuntu network interface was `ens33` with the IP address:

`192.168.72.129`

This IP was configured as `HOME_NET` inside `suricata.yaml`.

Network connectivity and configuration were also tested during setup.

![Ubuntu Network Interface](07-ubuntu-network-interface.jpeg)

![Ubuntu Network Test](08-ubuntu-network-test.jpeg)

![Suricata HOME_NET](09-suricata-home-net.jpeg)

---

## Suricata Configuration

The custom `detect-dos.rules` file was added to the `rule-files` section of `suricata.yaml`.

The first configuration test showed that Suricata was looking for rules in:

`/var/lib/suricata/rules`

The custom rule was moved to the correct path and the configuration was tested again.

![Suricata Rule Files](10-suricata-rule-files.jpeg)

![Add Detect DoS Rule](11-add-detect-dos-rule.jpeg)

![Suricata Configuration Test](12-suricata-config-test.jpeg)

![Suricata Default Rule Path](13-suricata-default-rule-path.jpeg)

![Suricata Rules Check](14-suricata-rules-check.jpeg)

![Suricata Configuration Success](15-suricata-config-errors.jpeg)

The final test successfully loaded:
- 1 custom rule file
- 2 rules
- 2 signatures
- 0 failed rules

---

## Connectivity and IDS

Kali Linux used the IP address:

`192.168.72.128`

Kali successfully communicated with the Ubuntu target at:

`192.168.72.129`

Suricata was then started on Ubuntu in IDS mode to monitor the `ens33` interface.

![Kali to Ubuntu Ping](16-kali-to-ubuntu-ping.jpeg)

![Suricata Running](17-suricata-rule-error.jpeg)

---

## SYN Flood Test

Kali Linux generated TCP SYN Flood traffic against port 80 on Ubuntu using hping3:

`sudo timeout 10 hping3 -S -p 80 --flood 192.168.72.129`

At the same time, Suricata alerts were monitored through:

`/var/log/suricata/fast.log`

Suricata detected the SYN Flood traffic and generated the expected alert:

`LOCAL DOS SYN packet flood inbound, Potential DOS`

![DoS Attack Detected](18-ddos-attack-detected.jpeg)

---

## Result

The SYN Flood test was successfully detected by Suricata.

The lab confirmed that:
- Kali and Ubuntu could communicate
- Suricata was correctly configured
- The custom SYN Flood rules were successfully loaded
- hping3 generated the SYN Flood traffic
- Suricata detected the traffic and generated alerts

Suricata was running in IDS mode, so it detected and reported the attack traffic but did not automatically block it.

---

## Conclusion

This project demonstrated the use of Suricata to detect a TCP SYN Flood DoS attack in a VMware virtual lab.

The project included Suricata installation, network configuration, custom rule creation, rule testing, SYN Flood generation using hping3, and monitoring the resulting IDS alerts.
