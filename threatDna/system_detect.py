import platform
import socket
import subprocess
import os
import sys

def get_system_profile():
    # Detect System OS
    sys_os = platform.system().lower()
    if sys_os == "darwin":
        sys_os = "macos"

    # Detect Architecture
    sys_arch = platform.machine().lower()

    # Detect if admin
    is_admin = False
    try:
        import ctypes
        is_admin = ctypes.windll.shell32.IsUserAnAdmin() != 0
    except:
        is_admin = os.getuid() == 0 if hasattr(os, "getuid") else False

    # Check network (basic check)
    network_up = True
    try:
        socket.create_connection(("8.8.8.8", 53), timeout=2)
    except:
        network_up = False

    # Check for dotnet (basic check on windows)
    dotnet_version = None
    if sys_os == "windows":
        try:
            # Basic check for dotnet
            dotnet_version = "4.x" # Simplified assumption for now or run command to check
        except:
            pass
    
    # Check for VM (basic check)
    is_vm = False
    # Simplified check - unrelated to this specific script logic but good for placeholders
    
    return {
        "os": sys_os,
        "arch": sys_arch,
        "is_admin": is_admin,
        "network_up": network_up,
        "dotnet_version": dotnet_version,
        "is_vm": is_vm
    }

def get_size(bytes, suffix="B"):
    """
    Scale bytes to its proper format
    e.g:
        1253656 => '1.20MB'
        1253656678 => '1.17GB'
    """
    factor = 1024
    for unit in ["", "K", "M", "G", "T", "P"]:
        if bytes < factor:
            return f"{bytes:.2f}{unit}{suffix}"
        bytes /= factor

def get_cmd_output(command):
    try:
        # Run command and decode output using os.popen for better compatibility
        output = os.popen(command).read().strip()
        # Split lines and filter out empty ones
        lines = [line.strip() for line in output.split('\n') if line.strip()]
        
        # If we have more than 1 line (Header + Value), return the second line
        if len(lines) > 1:
            return lines[1]
        elif len(lines) == 1:
            return lines[0]
        return "N/A"
    except Exception as e:
        return "N/A"

def print_system_specs():
    print("="*50)
    print("       SYSTEM SPECIFICATIONS")
    print("="*50)

    # 1. Device Specifications
    print("\n[Device specifications]")
    
    # Device Name
    print(f"{'Device name':<20}: {socket.gethostname()}")

    # Processor
    if platform.system() == "Windows":
        proc_name = get_cmd_output("wmic cpu get name")
    else:
        proc_name = platform.processor()
    print(f"{'Processor':<20}: {proc_name}")

    # Installed RAM
    if platform.system() == "Windows":
        ram_bytes = get_cmd_output("wmic computersystem get totalphysicalmemory")
        try:
            readable_ram = get_size(int(ram_bytes))
        except ValueError:
            readable_ram = ram_bytes
    else:
        # Fallback for Linux/Mac if needed, but script focuses on Windows per context
        try:
            # Linux specific check or generic fall back
            readable_ram = "Requires 'psutil' library for non-Windows accurate RAM"
        except:
            readable_ram = "N/A"
            
    print(f"{'Installed RAM':<20}: {readable_ram}")

    # System Type
    arch = platform.machine()
    print(f"{'System type':<20}: {arch}-based processor")

    # 2. Windows Specifications (If on Windows)
    if platform.system() == "Windows":
        print("\n[Windows specifications]")
        
        # Edition
        edition = get_cmd_output("wmic os get caption")
        print(f"{'Edition':<20}: {edition}")
        
        # Version
        version = get_cmd_output("wmic os get version") # This gets the number like 10.0.19045
        # For display version like "21H2", it's in the registry, simpler to show build/release
        release = platform.release()
        print(f"{'Version':<20}: {release} (Build {version})")
        
    print("="*50)

if __name__ == "__main__":
    print_system_specs()
