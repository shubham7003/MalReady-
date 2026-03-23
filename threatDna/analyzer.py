import re
import json

# Patterns that hint at runtime/OS requirements inside source code
RUNTIME_HINTS = {
    "requires_admin":  [r"IsUserAnAdmin", r"SE_PRIVILEGE", r"UAC", r"runas"],
    "requires_dotnet": [r"using System", r"\.NET", r"mscorlib"],
    "requires_java":   [r"import java\.", r"public static void main"],
    "requires_python": [r"import os", r"import sys", r"#!/usr/bin/env python"],
    "uses_registry":   [r"RegOpenKey", r"HKEY_", r"regedit"],
    "uses_network":    [r"socket\.", r"connect\(", r"urllib", r"requests\."],
    "uses_persistence":[r"StartupFolder", r"HKCU.*Run", r"crontab", r"systemd"],
    "anti_vm":         [r"vmware", r"VirtualBox", r"IsDebuggerPresent", r"CheckRemoteDebugger"],
}

def analyze_source(entry: dict) -> dict:
    """Read source file and extract behavioral hints."""
    hints = {k: False for k in RUNTIME_HINTS}
    
    try:
        with open(entry["path"], "r", encoding="utf-8", errors="ignore") as f:
            content = f.read()
        
        for hint, patterns in RUNTIME_HINTS.items():
            for pattern in patterns:
                if re.search(pattern, content, re.IGNORECASE):
                    hints[hint] = True
                    break
    except:
        pass
    
    return {**entry, "hints": hints}

def analyze_catalog(catalog_path="output/catalog.json",
                    out_path="output/analyzed.json"):
    with open(catalog_path) as f:
        catalog = json.load(f)
    
    analyzed = []
    for i, entry in enumerate(catalog):
        result = analyze_source(entry)
        analyzed.append(result)
        if i % 100 == 0:
            print(f"[~] Analyzed {i}/{len(catalog)}")
    
    with open(out_path, "w") as f:
        json.dump(analyzed, f, indent=2)
    
    print(f"[+] Analysis complete → {out_path}")
    return analyzed