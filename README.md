#  ShadowCheck OSINT Toolkit

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![Status](https://img.shields.io/badge/Status-Active-success)
![Platform](https://img.shields.io/badge/Platform-Windows-lightgrey)

> Educational OSINT & reconnaissance toolkit built with CustomTkinter GUI.

$$$$$$$$$

##  Overview

ShadowCheck is a graphical OSINT toolkit designed for educational cybersecurity research.

It combines multiple reconnaissance modules into one clean interface.

$$$$$$$$$

##  Modules

### 👤 Username Search
Search across 30+ platforms including:
- GitHub
- Telegram
- Reddit
- Instagram
- TryHackMe
- HackTheBox
- Steam
- VK
- And more...

Automatically generates report files.

$$$$$$$$$

###  Email Leak Check
Checks public breach data sources.

$$$$$$$$$

###  Google Dork Generator
Generate advanced search queries:
- Admin panels
- PDF & documents
- Config files
- SQL error exposure

$$$$$$$$$

###  Network Recon
- WHOIS lookup
- DNS records (A, MX, NS, TXT, AAAA)
- Shodan InternetDB integration
- IP geolocation
- Full recon mode

$$$$$$$$$

###  Directory Scanner
Basic directory enumeration with:
- 200 / 301 / 302 / 403 detection
- Live progress bar
- Stop control

$$$$$$$$$

## 🖥️ Interface Preview

<p align="center">
  <img src="preview.png" width="750">
</p>

##  Installation

```bash
git clone https://github.com/AngelHack-dev/ShadowCheck.git
cd ShadowCheck
pip install -r requirements.txt
python shadowcheck.py
