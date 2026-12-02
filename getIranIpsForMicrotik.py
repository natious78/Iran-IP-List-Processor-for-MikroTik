import re
from ipaddress import ip_network

import requests

# URL of the .rsc file
url = "https://raw.githubusercontent.com/MrAriaNet/Get-IP-Iran/main/list.rsc"

# Output file path
output_file = "iran_ip_list.txt"

# The upstream script wraps each add command in a RouterOS error handler.
address_entry = re.compile(r"^\s*:do\s*\{\s*add\s+address=([^\s}]+)\s+list=")


def process_rsc_content(content):
    entries = {4: [], 6: []}
    for line in content.splitlines():
        match = address_entry.match(line)
        if not match:
            continue
        address = match.group(1)
        try:
            version = ip_network(address, strict=False).version
        except ValueError:
            continue
        entries[version].append(f"add address={address} list=Iran")
    return entries


def main():
    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()  # Raise error if request failed

        entries = process_rsc_content(response.text)
        if not any(entries.values()):
            raise ValueError("No IP addresses found in the downloaded file")

        with open(output_file, "w", encoding="utf-8") as f:
            for version, menu in ((4, "/ip"), (6, "/ipv6")):
                if entries[version]:
                    f.write(f"{menu} firewall address-list\n")
                    for line in entries[version]:
                        f.write(line + "\n")

        print(f"Saved {len(entries[4])} IPv4 and {len(entries[6])} IPv6 entries to {output_file}")

    except requests.RequestException as e:
        print(f"Failed to fetch the file: {e}")

if __name__ == "__main__":
    main()
