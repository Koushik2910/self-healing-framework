import json
import os
from datetime import datetime

LOG_FILE = "healing_log.json"

def log_healing(test_name, site, old_selector, new_selector, 
                confidence, action, rerun_status):
    entry = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "test_name": test_name,
        "site": site,
        "old_selector": old_selector,
        "new_selector": new_selector,
        "ai_confidence": confidence,
        "action": action,
        "rerun_status": rerun_status
    }
    
    logs = []
    if os.path.exists(LOG_FILE):
        with open(LOG_FILE, "r") as f:
            try:
                logs = json.load(f)
            except:
                logs = []
    
    logs.append(entry)
    
    with open(LOG_FILE, "w") as f:
        json.dump(logs, f, indent=2)
    
    print(f"\n{'='*50}")
    print(f"[HEALING LOG ENTRY]")
    print(f"Test     : {test_name}")
    print(f"Site     : {site}")
    print(f"Old      : {old_selector}")
    print(f"New      : {new_selector}")
    print(f"Confidence: {confidence}/10")
    print(f"Action   : {action}")
    print(f"Status   : {rerun_status}")
    print(f"{'='*50}\n")

def get_all_logs():
    if os.path.exists(LOG_FILE):
        with open(LOG_FILE, "r") as f:
            return json.load(f)
    return []