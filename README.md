# Iran IP List Processor

This Python script downloads a MikroTik RouterOS script file containing Iranian IP address ranges, processes it, and generates a simplified list of firewall address list entries for use in RouterOS.

## 📌 What It Does

- Fetches data from:
  ```
  https://raw.githubusercontent.com/MrAriaNet/Get-IP-Iran/main/list.rsc
  ```
- Saves IPv4 and IPv6 entries together in `iran_ip_list.txt`. Each address family uses its own RouterOS firewall address list named `Iran`.

## 🛠️ Requirements

- Python 3.6+
- `requests` library

You can install the required package using:

```bash
pip install requests
```

## 🚀 How to Use

Run the script from the repository directory.

```bash
python getIranIpsForMicrotik.py
```

## 📂 Output Example

```
/ip firewall address-list
add address=2.57.3.0/24 list=Iran
/ipv6 firewall address-list
add address=2001:678:b0::/46 list=Iran
```
