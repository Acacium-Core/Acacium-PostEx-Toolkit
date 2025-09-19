import subprocess
import os

def run_command(command, check=False):
    """Helper to run shell commands and return output, with optional error checking."""
    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True, check=check)
        if check and result.returncode != 0:
            print(f"Command failed: {command}\nStderr: {result.stderr.strip()}")
        return result.stdout.strip()
    except Exception as e:
        return f"Error executing command '{command}': {e}"

def check_logged_in_users():
    """Lists currently logged-in users."""
    print("[+] Checking logged-in users...")
    output_w = run_command("w")
    output_who = run_command("who")
    if output_w:
        print("    'w' command output:")
        print(f"        {output_w}")
    if output_who:
        print("    'who' command output:")
        print(f"        {output_who}")
    return {"w": output_w, "who": output_who}

def check_ssh_config():
    """Checks for SSH configurations and known hosts."""
    print("[+] Checking SSH configurations and known hosts...")
    home_dir = os.path.expanduser("~")
    ssh_dir = os.path.join(home_dir, ".ssh")
    if os.path.exists(ssh_dir):
        print(f"    Contents of {ssh_dir}:")
        output = run_command(f"ls -la {ssh_dir}")
        print(f"        {output}")
        # Check known_hosts
        known_hosts_path = os.path.join(ssh_dir, "known_hosts")
        if os.path.exists(known_hosts_path):
            content = run_command(f"cat {known_hosts_path}")
            if content:
                print(f"    {known_hosts_path} content:")
                print(f"        {content}")
    else:
        print("    .ssh directory not found.")
    return output

def check_nfs_samba_shares():
    """Checks for mounted NFS or Samba shares."""
    print("[+] Checking for mounted NFS/Samba shares...")
    nfs_output = run_command("mount -t nfs")
    samba_output = run_command("mount -t cifs")
    if nfs_output:
        print("    Found NFS shares:")
        print(f"        {nfs_output}")
    if samba_output:
        print("    Found Samba (CIFS) shares:")
        print(f"        {samba_output}")
    if not nfs_output and not samba_output:
        print("    No NFS or Samba shares found.")
    return {"nfs": nfs_output, "samba": samba_output}

def check_network_connections_internal():
    """Checks for active network connections to internal IP ranges."""
    print("[+] Checking for active network connections to internal IP ranges...")
    # Common private IP ranges
    private_ip_ranges = ["10.", "172.16.", "172.17.", "172.18.", "172.19.", "172.20.", "172.21.", "172.22.", "172.23.", "172.24.", "172.25.", "172.26.", "172.27.", "172.28.", "172.29.", "172.30.", "172.31.", "192.168."]
    output = run_command("ss -tulnp") # -p to show process
    if output:
        print("    Active connections (filtered for private IPs):")
        for line in output.splitlines():
            for ip_range in private_ip_ranges:
                if ip_range in line:
                    print(f"        {line}")
                    break # Only print once per line
    else:
        print("    Could not retrieve active connections.")
    return output

def run(args):
    print("\n--- Running Linux Lateral Movement Module ---")
    print(f"Arguments received: {args}")

    results = {}
    results['logged_in_users'] = check_logged_in_users()
    results['ssh_config'] = check_ssh_config()
    results['nfs_samba_shares'] = check_nfs_samba_shares()
    results['network_connections_internal'] = check_network_connections_internal()

    print("--- Linux Lateral Movement Module Finished ---")
    return results

if __name__ == "__main__":
    run([])
