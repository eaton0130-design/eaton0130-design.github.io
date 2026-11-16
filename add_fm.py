import os
from datetime import datetime

# 自動鎖定這支 Python 腳本所在的資料夾（根目錄）
target_folder = os.path.dirname(os.path.abspath(__file__))

# 排除系統與佈景主題資料夾，避免誤改 README 或主題說明檔
ignore_dirs = {'.git', '.github', 'themes', 'public', 'resources', 'node_modules'}
ignore_files = {'README.md', 'LICENSE.md'}

for root, dirs, files in os.walk(target_folder):
    # 讓 os.walk 跳過不需要掃描的系統資料夾
    dirs[:] = [d for d in dirs if d not in ignore_dirs]

    for file in files:
        if file.endswith('.md') and file not in ignore_files:
            file_path = os.path.join(root, file)
            
            # 讀取原本的檔案內容
            with open(file_path, 'r', encoding='utf-8-sig') as f:
                content = f.read()
            
            # 檢查是否已經有 Front Matter，避免重複加入
            if content.lstrip().startswith(('---', '+++')):
                print(f"跳過（已有 Front Matter）: {file}")
                continue
            
            # 取得不含副檔名的檔名，作為預設 title
            title = os.path.splitext(file)[0]
            # 取得目前的日期與時間（含台灣時區，配合你的排程發文）
            current_date = datetime.now().strftime('%Y-%m-%dT%H:%M:%S+08:00')
            
            # 定義你要加入的 Front Matter 內容
            front_matter = f"""---
title: "{title}"
date: {current_date}
draft: false
tags: []
---

"""
            # 將 Front Matter 組合並寫回檔案
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(front_matter + content)
                
            print(f"已成功加入: {file}")
