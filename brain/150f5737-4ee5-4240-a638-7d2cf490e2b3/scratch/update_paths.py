import os
import json

base_path = r"c:\Users\HP\Pair-Trading--ML-TI-\notebooks\Without clustering"
files = ["daily_pair_trade.ipynb", "weekly_pair_trade.ipynb", "monthly_pair_trade.ipynb"]
old_path = "/Users/vedantgupta/Documents/project /summer project(finance)/Pair-Trading--ML-TI-/"
new_path = "../../"

for file_name in files:
    full_path = os.path.join(base_path, file_name)
    if os.path.exists(full_path):
        with open(full_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        new_content = content.replace(old_path, new_path)
        
        with open(full_path, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Updated {file_name}")
    else:
        print(f"File {file_name} not found")
