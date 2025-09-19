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

def list_logged_on_users():
    """Lists users currently logged on to the system."""
    print("[+] Listing logged-on users...")
    output = run_command("query user")
    if output:
        print("    Logged-on users:")
        print(f"        {output}")
    else:
        print("    No users logged on or could not retrieve information.")
    return output

def check_network_shares():
    """Checks for network shares on the system."""
    print("[+] Checking network shares...")
    output_net_share = run_command("net share")
    output_wmic_share = run_command("wmic share get Name,Path,Status")
    if output_net_share:
        print("    'net share' output:")
        print(f"        {output_net_share}")
    if output_wmic_share:
        print("    'wmic share' output:")
        print(f"        {output_wmic_share}")
    if not output_net_share and not output_wmic_share:
        print("    No network shares found.")
    return {"net_share": output_net_share, "wmic_share": output_wmic_share}

def check_rdp_sessions():
    """Checks for active RDP sessions."""
    print("[+] Checking for active RDP sessions...")
    output = run_command("qwinsta")
    if output and "No User Session for" not in output:
        print("    Active RDP sessions:")
        print(f"        {output}")
    else:
        print("    No active RDP sessions found.")
    return output

def check_active_network_connections_internal():
    """Checks for active network connections to internal IP ranges."""
    print("[+] Checking for active network connections to internal IP ranges...")
    # Common private IP ranges
    private_ip_patterns = [
        r"10\.\d{1,3}\.\d{1,3}\.\d{1,3}",
        r"172\.(1[6-9]|2[0-9]|3[0-1])\.\d{1,3}\.\d{1,3}",
        r"192\.168\.\d{1,3}\.\d{1,3}"
    ]
    output = run_command("netstat -ano")
    if output:
        print("    Active connections (filtered for private IPs):")
        found_connections = []
        for line in output.splitlines():
            for pattern in private_ip_patterns:
                if re.search(pattern, line):
                    found_connections.append(line)
                    break
        if found_connections:
            for conn in found_connections:
                print(f"        {conn}")
        else:
            print("    No active connections to private IP ranges found.")
    else:
        print("    Could not retrieve active connections.")
    return output

def run(args):
    print("\n--- Running Windows Lateral Movement Module ---")
    print(f"Arguments received: {args}")

    results = {}
    results['logged_on_users'] = list_logged_on_users()
    results['network_shares'] = check_network_shares()
    results['rdp_sessions'] = check_rdp_sessions()
    results['active_network_connections_internal'] = check_active_network_connections_internal()

    print("--- Windows Lateral Movement Module Finished ---")
    return results

if __name__ == "__main__":
    run([])
