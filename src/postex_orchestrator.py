import argparse
import importlib
import os
import platform

def load_module(os_type, module_name):
    """Dynamically loads a post-exploitation module based on OS type."""
    try:
        # Modules will be in src/linux/ or src/windows/
        module = importlib.import_module(f"src.{os_type}.{module_name}")
        return module
    except ImportError:
        print(f"Error: Module '{module_name}' for {os_type} not found.")
        return None

def get_os_type(target_os=None):
    """Determines the OS type, either from argument or local system."""
    if target_os:
        if target_os.lower() in ["windows", "win"]:
            return "windows"
        elif target_os.lower() in ["linux", "lin"]:
            return "linux"
        else:
            print(f"Warning: Unknown target OS '{target_os}'. Defaulting to local OS.")

    # Determine local OS
    system = platform.system()
    if system == "Windows":
        return "windows"
    elif system == "Linux":
        return "linux"
    else:
        print(f"Warning: Unsupported local OS '{system}'. Please specify target OS.")
        return None

def main():
    parser = argparse.ArgumentParser(description="Acacium Post-Exploitation Orchestrator")
    parser.add_argument("module", help="Name of the module to execute (e.g., privesc, creddump)")
    parser.add_argument("--target-os", help="Target operating system (windows/linux). If not specified, attempts to detect local OS.")
    parser.add_argument("--args", nargs=argparse.REMAINDER, help="Arguments to pass to the module")
    args = parser.parse_args()

    os_type = get_os_type(args.target_os)
    if not os_type:
        return

    module = load_module(os_type, args.module)
    if module and hasattr(module, 'run'):
        print(f"Executing module: {args.module} for {os_type} target.")
        module.run(args.args)
    else:
        print(f"Module '{args.module}' for {os_type} target does not have a 'run' function or could not be loaded.")

if __name__ == "__main__":
    main()
