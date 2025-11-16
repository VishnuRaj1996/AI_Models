import os
from datetime import datetime

def setup_log_folder():
    os.makedirs("logs", exist_ok=True)
    filename = f"logs/chatlog_{datetime.now().strftime('%Y%m%d')}.txt"
    return filename

def log_interaction(query, response, source="document"):
    log_file = setup_log_folder()
    with open(log_file, "a", encoding="utf-8") as f:
        f.write("\n" + "="*80 + "\n")
        f.write(f"Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"Source: {source}\n")
        f.write(f"Query: {query}\n")
        f.write(f"Response:\n{response}\n")
