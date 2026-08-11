# Safety & Ethics

This project generates real TCP SYN-flood traffic. Follow these rules:

- **Isolated network only.** Run everything on a VMware **host-only** network so
  traffic can never reach the internet or any real system.
- **Only target machines you own.** The test script (`syn_test.py`) targets a VM
  you control in your own lab. Point it at nothing else.
- **The script refuses non-private IPs** and requires an explicit, limited
  duration, so a test always stops on its own.
- **Do not use these techniques outside this lab.** Launching a SYN flood against
  systems you do not own is illegal in most countries.

This repository is for educational use in a controlled intrusion-detection lab.
