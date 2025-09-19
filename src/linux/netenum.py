import subprocess
import re

def run_command(command, check=False):
    """Helper to run shell commands and return output, with optional error checking."""
    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True, check=check)
        if check and result.returncode != 0:
            print(f"Command failed: {command}\nStderr: {result.stderr.strip()}")
        return result.stdout.strip()
    except Exception as e:
        return f"Error executing command '{command}': {e}"

def list_network_interfaces():
    """Lists active network interfaces and their IP addresses."""
    print("[+] Listing network interfaces...")
    output = run_command("ip -a")
    if output:
        print("    Network Interfaces:")
        print(f"        {output}")
    else:
        print("    Could not retrieve network interface information.")
    return output

def display_routing_table():
    """Displays the IP routing table."""
    print("[+] Displaying IP routing table...")
    output = run_command("ip r")
    if output:
        print("    Routing Table:")
        print(f"        {output}")
    else:
        print("    Could not retrieve routing table information.")
    return output

def list_active_connections():
    """Lists active network connections (TCP/UDP, listening/established)."""
    print("[+] Listing active network connections...")
    output = run_command("ss -tuln") # -t (TCP), -u (UDP), -l (listening), -n (numeric)
    if output:
        print("    Active Connections:")
        print(f"        {output}")
    else:
        print("    Could not retrieve active connections.")
    return output

def check_arp_cache():
    """Checks the ARP cache for recently resolved IPs."""
    print("[+] Checking ARP cache...")
    output = run_command("arp -a")
    if output:
        print("    ARP Cache:")
        print(f"        {output}")
    else:
        print("    Could not retrieve ARP cache.")
    return output

def discover_local_subnet_hosts():
    """Attempts to discover hosts on the local subnet using nmap (if available)."""
    print("[+] Attempting to discover hosts on local subnet (requires nmap)...")
    # Get primary IP address and subnet
    ip_output = run_command("ip -4 a show scope global | grep inet | awk '{print $2}' | head -n 1")
    if ip_output:
        # Extract IP and CIDR
        match = re.search(r"(\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})/(\d{1,2})", ip_output)
        if match:
            ip_address = match.group(1)
            cidr = match.group(2)
            subnet = f"{ip_address}/{cidr}"
            print(f"    Detected local subnet: {subnet}")
            nmap_output = run_command(f"nmap -sn {subnet} 2>/dev/null")
            if nmap_output:
                print("    Nmap scan results:")
                print(f"        {nmap_output}")
            else:
                print("    Nmap not found or scan failed.")
            return nmap_output
        else:
            print("    Could not parse IP address and subnet.")
    else:
        print("    Could not determine local IP address.")
    return None

def run(args):
    print("\n--- Running Linux Network Enumeration Module ---")
    print(f"Arguments received: {args}")

    results = {}
    results['network_interfaces'] = list_network_interfaces()
    results['routing_table'] = display_routing_table()
    results['active_connections'] = list_active_connections()
    results['arp_cache'] = check_arp_cache()
    results['local_subnet_hosts'] = discover_local_subnet_hosts()

    print("--- Linux Network Enumeration Module Finished ---")
    return results

if __name__ == "__main__":
    run([])
