import os

# 创建项目目录结构
dirs = [
    "data/cache",
    "data/images",
    "data/videos",
    "config/mcp",
    "src"
]

for dir_path in dirs:
    os.makedirs(os.path.join(".", dir_path), exist_ok=True)
    print(f"Created directory: {dir_path}")

print("Project structure created successfully!")