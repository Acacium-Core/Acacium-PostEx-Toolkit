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

def check_system_info():
    """Gathers basic system information for privesc analysis."""
    print("[+] Gathering system information...")
    output = run_command("systeminfo")
    if output:
        print("    System Info (partial):")
        for line in output.splitlines()[:10]: # Print first 10 lines for brevity
            print(f"        {line}")
    else:
        print("    Could not retrieve systeminfo.")
    return output

def check_hotfixes():
    """Lists installed hotfixes for known vulnerabilities."""
    print("[+] Listing installed hotfixes...")
    output = run_command("wmic qfe get Caption,Description,HotFixID,InstalledOn")
    if output:
        print("    Installed Hotfixes:")
        for line in output.splitlines()[1:]: # Skip header
            if line.strip():
                print(f"        {line.strip()}")
    else:
        print("    Could not retrieve hotfix information.")
    return output

def check_unquoted_service_paths():
    """Checks for unquoted service paths that could lead to privilege escalation."""
    print("[+] Checking for unquoted service paths...")
    # This command requires elevated privileges to run effectively
    output = run_command("wmic service get name,displayname,pathname,startmode | findstr /i \"auto\" | findstr /i /v \"c:\\windows\\system32\\\" | findstr /i /v \"\"\" ")
    if output:
        print("    Found potentially vulnerable unquoted service paths:")
        for line in output.splitlines():
            print(f"        {line.strip()}")
    else:
        print("    No unquoted service paths found or accessible (requires elevated privileges).")
    return output

def run(args):
    print("\n--- Running Windows Privilege Escalation Module ---")
    print(f"Arguments received: {args}")

    results = {}
    results['system_info'] = check_system_info()
    results['hotfixes'] = check_hotfixes()
    results['unquoted_service_paths'] = check_unquoted_service_paths()

    print("--- Windows Privilege Escalation Module Finished ---")
    return results

if __name__ == "__main__":
    run([])