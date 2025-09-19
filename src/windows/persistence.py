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

def check_run_registry_keys():
    """Checks common Run registry keys for persistence."""
    print("[+] Checking common Run registry keys...")
    run_keys = [
        "HKCU\\Software\\Microsoft\\Windows\\CurrentVersion\\Run",
        "HKCU\\Software\\Microsoft\\Windows\\CurrentVersion\\RunOnce",
        "HKLM\\Software\\Microsoft\\Windows\\CurrentVersion\\Run",
        "HKLM\\Software\\Microsoft\\Windows\\CurrentVersion\\RunOnce",
        "HKLM\\Software\\Microsoft\\Windows\\CurrentVersion\\RunServices",
        "HKLM\\Software\\Microsoft\\Windows\\CurrentVersion\\RunServicesOnce"
    ]
    found_entries = {}
    for key in run_keys:
        output = run_command(f"reg query \"{key}\"")
        if output and "ERROR" not in output:
            print(f"    Found entries in {key}:")
            print(f"        {output}")
            found_entries[key] = output
    if not found_entries:
        print("    No entries found in common Run registry keys.")
    return found_entries

def check_startup_folders():
    """Checks common Startup folders for persistence."""
    print("[+] Checking Startup folders...")
    startup_folders = [
        os.path.expanduser("~\\AppData\\Roaming\\Microsoft\\Windows\\Start Menu\\Programs\\Startup"),
        "C:\\ProgramData\\Microsoft\\Windows\\Start Menu\\Programs\\Startup"
    ]
    found_files = {}
    for folder in startup_folders:
        if os.path.exists(folder):
            files = run_command(f"dir /b \"{folder}\"")
            if files:
                print(f"    Found files in {folder}:")
                print(f"        {files}")
                found_files[folder] = files
    if not found_files:
        print("    No files found in common Startup folders.")
    return found_files

def check_scheduled_tasks():
    """Checks for scheduled tasks."""
    print("[+] Checking scheduled tasks...")
    output = run_command("schtasks /query /fo LIST /v")
    if output and "No tasks are currently running" not in output:
        print("    Found scheduled tasks:")
        print(f"        {output}")
    else:
        print("    No scheduled tasks found.")
    return output

def check_services():
    """Checks for suspicious services."""
    print("[+] Checking services...")
    output = run_command("wmic service get Caption,Name,PathName,StartMode,State /format:list")
    if output:
        print("    Found services:")
        print(f"        {output}")
    else:
        print("    No services found.")
    return output

def run(args):
    print("\n--- Running Windows Persistence Module ---")
    print(f"Arguments received: {args}")

    results = {}
    results['run_registry_keys'] = check_run_registry_keys()
    results['startup_folders'] = check_startup_folders()
    results['scheduled_tasks'] = check_scheduled_tasks()
    results['services'] = check_services()

    print("--- Windows Persistence Module Finished ---")
    return results

if __name__ == "__main__":
    run([])
