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
    output = run_command("ipconfig /all")
    if output:
        print("    Network Interfaces:")
        print(f"        {output}")
    else:
        print("    Could not retrieve network interface information.")
    return output

def display_routing_table():
    """Displays the IP routing table."""
    print("[+] Displaying IP routing table...")
    output = run_command("route print")
    if output:
        print("    Routing Table:")
        print(f"        {output}")
    else:
        print("    Could not retrieve routing table information.")
    return output

def list_active_connections():
    """Lists active network connections (TCP/UDP, listening/established)."""
    print("[+] Listing active network connections...")
    output = run_command("netstat -ano") # -a (all), -n (numeric), -o (PID)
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
    """Attempts to discover hosts on the local subnet using ping sweep."""
    print("[+] Attempting to discover hosts on local subnet (ping sweep)...")
    # Get primary IP address and subnet mask
    ip_config_output = run_command("ipconfig")
    ip_match = re.search(r"IPv4 Address[ .]+: (\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})", ip_config_output)
    subnet_match = re.search(r"Subnet Mask[ .]+: (\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})", ip_config_output)

    if ip_match and subnet_match:
        ip_address = ip_match.group(1)
        subnet_mask = subnet_match.group(1)

        # Calculate network address (simplified for /24, more complex for others)
        # For simplicity, assuming a /24 for ping sweep example
        network_prefix = ".".join(ip_address.split('.')[:3])
        print(f"    Detected local network prefix: {network_prefix}.0/24")
        print("    Performing ping sweep (this may take a moment)...")

        # This is a very basic and slow ping sweep.
        # In a real tool, this would be optimized (e.g., multithreading, raw sockets)
        live_hosts = []
        for i in range(1, 255):
            target_ip = f"{network_prefix}.{i}"
            # Ping with 1 packet, 50ms timeout
            ping_output = run_command(f"ping -n 1 -w 50 {target_ip}")
            if "Reply from" in ping_output:
                live_hosts.append(target_ip)
                print(f"        {target_ip} is up.")
        
        if live_hosts:
            print("    Live hosts found on subnet:")
            for host in live_hosts:
                print(f"        - {host}")
        else:
            print("    No live hosts found on subnet.")
        return live_hosts
    else:
        print("    Could not determine local IP address and subnet mask.")
    return None

def run(args):
    print("\n--- Running Windows Network Enumeration Module ---")
    print(f"Arguments received: {args}")

    results = {}
    results['network_interfaces'] = list_network_interfaces()
    results['routing_table'] = display_routing_table()
    results['active_connections'] = list_active_connections()
    results['arp_cache'] = check_arp_cache()
    results['local_subnet_hosts'] = discover_local_subnet_hosts()

    print("--- Windows Network Enumeration Module Finished ---")
    return results

if __name__ == "__main__":
    run([])
