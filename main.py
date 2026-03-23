import sys
import os

# Ensure the current directory is in sys.path
sys.path.append(os.getcwd())

try:
    from threatDna.system_detect import get_system_profile
    from threatDna.indexer       import index_samples, save_catalog
    from threatDna.analyzer     import analyze_catalog
    from threatDna.matcher       import run_matcher
    from threatDna.reporter      import print_report
except ImportError as e:
    print(f"Import Error: {e}")
    # Fallback to lowercase if that was the issue
    try:
        from threatdna.system_detect import get_system_profile
        from threatdna.indexer       import index_samples, save_catalog
        from threatdna.analyzer      import analyze_catalog
        from threatdna.matcher       import run_matcher
        from threatdna.reporter      import print_report
    except ImportError as e2:
        print(f"Import Error Lowercase: {e2}")
        sys.exit(1)

REPO_PATH = "MalwareSourceCode"

print("[1] Fingerprinting system...")
profile = get_system_profile()

print("[2] Indexing samples...")
catalog = index_samples(REPO_PATH)
save_catalog(catalog)

print("[3] Analyzing source files...")
analyze_catalog()

print("[4] Running compatibility matcher...")
results = run_matcher(profile)

print("[5] Generating report...")
print_report(results, top_n=30)