import json
from collections import defaultdict

method_map = {'get': 'GET', 'post': 'POST', 'put': 'PUT', 'delete': 'DELETE', 'patch': 'PATCH'}

with open('RAGFLOW-API.json', encoding='utf-8') as f:
    d = json.load(f)
paths = d['paths']
tags_map = defaultdict(list)
total = 0
for path, methods in paths.items():
    for method, info in methods.items():
        tags = info.get('tags') or ['未分类']
        for tag in tags:
            tags_map[tag].append(f'[{method_map.get(method.lower(), method.upper())}] {path}')
        total += 1

with open('接口大全.md', 'w', encoding='utf-8') as out:
    out.write(f'# RAGFlow API 接口类型统计\n\n接口总数：{total}\n\n（以下内容由自动脚本生成，按 tags 类型分组统计接口数量及接口名）\n\n')
    for tag, apis in sorted(tags_map.items(), key=lambda x: x[0]):
        out.write(f'## {tag}（共{len(apis)}个接口）\n')
        for api in apis:
            out.write(f'- {api}\n')
        out.write('\n') 