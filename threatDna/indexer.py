import os
import hashlib
import json
from pathlib import Path

# Maps top-level folder -> target OS
PLATFORM_MAP = {
    "Win32":         "Windows",
    "LegacyWindows": "Windows",
    "Linux":         "Linux",
    "Android":       "Android",
    "MacOS":         "macOS",
    "Java":          "Cross-platform",
    "Javascript":    "Cross-platform",
    "PHP":           "Cross-platform",
    "Python":        "Cross-platform",
    "Ruby":          "Cross-platform",
    "Perl":          "Cross-platform",
    "MSDOS":         "MS-DOS",
    "Engines":       "Cross-platform",
    "Panel":         "Web",
    "Phishing":      "Web",
    "PointOfSales":  "Windows",
    "Libs":          "Windows",
    "Other":         "Unknown"
}

FAMILY_MAP = {
    "Ransomware":   "Ransomware",
    "Rootkits":     "Rootkit",
    "Botnets":      "Botnet",
    "Stealers":     "Stealer",
    "Backdoors":    "Backdoor",
    "Trojans":      "Trojan",
    "Infectors":    "Infector",
    "Worms":        "Worm",
    "Crypters":     "Crypter",
    "Binders":      "Binder",
    "Exploit":      "Exploit Kit",
    "Mirai":        "Botnet",
    "Phishing":     "Phishing",
    "Keylogger":    "Keylogger",
    "DDoS":         "DDoS Tool",
    "Bootkits":     "Bootkit",
    "Panel":        "C2 Panel",
    "Defacement":   "Defacement"
}

LANG_MAP = {
    ".c":    "C",
    ".cpp":  "C++",
    ".cc":   "C++",
    ".h":    "C/C++ Header",
    ".hpp":  "C++ Header",
    ".py":   "Python",
    ".pl":   "Perl",
    ".rb":   "Ruby",
    ".java": "Java",
    ".js":   "JavaScript",
    ".php":  "PHP",
    ".sh":   "Shell",
    ".bat":  "Batch",
    ".ps1":  "PowerShell",
    ".vbs":  "VBScript",
    ".asm":  "Assembly",
    ".s":    "Assembly",
    ".go":   "Go",
    ".rs":   "Rust",
    ".cs":   "C#",
    ".vb":   "Visual Basic"
}

def infer_family(parts):
    for part in reversed(parts):
        for keyword, family in FAMILY_MAP.items():
            if keyword.lower() in part.lower():
                return family
    return "Unknown"

def index_samples(repo_root: str) -> list:
    catalog = []
    repo_path = Path(repo_root)

    if not repo_path.exists():
        print(f"[!] Repo not found at {repo_root}")
        return catalog

    for file_path in repo_path.rglob("*"):
        if not file_path.is_file():
            continue
        if file_path.name in ("README.md", "logo.png", ".gitignore"):
            continue

        try:
            rel = file_path.relative_to(repo_path)
            parts = rel.parts
            top_folder = parts[0] if parts else "Unknown"
            ext = file_path.suffix.lower()

            platform = PLATFORM_MAP.get(top_folder, "Unknown")
            lang = LANG_MAP.get(ext, "Unknown")
            family = infer_family(parts)

            catalog.append({
                "filename":   file_path.name,
                "path":       str(rel),
                "top_folder": top_folder,
                "platform":   platform,
                "language":   lang,
                "extension":  ext,
                "family":     family,
                "sha256":     "",
                "size_bytes": file_path.stat().st_size
            })
        except Exception:
            pass

    return catalog

def save_catalog(catalog, output_path="output/catalog.json"):
    os.makedirs("output", exist_ok=True)
    with open(output_path, "w") as f:
        json.dump(catalog, f, indent=2)
    print(f"[+] Indexed {len(catalog)} samples -> {output_path}")
LANG_MAP = {
    ".c":   "C",     ".cpp": "C++",   ".asm": "Assembly",
    ".py":  "Python", ".js":  "JavaScript", ".php": "PHP",
    ".rb":  "Ruby",  ".pl":  "Perl",  ".java": "Java",
    ".vbs": "VBScript", ".bat": "Batch", ".ps1": "PowerShell",
    ".sh":  "Shell",
}

def hash_file(path):
    h = hashlib.sha256()
    try:
        with open(path, "rb") as f:
            for chunk in iter(lambda: f.read(8192), b""):
                h.update(chunk)
        return h.hexdigest()
    except:
        return None

def infer_family(parts):
    """Walk path parts and find the best matching malware family."""
    for part in reversed(parts):
        for keyword, family in FAMILY_MAP.items():
            if keyword.lower() in part.lower():
                return family
    return "Unknown"

def index_samples(repo_root: str) -> list:
    catalog = []
    repo_path = Path(repo_root)

    for file_path in repo_path.rglob("*"):
        if not file_path.is_file():
            continue
        if file_path.name in ("README.md", "logo.png", ".gitignore"):
            continue

        # Get relative parts after repo root
        try:
            rel = file_path.relative_to(repo_path)
        except ValueError:
            continue

        parts = list(rel.parts)
        if not parts:
            continue

        ext = file_path.suffix.lower()
        top_folder = parts[0] if parts else "Unknown"

        platform   = PLATFORM_MAP.get(top_folder, "Unknown")
        lang       = LANG_MAP.get(ext, "Unknown")
        family     = infer_family(parts)
        sha256     = hash_file(str(file_path))

        catalog.append({
            "filename":   file_path.name,
            "path":       str(rel),
            "top_folder": top_folder,
            "platform":   platform,
            "language":   lang,
            "extension":  ext,
            "family":     family,
            "sha256":     sha256,
            "size_bytes": file_path.stat().st_size,
        })

    return catalog

def save_catalog(catalog, output_path="output/catalog.json"):
    os.makedirs("output", exist_ok=True)
    with open(output_path, "w") as f:
        json.dump(catalog, f, indent=2)
    print(f"[+] Indexed {len(catalog)} samples → {output_path}")