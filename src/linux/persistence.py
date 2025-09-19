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

def check_cron_jobs():
    """Checks for existing cron jobs."""
    print("[+] Checking cron jobs...")
    output = run_command("crontab -l 2>/dev/null")
    if output and "no crontab for" not in output:
        print("    Found cron jobs:")
        print(f"        {output}")
    else:
        print("    No user cron jobs found.")
    # Check system-wide cron jobs
    print("    Checking system-wide cron directories...")
    system_cron_dirs = ["/etc/cron.d", "/etc/cron.hourly", "/etc/cron.daily", "/etc/cron.weekly", "/etc/cron.monthly"]
    for cron_dir in system_cron_dirs:
        if os.path.exists(cron_dir):
            files = run_command(f"ls -l {cron_dir}")
            if files:
                print(f"        {cron_dir}:\n{files}")
    return output

def check_rc_local():
    """Checks /etc/rc.local for persistence."""
    print("[+] Checking /etc/rc.local...")
    if os.path.exists("/etc/rc.local"):
        content = run_command("cat /etc/rc.local 2>/dev/null")
        if content:
            print("    /etc/rc.local content:")
            print(f"        {content}")
        else:
            print("    /etc/rc.local exists but could not be read.")
    else:
        print("    /etc/rc.local does not exist.")
    return content

def check_systemd_services():
    """Checks for custom systemd services."""
    print("[+] Checking for custom systemd services...")
    # List user-level services
    user_services = run_command("systemctl --user list-unit-files --type=service --state=enabled 2>/dev/null")
    if user_services:
        print("    User-level enabled systemd services:")
        print(f"        {user_services}")
    # List system-level services (requires root)
    system_services = run_command("systemctl list-unit-files --type=service --state=enabled 2>/dev/null")
    if system_services:
        print("    System-level enabled systemd services (requires root):")
        print(f"        {system_services}")
    return {"user": user_services, "system": system_services}

def check_bashrc_profile():
    """Checks .bashrc and .profile for suspicious entries."""
    print("[+] Checking .bashrc and .profile...")
    home_dir = os.path.expanduser("~")
    bashrc_path = os.path.join(home_dir, ".bashrc")
    profile_path = os.path.join(home_dir, ".profile")

    if os.path.exists(bashrc_path):
        content = run_command(f"cat {bashrc_path} 2>/dev/null")
        if content:
            print(f"    {bashrc_path} content (last 10 lines):")
            print(f"        {content.splitlines()[-10:]}")
    if os.path.exists(profile_path):
        content = run_command(f"cat {profile_path} 2>/dev/null")
        if content:
            print(f"    {profile_path} content (last 10 lines):")
            print(f"        {content.splitlines()[-10:]}")
    return {"bashrc": bashrc_path, "profile": profile_path}

def run(args):
    print("\n--- Running Linux Persistence Module ---")
    print(f"Arguments received: {args}")

    results = {}
    results['cron_jobs'] = check_cron_jobs()
    results['rc_local'] = check_rc_local()
    results['systemd_services'] = check_systemd_services()
    results['bashrc_profile'] = check_bashrc_profile()

    print("--- Linux Persistence Module Finished ---")
    return results

if __name__ == "__main__":
    run([])
