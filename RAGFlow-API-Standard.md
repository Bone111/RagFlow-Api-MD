# RAGFlow API 接口文档

## 基本信息
- 标题：RAGFlow API
- 版本：1.0.0

---

## 目录
- [智能体（Agent）相关接口（共4个接口）](#智能体agent相关接口共4个接口)
- [数据集（Dataset）相关接口（共4个接口）](#数据集dataset相关接口共4个接口)
- [文档（Document）相关接口（共21个接口）](#文档document相关接口共21个接口)
- [分块（Chunk）相关接口（共8个接口）](#分块chunk相关接口共8个接口)
- [检索（Retrieval）相关接口（共3个接口）](#检索retrieval相关接口共3个接口)
- [文件（File）相关接口（共10个接口）](#文件file相关接口共10个接口)
- [会话（Session/Chat）相关接口（共2个接口）](#会话sessionchat相关接口共2个接口)
- [系统（System）相关接口（共3个接口）](#系统system相关接口共3个接口)
- [Token 相关接口（共3个接口）](#token相关接口共3个接口)
- [用户（User）相关接口（共10个接口）](#用户user相关接口共10个接口)
- [租户（Tenant）相关接口（共7个接口）](#租户tenant相关接口共7个接口)
- [大模型（LLM）相关接口（共6个接口）](#大模型llm相关接口共6个接口)
- [MCP 服务器相关接口（共7个接口）](#mcp服务器相关接口共7个接口)
- [插件（Plugin）相关接口（共8个接口）](#插件plugin相关接口共8个接口)
- [对话（Dialog/Conversation）相关接口（共14个接口）](#对话dialogconversation相关接口共14个接口)
- [画布（Canvas）相关接口（共10个接口）](#画布canvas相关接口共18个接口)
- [File2Document 相关接口（共2个接口）](#file2document相关接口共2个接口)
- [知识库（KnowledgeBase/KB）相关接口（共4个接口）](#知识库knowledgebasekb相关接口共4个接口)
- [Langfuse 相关接口（共6个接口）](#langfuse相关接口共6个接口)
- [SearchApp 相关接口（共2个接口）](#searchapp相关接口共2个接口)
- [OAuth 相关接口（共2个接口）](#oauth相关接口共2个接口)
- [Auth 相关接口（共3个接口）](#auth相关接口共3个接口)
- [API 相关接口（共13个接口）](#api相关接口共13个接口)
- [Chunks 相关接口（共4个接口）](#chunks相关接口共4个接口)
- [对话机器人相关接口（共7个接口）](#对话机器人相关接口共7个接口)
- [agentbot 相关接口](#agentbot相关接口)
- [dify 检索相关接口](#dify检索相关接口)
- [用户认证渠道相关接口](#用户认证渠道相关接口)
- [租户管理相关接口](#租户管理相关接口)
- [知识库管理相关接口](#知识库管理相关接口)
- [插件/LLM工具相关接口](#插件llm工具相关接口)


---

## 智能体（Agent）相关接口（共4个接口）

### 1. 获取智能体列表
- **接口路径**：`/api/v1/agents`
- **方法**：GET
- **描述**：获取智能体（Agent）列表。
- **请求头**：
  - `Authorization` (string, 必填)：API Token
- **查询参数**：
  - `id` (string, 可选)：智能体ID
  - `title` (string, 可选)：智能体名称
  - `page` (integer, 可选, 默认1)：页码
  - `page_size` (integer, 可选, 默认30)：每页数量
  - `orderby` (string, 可选, 默认update_time)：排序字段
  - `desc` (boolean, 可选, 默认true)：是否降序
- **响应**：
  - 200：成功，返回智能体列表
- **接口使用示例**：
~~~shell
curl 'http://localhost:3010/api/v1/agents?page=1&page_size=10' \
  -H 'Authorization: Bearer <token>'
~~~
~~~json
{
  "data": [
    {"id": "agent_001", "title": "智能体A"},
    {"id": "agent_002", "title": "智能体B"}
  ]
}
~~~

### 2. 创建智能体
- **接口路径**：`/api/v1/agents`
- **方法**：POST
- **描述**：创建新的智能体。
- **请求头**：
  - `Authorization` (string, 必填)：API Token
- **请求体**（JSON）：
  - `title` (string, 必填)：智能体名称
  - `dsl` (object, 必填)：智能体DSL配置
- **响应**：
  - 200：成功
- **接口使用示例**：
~~~shell
curl 'http://localhost:3010/api/v1/agents' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"title":"智能体A","dsl":{}}'
~~~
~~~json
{"message": "创建成功"}
~~~

### 3. 删除智能体
- **接口路径**：`/api/v1/agents/{agent_id}`
- **方法**：DELETE
- **描述**：删除指定智能体。
- **路径参数**：
  - `agent_id` (string, 必填)：智能体ID
- **请求头**：
  - `Authorization` (string, 必填)：API Token
- **响应**：
  - 200：成功
- **接口使用示例**：
~~~shell
curl -X DELETE 'http://localhost:3010/api/v1/agents/agent_001' \
  -H 'Authorization: Bearer <token>'
~~~
~~~json
{"message": "删除成功"}
~~~

### 4. 更新智能体
- **接口路径**：`/api/v1/agents/{agent_id}`
- **方法**：PUT
- **描述**：更新指定智能体信息。
- **路径参数**：
  - `agent_id` (string, 必填)：智能体ID
- **请求头**：
  - `Authorization` (string, 必填)：API Token
- **请求体**（JSON）：
  - 可更新字段（如 title, dsl 等）
- **响应**：
  - 200：成功
- **接口使用示例**：
~~~shell
curl -X PUT 'http://localhost:3010/api/v1/agents/agent_001' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"title":"新名称"}'
~~~
~~~json
{"message": "更新成功"}
~~~

### 智能体会话管理相关接口

#### 1. 获取智能体会话列表
- **接口路径**：`/api/v1/agents/{agent_id}/sessions`
- **方法**：GET
- **描述**：获取指定智能体下的所有会话列表。
- **路径参数**：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | agent_id | string | 是 | 智能体ID |
- **请求头**：
  - `Authorization` (string, 必填)：API Token
- **查询参数**：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | id | string | 否 | 会话ID |
  | user_id | string | 否 | 用户ID |
  | page | integer | 否 | 页码，默认1 |
  | page_size | integer | 否 | 每页数量，默认30 |
  | orderby | string | 否 | 排序字段，默认update_time |
  | desc | boolean | 否 | 是否降序，默认true |
  | dsl | boolean | 否 | 是否包含DSL |
- **响应**：
  - 200：成功，返回会话列表
- **接口使用示例**：
~~~shell
curl 'http://localhost:3010/api/v1/agents/agent_001/sessions?page=1&page_size=10' \
  -H 'Authorization: Bearer <token>'
~~~
~~~json
{
  "data": [
    {"id": "session_001", "user_id": "user_001"},
    {"id": "session_002", "user_id": "user_002"}
  ]
}
~~~

#### 2. 创建智能体会话
- **接口路径**：`/api/v1/agents/{agent_id}/sessions`
- **方法**：POST
- **描述**：为指定智能体创建新会话。
- **路径参数**：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | agent_id | string | 是 | 智能体ID |
- **请求头**：
  - `Authorization` (string, 必填)：API Token
- **查询参数**：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | user_id | string | 否 | 用户ID |
- **表单参数**（可选）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | file | file | 否 | 上传文件 |
- **响应**：
  - 200：成功，返回新建会话信息
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/api/v1/agents/agent_001/sessions?user_id=user_001' \
  -H 'Authorization: Bearer <token>'
~~~
~~~json
{
  "data": {"id": "session_003", "user_id": "user_001"}
}
~~~

#### 3. 删除智能体会话
- **接口路径**：`/api/v1/agents/{agent_id}/sessions`
- **方法**：DELETE
- **描述**：批量删除指定智能体下的会话。
- **路径参数**：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | agent_id | string | 是 | 智能体ID |
- **请求头**：
  - `Authorization` (string, 必填)：API Token
- **请求体**（JSON，可选）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | ids | array[string] | 否 | 要删除的会话ID列表 |
- **响应**：
  - 200：成功
- **接口使用示例**：
~~~shell
curl -X DELETE 'http://localhost:3010/api/v1/agents/agent_001/sessions' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"ids":["session_001","session_002"]}'
~~~
~~~json
{"message": "删除成功"}
~~~

---

## 数据集（Dataset）相关接口（共4个接口）

### 1. 获取数据集列表
- **接口路径**：`/api/v1/datasets`
- **方法**：GET
- **描述**：获取数据集列表。
- **请求头**：
  - `Authorization` (string, 必填)：API Token
- **查询参数**：
  - `id` (string, 可选)：数据集ID
  - `name` (string, 可选)：数据集名称
  - `page` (integer, 可选, 默认1)：页码
  - `page_size` (integer, 可选, 默认30)：每页数量
  - `orderby` (string, 可选, 默认create_time)：排序字段
  - `desc` (boolean, 可选, 默认true)：是否降序
- **响应**：
  - 200：成功，返回数据集列表
- **接口使用示例**：
~~~shell
curl 'http://localhost:3010/api/v1/datasets?page=1&page_size=10' \
  -H 'Authorization: Bearer <token>'
~~~
~~~json
{
  "data": [
    {"id": "ds_001", "name": "数据集A"},
    {"id": "ds_002", "name": "数据集B"}
  ]
}
~~~

### 2. 创建数据集
- **接口路径**：`/api/v1/datasets`
- **方法**：POST
- **描述**：创建新的数据集。
- **请求头**：
  - `Authorization` (string, 必填)：API Token
- **请求体**（JSON）：
  - `name` (string, 必填)：数据集名称
  - 其他可选字段（avatar, chunk_method, description, embedding_model, parser_config, permission）
- **响应**：
  - 200：成功
- **接口使用示例**：
~~~shell
curl 'http://localhost:3010/api/v1/datasets' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"name":"数据集A"}'
~~~
~~~json
{"message": "创建成功"}
~~~

### 3. 删除数据集
- **接口路径**：`/api/v1/datasets`
- **方法**：DELETE
- **描述**：批量删除数据集。
- **请求头**：
  - `Authorization` (string, 必填)：API Token
- **请求体**（JSON）：
  - `ids` (array[string], 必填)：要删除的数据集ID列表
- **响应**：
  - 200：成功
- **接口使用示例**：
~~~shell
curl -X DELETE 'http://localhost:3010/api/v1/datasets' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"ids":["ds_001","ds_002"]}'
~~~
~~~json
{"message": "删除成功"}
~~~

### 4. 更新数据集
- **接口路径**：`/api/v1/datasets/{dataset_id}`
- **方法**：PUT
- **描述**：更新指定数据集信息。
- **路径参数**：
  - `dataset_id` (string, 必填)：数据集ID
- **请求头**：
  - `Authorization` (string, 必填)：API Token
- **请求体**（JSON）：
  - 可更新字段（如 name, description 等）
- **响应**：
  - 200：成功
- **接口使用示例**：
~~~shell
curl -X PUT 'http://localhost:3010/api/v1/datasets/ds_001' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"name":"新数据集名"}'
~~~
~~~json
{"message": "更新成功"}
~~~

---

## 文档（Document）相关接口（共21个接口）

### 1. 获取文档列表
- **接口路径**：`/api/v1/datasets/{dataset_id}/documents`
- **方法**：GET
- **描述**：获取指定数据集下的文档列表。
- **路径参数**：
  - `dataset_id` (string, 必填)：数据集ID
- **请求头**：
  - `Authorization` (string, 必填)：API Token
- **查询参数**：
  - `id` (string, 可选)：文档ID
  - `page` (integer, 可选, 默认1)：页码
  - `page_size` (integer, 可选, 默认30)：每页数量
  - `orderby` (string, 可选, 默认create_time)：排序字段
  - `desc` (boolean, 可选, 默认true)：是否降序
- **响应**：
  - 200：成功，返回文档列表
- **接口使用示例**：
~~~shell
curl 'http://localhost:3010/api/v1/datasets/ds_001/documents?page=1&page_size=10' \
  -H 'Authorization: Bearer <token>'
~~~
~~~json
{
  "docs": [
    {"id": "doc_001", "name": "文档A"},
    {"id": "doc_002", "name": "文档B"}
  ],
  "total": 2
}
~~~

### 2. 上传文档
- **接口路径**：`/api/v1/datasets/{dataset_id}/documents`
- **方法**：POST
- **描述**：上传文档到指定数据集。
- **路径参数**：
  - `dataset_id` (string, 必填)：数据集ID
- **请求头**：
  - `Authorization` (string, 必填)：API Token
- **表单参数**：
  - `file` (file, 必填)：上传文件
- **响应**：
  - 200：成功
- **接口使用示例**：
~~~shell
curl -F 'file=@test.pdf' 'http://localhost:3010/api/v1/datasets/ds_001/documents' \
  -H 'Authorization: Bearer <token>'
~~~
~~~json
{"message": "上传成功"}
~~~

### 3. 删除文档
- **接口路径**：`/api/v1/datasets/{dataset_id}/documents`
- **方法**：DELETE
- **描述**：批量删除文档。
- **路径参数**：
  - `dataset_id` (string, 必填)：数据集ID
- **请求头**：
  - `Authorization` (string, 必填)：API Token
- **请求体**（JSON）：
  - `ids` (array[string], 必填)：要删除的文档ID列表
- **响应**：
  - 200：成功
- **接口使用示例**：
~~~shell
curl -X DELETE 'http://localhost:3010/api/v1/datasets/ds_001/documents' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"ids":["doc_001","doc_002"]}'
~~~
~~~json
{"message": "删除成功"}
~~~

### 4. 下载文档
- **接口路径**：`/api/v1/datasets/{dataset_id}/documents/{document_id}`
- **方法**：GET
- **描述**：下载指定文档。
- **路径参数**：
  - `dataset_id` (string, 必填)：数据集ID
  - `document_id` (string, 必填)：文档ID
- **请求头**：
  - `Authorization` (string, 必填)：API Token
- **响应**：
  - 200：成功，返回文件流
- **接口使用示例**：
~~~shell
curl -O 'http://localhost:3010/api/v1/datasets/ds_001/documents/doc_001' \
  -H 'Authorization: Bearer <token>'
~~~

### 5. 创建虚拟文档
- **接口路径**：`/v1/document/create`
- **方法**：POST
- **描述**：在知识库中创建一个虚拟文档。
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | kb_id | string | 是 | 知识库ID |
  | name | string | 是 | 文档名称 |
- **响应**：
  - 200：成功，返回文档信息
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/document/create' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"kb_id":"kb001","name":"新文档"}'
~~~
~~~json
{
  "data": {"id": "doc_003", "name": "新文档"}
}
~~~

### 6. 获取文档内容
- **接口路径**：`/v1/document/get/{doc_id}`
- **方法**：GET
- **描述**：获取指定文档的内容（文本或二进制流）。
- **路径参数**：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | doc_id | string | 是 | 文档ID |
- **响应**：
  - 200：成功，返回文档内容
- **接口使用示例**：
~~~shell
curl 'http://localhost:3010/v1/document/get/doc_001' -H 'Authorization: Bearer <token>'
~~~

### 7. 获取文档图片内容
- **接口路径**：`/v1/document/image/{image_id}`
- **方法**：GET
- **描述**：获取指定图片ID的文档图片内容（二进制流）。
- **路径参数**：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | image_id | string | 是 | 图片ID |
- **响应**：
  - 200：成功，返回图片内容
- **接口使用示例**：
~~~shell
curl 'http://localhost:3010/v1/document/image/img_001' -H 'Authorization: Bearer <token>'
~~~

### 8. 批量获取文档详细信息
- **接口路径**：`/v1/document/infos`
- **方法**：POST
- **描述**：批量获取文档的详细信息。
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | doc_ids | array[string] | 是 | 文档ID列表 |
- **响应**：
  - 200：成功，返回文档信息列表
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/document/infos' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"doc_ids":["doc_001","doc_002"]}'
~~~
~~~json
{
  "data": [
    {"id": "doc_001", "name": "文档A"},
    {"id": "doc_002", "name": "文档B"}
  ]
}
~~~

### 9. 获取知识库下文档列表
- **接口路径**：`/v1/document/list`
- **方法**：POST
- **描述**：获取知识库下的文档列表，支持分页和关键词过滤。
- **查询参数**：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | kb_id | string | 是 | 知识库ID |
  | keywords | string | 否 | 关键词 |
  | page | integer | 否 | 页码 |
  | page_size | integer | 否 | 每页数量 |
- **响应**：
  - 200：成功，返回文档列表
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/document/list?kb_id=kb001&page=1&page_size=10' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{}'
~~~
~~~json
{
  "docs": [
    {"id": "doc_001", "name": "文档A"},
    {"id": "doc_002", "name": "文档B"}
  ],
  "total": 2
}
~~~

### 10. 解析文档内容
- **接口路径**：`/v1/document/parse`
- **方法**：POST
- **描述**：解析文档内容（支持上传文件或指定URL）。
- **请求体**（JSON，可选）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | url | string | 否 | 文档URL |
- **表单参数**：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | file | file | 否 | 上传文件 |
- **响应**：
  - 200：成功，返回解析结果
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/document/parse' \
  -H 'Authorization: Bearer <token>' \
  -F 'file=@test.pdf'
~~~
~~~json
{
  "data": "解析结果内容"
}
~~~

### 11. 运行文档解析任务
- **接口路径**：`/v1/document/run`
- **方法**：POST
- **描述**：对指定文档ID批量运行解析任务。
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | doc_ids | array[string] | 是 | 文档ID列表 |
  | run | string | 是 | 运行类型 |
- **响应**：
  - 200：成功，返回任务启动结果
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/document/run' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"doc_ids":["doc_001"],"run":"parse"}'
~~~
~~~json
{"data": true}
~~~

### 12. 上传文档到知识库
- **接口路径**：`/v1/document/upload`
- **方法**：POST
- **描述**：上传文档到指定知识库。
- **表单参数**：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | kb_id | string | 是 | 知识库ID |
  | file | file | 是 | 上传文件 |
- **响应**：
  - 200：成功，返回文件信息
- **接口使用示例**：
~~~shell
curl -F 'kb_id=kb001' -F 'file=@test.pdf' 'http://localhost:3010/v1/document/upload' \
  -H 'Authorization: Bearer <token>'
~~~
~~~json
{
  "data": [
    {"id": "doc_001", "name": "test.pdf"}
  ]
}
~~~

### 13. 上传并解析文档
- **接口路径**：`/v1/document/upload_and_parse`
- **方法**：POST
- **描述**：上传并解析文档。
- **表单参数**：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | conversation_id | string | 是 | 会话ID |
  | file | file | 是 | 上传文件 |
- **响应**：
  - 200：成功，返回解析结果
- **接口使用示例**：
~~~shell
curl -F 'conversation_id=conv_001' -F 'file=@test.pdf' 'http://localhost:3010/v1/document/upload_and_parse' \
  -H 'Authorization: Bearer <token>'
~~~
~~~json
{
  "data": ["doc_001"]
}
~~~

### 14. 网页爬取文档
- **接口路径**：`/v1/document/web_crawl`
- **方法**：POST
- **描述**：通过网页URL爬取文档并插入知识库。
- **表单参数**：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | kb_id | string | 是 | 知识库ID |
  | name | string | 是 | 文档名称 |
  | url | string | 是 | 网页URL |
- **响应**：
  - 200：成功，返回是否成功
- **接口使用示例**：
~~~shell
curl -F 'kb_id=kb001' -F 'name=网页文档' -F 'url=https://example.com' 'http://localhost:3010/v1/document/web_crawl' \
  -H 'Authorization: Bearer <token>'
~~~
~~~json
{"data": true}
~~~

### 15. 修改文档解析器
- **接口路径**：`/v1/document/change_parser`
- **方法**：POST
- **描述**：修改指定文档的解析器配置。
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | doc_id | string | 是 | 文档ID |
  | parser_id | string | 是 | 解析器ID |
  | parser_config | string | 否 | 解析器配置 |
- **响应**：
  - 200：成功，返回是否成功
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/document/change_parser' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"doc_id":"doc_001","parser_id":"parser_01","parser_config":"{}"}'
~~~
~~~json
{"data": true}
~~~

### 16. 修改文档状态
- **接口路径**：`/v1/document/change_status`
- **方法**：POST
- **描述**：批量修改文档的状态（启用/禁用）。
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | doc_ids | array[string] | 是 | 文档ID列表 |
  | status | string | 是 | 状态（0/1） |
- **响应**：
  - 200：成功，返回修改结果
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/document/change_status' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"doc_ids":["doc_001","doc_002"],"status":"1"}'
~~~
~~~json
{"data": {}}
~~~

### 17. 文档过滤条件
- **接口路径**：`/v1/document/filter`
- **方法**：POST
- **描述**：获取文档的过滤条件。
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | kb_id | string | 否 | 知识库ID |
  | keywords | string | 否 | 关键词 |
  | run_status | array[string] | 否 | 运行状态 |
  | suffix | array[string] | 否 | 文件后缀 |
  | types | array[string] | 否 | 文件类型 |
- **响应**：
  - 200：成功，返回过滤条件
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/document/filter' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"kb_id":"kb001","keywords":"AI"}'
~~~
~~~json
{"filter": {}, "total": 0}
~~~

### 18. 重命名文档
- **接口路径**：`/v1/document/rename`
- **方法**：POST
- **描述**：重命名指定文档。
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | doc_id | string | 是 | 文档ID |
  | name | string | 是 | 新名称 |
- **响应**：
  - 200：成功，返回是否成功
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/document/rename' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"doc_id":"doc_001","name":"新文档名"}'
~~~
~~~json
{"data": true}
~~~

### 19. 删除文档
- **接口路径**：`/v1/document/rm`
- **方法**：POST
- **描述**：批量删除文档。
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | doc_id | array[string] | 是 | 文档ID列表 |
- **响应**：
  - 200：成功，返回是否成功
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/document/rm' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"doc_id":["doc_001","doc_002"]}'
~~~
~~~json
{"data": true}
~~~

### 20. 设置文档元数据
- **接口路径**：`/v1/document/set_meta`
- **方法**：POST
- **描述**：设置文档的元数据（meta）。
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | doc_id | string | 是 | 文档ID |
  | meta | string | 是 | 元数据（JSON字符串） |
- **响应**：
  - 200：成功，返回是否成功
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/document/set_meta' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"doc_id":"doc_001","meta":"{\"author\":\"张三\"}"}'
~~~
~~~json
{"data": true}
~~~

### 21. 获取文档缩略图
- **接口路径**：`/v1/document/thumbnails`
- **方法**：GET
- **描述**：获取指定文档ID的缩略图。
- **查询参数**：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | doc_ids | string | 是 | 文档ID（逗号分隔） |
- **响应**：
  - 200：成功，返回文档ID到缩略图的映射
- **接口使用示例**：
~~~shell
curl 'http://localhost:3010/v1/document/thumbnails?doc_ids=doc_001,doc_002' -H 'Authorization: Bearer <token>'
~~~
~~~json
{
  "data": {
    "doc_001": "https://example.com/thumb1.jpg",
    "doc_002": "https://example.com/thumb2.jpg"
  }
}
~~~

---

## 分块（Chunk）相关接口（共8个接口）

### 1. 创建分块
- **接口路径**：`/v1/chunk/create`
- **方法**：POST
- **描述**：创建新的分块。
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | content_with_weight | string | 是 | 分块内容 |
  | doc_id | string | 是 | 文档ID |
  | important_kwd | array[string] | 否 | 重要关键词 |
  | question_kwd | array[string] | 否 | 问题关键词 |
  | tag_feas | array[string] | 否 | 标签特征 |
- **响应**：
  - 200：成功，返回分块ID
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/chunk/create' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"content_with_weight":"内容","doc_id":"doc_001"}'
~~~
~~~json
{
  "chunk_id": "chunk_001"
}
~~~

### 2. 获取分块详情
- **接口路径**：`/v1/chunk/get`
- **方法**：GET
- **描述**：获取指定分块的详细信息。
- **查询参数**：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | chunk_id | string | 是 | 分块ID |
- **响应**：
  - 200：成功，返回分块详情
- **接口使用示例**：
~~~shell
curl 'http://localhost:3010/v1/chunk/get?chunk_id=chunk_001' -H 'Authorization: Bearer <token>'
~~~
~~~json
{
  "data": {
    "id": "chunk_001",
    "content": "分块内容"
  }
}
~~~

### 3. 获取文档知识图谱
- **接口路径**：`/v1/chunk/knowledge_graph`
- **方法**：GET
- **描述**：获取指定文档的知识图谱信息。
- **查询参数**：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | doc_id | string | 是 | 文档ID |
- **响应**：
  - 200：成功，返回知识图谱信息
- **接口使用示例**：
~~~shell
curl 'http://localhost:3010/v1/chunk/knowledge_graph?doc_id=doc_001' -H 'Authorization: Bearer <token>'
~~~
~~~json
{
  "data": {
    "graph": {}
  }
}
~~~

### 4. 获取分块列表（高级查询）
- **接口路径**：`/v1/chunk/list`
- **方法**：POST
- **描述**：根据条件获取分块列表。
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | available_int | integer | 否 | 可用性标记 |
  | doc_id | string | 否 | 文档ID |
  | keywords | string | 否 | 关键词 |
  | page | integer | 否 | 页码 |
  | size | integer | 否 | 每页数量 |
- **响应**：
  - 200：成功，返回分块列表
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/chunk/list' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"doc_id":"doc_001","page":1,"size":10}'
~~~
~~~json
{
  "data": {
    "chunks": [
      {"id": "chunk_001", "content": "内容A"},
      {"id": "chunk_002", "content": "内容B"}
    ],
    "total": 2
  }
}
~~~

### 5. 分块检索测试
- **接口路径**：`/v1/chunk/retrieval_test`
- **方法**：POST
- **描述**：对分块进行检索测试。
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | cross_languages | array[string] | 否 | 跨语言 |
  | doc_ids | array[string] | 否 | 文档ID列表 |
  | highlight | boolean | 否 | 是否高亮 |
  | kb_id | array[string] | 否 | 知识库ID列表 |
  | keyword | boolean | 否 | 是否提取关键词 |
  | page | integer | 否 | 页码 |
  | question | string | 否 | 问题 |
  | rerank_id | string | 否 | rerank模型ID |
  | similarity_threshold | number | 否 | 相似度阈值 |
  | size | integer | 否 | 每页数量 |
  | top_k | integer | 否 | top_k |
  | use_kg | boolean | 否 | 是否使用知识图谱 |
  | vector_similarity_weight | number | 否 | 向量相似度权重 |
- **响应**：
  - 200：成功，返回检索结果
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/chunk/retrieval_test' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"question":"什么是RAG？"}'
~~~
~~~json
{
  "data": {
    "result": []
  }
}
~~~

### 6. 删除分块
- **接口路径**：`/v1/chunk/rm`
- **方法**：POST
- **描述**：批量删除分块。
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | chunk_ids | array[string] | 是 | 分块ID列表 |
  | doc_id | string | 否 | 文档ID |
- **响应**：
  - 200：成功
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/chunk/rm' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"chunk_ids":["chunk_001","chunk_002"]}'
~~~
~~~json
{"message": "删除成功"}
~~~

### 7. 更新分块内容
- **接口路径**：`/v1/chunk/set`
- **方法**：POST
- **描述**：更新分块内容。
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | available_int | integer | 否 | 可用性标记 |
  | chunk_id | string | 是 | 分块ID |
  | content_with_weight | string | 否 | 分块内容 |
  | doc_id | string | 否 | 文档ID |
  | important_kwd | array[string] | 否 | 重要关键词 |
  | question_kwd | array[string] | 否 | 问题关键词 |
  | tag_feas | array[string] | 否 | 标签特征 |
  | tag_kwd | array[string] | 否 | 标签关键词 |
- **响应**：
  - 200：成功
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/chunk/set' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"chunk_id":"chunk_001","content_with_weight":"新内容"}'
~~~
~~~json
{"message": "更新成功"}
~~~

### 8. 批量切换分块可用性
- **接口路径**：`/v1/chunk/switch`
- **方法**：POST
- **描述**：批量切换分块的可用性。
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | available_int | integer | 否 | 可用性标记 |
  | chunk_ids | array[string] | 是 | 分块ID列表 |
  | doc_id | string | 否 | 文档ID |
- **响应**：
  - 200：成功
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/chunk/switch' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"chunk_ids":["chunk_001","chunk_002"],"available_int":1}'
~~~
~~~json
{"message": "切换成功"}
~~~

---

## 检索（Retrieval）相关接口（共3个接口）

### 1. 检索分块
- **接口路径**：`/api/v1/retrieval`
- **方法**：POST
- **描述**：根据问题和数据集进行向量检索。
- **请求头**：
  - `Authorization` (string, 必填)：API Token
- **请求体**（JSON）：
  - `dataset_ids` (array[string], 必填)：数据集ID列表
  - `document_ids` (array[string], 可选)：文档ID列表
  - `question` (string, 必填)：检索问题
  - 其他可选参数（highlight, similarity_threshold, top_k, vector_similarity_weight）
- **响应**：
  - 200：成功，返回分块列表
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/api/v1/retrieval' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"dataset_ids":["ds_001"],"question":"什么是RAGFlow？"}'
~~~
~~~json
{
  "chunks": [
    {"id": "chunk_001", "content": "RAGFlow是一套RAG系统..."}
  ]
}
~~~

### 2. 获取检索结果
- **接口路径**：`/api/v1/retrieval_result`
- **方法**：GET
- **描述**：获取检索结果。
- **查询参数**：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | retrieval_id | string | 是 | 检索ID |
- **响应**：
  - 200：成功，返回检索结果
- **接口使用示例**：
~~~shell
curl 'http://localhost:3010/api/v1/retrieval_result?retrieval_id=retrieval_001' \
  -H 'Authorization: Bearer <token>'
~~~
~~~json
{
  "data": {
    "result": "检索结果内容"
  }
}
~~~

### 3. 获取检索详情
- **接口路径**：`/api/v1/retrieval_detail`
- **方法**：GET
- **描述**：获取检索详情。
- **查询参数**：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | retrieval_id | string | 是 | 检索ID |
- **响应**：
  - 200：成功，返回检索详情
- **接口使用示例**：
~~~shell
curl 'http://localhost:3010/api/v1/retrieval_detail?retrieval_id=retrieval_001' \
  -H 'Authorization: Bearer <token>'
~~~
~~~json
{
  "data": {
    "detail": "检索详情内容"
  }
}
~~~

---

## 文件（File）相关接口（共10个接口）

### 1. 获取根文件夹
- **接口路径**：`/api/v1/file/root_folder`
- **方法**：GET
- **描述**：获取根文件夹信息。
- **请求头**：
  - `Authorization` (string, 必填)：API Token
- **响应**：
  - 200：成功，返回根文件夹信息
- **接口使用示例**：
~~~shell
curl 'http://localhost:3010/api/v1/file/root_folder' \
  -H 'Authorization: Bearer <token>'
~~~
~~~json
{
  "data": {
    "root_folder": {"id": "folder_001", "name": "根文件夹", "type": "FOLDER"}
  }
}
~~~

### 2. 获取文件夹下文件列表
- **接口路径**：`/api/v1/file/list`
- **方法**：GET
- **描述**：获取指定文件夹下的文件列表。
- **请求头**：
  - `Authorization` (string, 必填)：API Token
- **查询参数**：
  - `parent_id` (string, 可选)：父文件夹ID
  - `keywords` (string, 可选)：搜索关键字
  - `page` (integer, 可选, 默认1)：页码
  - `page_size` (integer, 可选, 默认15)：每页数量
  - `orderby` (string, 可选, 默认create_time)：排序字段
  - `desc` (boolean, 可选, 默认true)：是否降序
- **响应**：
  - 200：成功，返回文件列表
- **接口使用示例**：
~~~shell
curl 'http://localhost:3010/api/v1/file/list?parent_id=folder_001&page=1&page_size=10' \
  -H 'Authorization: Bearer <token>'
~~~
~~~json
{
  "files": [
    {"id": "file_001", "name": "test.pdf", "type": "VIRTUAL"}
  ],
  "total": 1
}
~~~

### 3. 上传文件
- **接口路径**：`/api/v1/file/upload`
- **方法**：POST
- **描述**：上传文件到指定文件夹。
- **请求头**：
  - `Authorization` (string, 必填)：API Token
- **表单参数**：
  - `file` (file, 必填)：上传文件
  - `parent_id` (string, 可选)：父文件夹ID
- **响应**：
  - 200：成功
- **接口使用示例**：
~~~shell
curl -F 'file=@test.pdf' 'http://localhost:3010/api/v1/file/upload?parent_id=folder_001' \
  -H 'Authorization: Bearer <token>'
~~~
~~~json
{"message": "上传成功"}
~~~

### 4. 下载文件
- **接口路径**：`/api/v1/file/get/{file_id}`
- **方法**：GET
- **描述**：下载指定文件。
- **路径参数**：
  - `file_id` (string, 必填)：文件ID
- **请求头**：
  - `Authorization` (string, 必填)：API Token
- **响应**：
  - 200：成功，返回文件流
- **接口使用示例**：
~~~shell
curl -O 'http://localhost:3010/api/v1/file/get/file_001' \
  -H 'Authorization: Bearer <token>'
~~~

### 5. 创建文件/文件夹
- **接口路径**：`/api/v1/file/create`
- **方法**：POST
- **描述**：创建文件或文件夹。
- **请求头**：
  - `Authorization` (string, 必填)：API Token
- **请求体**（JSON）：
  - `name` (string, 必填)：文件/文件夹名
  - `parent_id` (string, 可选)：父文件夹ID
  - `type` (string, 必填)：FOLDER/VIRTUAL
- **响应**：
  - 200：成功
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/api/v1/file/create' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"name":"test.pdf","parent_id":"folder_001","type":"VIRTUAL"}'
~~~
~~~json
{"message": "创建成功"}
~~~

### 6. 移动文件
- **接口路径**：`/api/v1/file/mv`
- **方法**：POST
- **描述**：移动文件到指定文件夹。
- **请求头**：
  - `Authorization` (string, 必填)：API Token
- **请求体**（JSON）：
  - `dest_file_id` (string, 必填)：目标文件夹ID
  - `src_file_ids` (array[string], 必填)：源文件ID列表
- **响应**：
  - 200：成功
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/api/v1/file/mv' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"dest_file_id":"folder_002","src_file_ids":["file_001"]}'
~~~
~~~json
{"message": "移动成功"}
~~~

### 7. 删除文件/文件夹
- **接口路径**：`/api/v1/file/rm`
- **方法**：POST
- **描述**：批量删除文件或文件夹。
- **请求头**：
  - `Authorization` (string, 必填)：API Token
- **请求体**（JSON）：
  - `file_ids` (array[string], 必填)：要删除的文件ID列表
- **响应**：
  - 200：成功
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/api/v1/file/rm' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"file_ids":["file_001","folder_001"]}'
~~~
~~~json
{"message": "删除成功"}
~~~

### 8. 重命名文件
- **接口路径**：`/api/v1/file/rename`
- **方法**：POST
- **描述**：重命名文件。
- **请求头**：
  - `Authorization` (string, 必填)：API Token
- **请求体**（JSON）：
  - `file_id` (string, 必填)：目标文件ID
  - `name` (string, 必填)：新名称
- **响应**：
  - 200：成功
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/api/v1/file/rename' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"file_id":"file_001","name":"new_name.pdf"}'
~~~
~~~json
{"message": "重命名成功"}
~~~

### 9. 获取父文件夹信息
- **接口路径**：`/api/v1/file/parent_folder`
- **方法**：GET
- **描述**：获取文件的父文件夹信息。
- **请求头**：
  - `Authorization` (string, 必填)：API Token
- **查询参数**：
  - `file_id` (string, 必填)：文件ID
- **响应**：
  - 200：成功，返回父文件夹信息
- **接口使用示例**：
~~~shell
curl 'http://localhost:3010/api/v1/file/parent_folder?file_id=file_001' \
  -H 'Authorization: Bearer <token>'
~~~
~~~json
{
  "data": {
    "parent_folder": {"id": "folder_001", "name": "根文件夹"}
  }
}
~~~

### 10. 获取所有父文件夹
- **接口路径**：`/api/v1/file/all_parent_folder`
- **方法**：GET
- **描述**：获取文件的所有父文件夹。
- **请求头**：
  - `Authorization` (string, 必填)：API Token
- **查询参数**：
  - `file_id` (string, 必填)：文件ID
- **响应**：
  - 200：成功，返回所有父文件夹信息
- **接口使用示例**：
~~~shell
curl 'http://localhost:3010/api/v1/file/all_parent_folder?file_id=file_001' \
  -H 'Authorization: Bearer <token>'
~~~
~~~json
{
  "data": {
    "parent_folders": [
      {"id": "folder_001", "name": "根文件夹"},
      {"id": "folder_002", "name": "子文件夹"}
    ]
  }
}
~~~

---

## 会话（Session/Chat）相关接口（共2个接口）

### 1. 获取会话历史
- **接口路径**：`/api/v1/sessions/{session_id}/messages`
- **方法**：GET
- **描述**：获取指定会话的历史消息。
- **路径参数**：
  - `session_id` (string, 必填)：会话ID
- **请求头**：
  - `Authorization` (string, 必填)：API Token
- **查询参数**：
  - `page` (integer, 可选, 默认1)：页码
  - `page_size` (integer, 可选, 默认30)：每页数量
- **响应**：
  - 200：成功，返回消息列表
- **接口使用示例**：
~~~shell
curl 'http://localhost:3010/api/v1/sessions/session_001/messages?page=1&page_size=10' \
  -H 'Authorization: Bearer <token>'
~~~
~~~json
{
  "messages": [
    {"id": "msg_001", "content": "你好"},
    {"id": "msg_002", "content": "有什么可以帮您？"}
  ],
  "total": 2
}
~~~

### 2. 发送消息
- **接口路径**：`/api/v1/sessions/{session_id}/messages`
- **方法**：POST
- **描述**：向指定会话发送消息。
- **路径参数**：
  - `session_id` (string, 必填)：会话ID
- **请求头**：
  - `Authorization` (string, 必填)：API Token
- **请求体**（JSON）：
  - `content` (string, 必填)：消息内容
- **响应**：
  - 200：成功
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/api/v1/sessions/session_001/messages' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"content":"你好"}'
~~~
~~~json
{"message": "发送成功"}
~~~

---

## 系统（System）相关接口（共3个接口）

### 1. 获取系统配置
- **接口路径**：`/v1/system/config`
- **方法**：GET
- **描述**：获取系统注册和认证配置。
- **响应**：
  - 200：成功，返回系统配置
- **接口使用示例**：
~~~shell
curl 'http://localhost:3010/v1/system/config'
~~~
~~~json
{
  "registerEnable": 1
}
~~~

### 2. 获取系统状态
- **接口路径**：`/v1/system/status`
- **方法**：GET
- **描述**：获取系统运行状态。
- **请求头**：
  - `Authorization` (string, 必填)：API Token
- **响应**：
  - 200：成功，返回系统状态
- **接口使用示例**：
~~~shell
curl 'http://localhost:3010/v1/system/status' \
  -H 'Authorization: Bearer <token>'
~~~
~~~json
{
  "database": {},
  "es": {},
  "storage": {}
}
~~~

### 3. 获取系统版本
- **接口路径**：`/v1/system/version`
- **方法**：GET
- **描述**：获取系统版本信息。
- **请求头**：
  - `Authorization` (string, 必填)：API Token
- **响应**：
  - 200：成功，返回版本号
- **接口使用示例**：
~~~shell
curl 'http://localhost:3010/v1/system/version' \
  -H 'Authorization: Bearer <token>'
~~~
~~~json
{
  "version": "1.0.0"
}
~~~

### 4. 获取系统配置（新版）
- **接口路径**：`/v1/system/config`
- **方法**：GET
- **描述**：获取系统注册和认证配置（新版接口，返回 registerEnabled 字段）。
- **响应**：
  - 200：成功，返回系统配置
- **接口使用示例**：
~~~shell
curl 'http://localhost:3010/v1/system/config'
~~~
~~~json
{
  "registerEnabled": 1
}
~~~

---

## Token相关接口（共3个接口）

### 1. 生成新Token
- **接口路径**：`/v1/system/new_token`
- **方法**：POST
- **描述**：生成新的 API Token。
- **请求头**：
  - `Authorization` (string, 必填)：API Token
- **查询参数**：
  - `name` (string, 可选)：Token名称
- **响应**：
  - 200：成功，返回新Token
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/system/new_token?name=test_token' \
  -H 'Authorization: Bearer <token>'
~~~
~~~json
{
  "token": "new_token_value"
}
~~~

### 2. 获取Token列表
- **接口路径**：`/v1/system/token_list`
- **方法**：GET
- **描述**：获取所有 API Token 列表。
- **请求头**：
  - `Authorization` (string, 必填)：API Token
- **响应**：
  - 200：成功，返回Token列表
- **接口使用示例**：
~~~shell
curl 'http://localhost:3010/v1/system/token_list' \
  -H 'Authorization: Bearer <token>'
~~~
~~~json
{
  "tokens": [
    {"create_time": "2024-06-01T12:00:00Z", "name": "test_token", "token": "token_value"}
  ]
}
~~~

### 3. 删除Token
- **接口路径**：`/v1/system/token/{token}`
- **方法**：DELETE
- **描述**：删除指定 Token。
- **路径参数**：
  - `token` (string, 必填)：Token值
- **请求头**：
  - `Authorization` (string, 必填)：API Token
- **响应**：
  - 200：成功
- **接口使用示例**：
~~~shell
curl -X DELETE 'http://localhost:3010/v1/system/token/token_value' \
  -H 'Authorization: Bearer <token>'
~~~
~~~json
{"message": "删除成功"}
~~~

--- 

## 用户（User）相关接口（共10个接口）

### 1. 获取当前用户信息
- **接口路径**：`/v1/user/info`
- **方法**：GET
- **描述**：获取当前登录用户的详细信息。
- **请求参数**：无
- **响应**：
  - 200：成功，返回用户信息
- **接口使用示例**：
~~~shell
curl 'http://localhost:3010/v1/user/info' -H 'Authorization: Bearer <token>'
~~~
~~~json
{
  "id": "user001",
  "name": "张三",
  "email": "zhangsan@example.com",
  "phone": "13800000000",
  "avatar": "https://example.com/avatar.jpg"
}
~~~

---

### 2. 更新用户信息
- **接口路径**：`/v1/user/update`
- **方法**：POST
- **描述**：更新当前用户的基本信息。
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | name | string | 否 | 用户名 |
  | email | string | 否 | 邮箱 |
  | phone | string | 否 | 手机号 |
  | avatar | string | 否 | 头像URL |
- **响应**：
  - 200：成功，返回更新后的用户信息
- **接口使用示例**：
~~~shell
curl 'http://localhost:3010/v1/user/update' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"name":"李四","email":"lisi@example.com"}'
~~~
~~~json
{
  "id": "user001",
  "name": "李四",
  "email": "lisi@example.com",
  "phone": "13800000000",
  "avatar": "https://example.com/avatar.jpg"
}
~~~

---

### 3. 用户登录
- **接口路径**：`/v1/user/login`
- **方法**：POST
- **描述**：用户登录，获取认证 Token。
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | username | string | 是 | 用户名/邮箱/手机号 |
  | password | string | 是 | 密码 |
- **响应**：
  - 200：成功，返回 Token 信息
- **接口使用示例**：
~~~shell
curl 'http://localhost:3010/v1/user/login' \
  -H 'Content-Type: application/json' \
  --data-raw '{"username":"zhangsan","password":"123456"}'
~~~
~~~json
{
  "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
}
~~~

---

### 4. 用户登出
- **接口路径**：`/v1/user/logout`
- **方法**：POST
- **描述**：用户登出，注销当前 Token。
- **请求参数**：无
- **响应**：
  - 200：成功
- **接口使用示例**：
~~~shell
curl 'http://localhost:3010/v1/user/logout' -H 'Authorization: Bearer <token>'
~~~
~~~json
{"message": "logout success"}
~~~

---

### 5. 用户注册
- **接口路径**：`/v1/user/register`
- **方法**：POST
- **描述**：新用户注册。
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | username | string | 是 | 用户名 |
  | password | string | 是 | 密码 |
  | email | string | 否 | 邮箱 |
  | phone | string | 否 | 手机号 |
- **响应**：
  - 200：成功，返回用户信息
- **接口使用示例**：
~~~shell
curl 'http://localhost:3010/v1/user/register' \
  -H 'Content-Type: application/json' \
  --data-raw '{"username":"wangwu","password":"123456","email":"wangwu@example.com"}'
~~~
~~~json
{
  "id": "user002",
  "name": "王五",
  "email": "wangwu@example.com"
}
~~~

---

### 6. 第三方 OAuth 登录
- **接口路径**：`/v1/user/login/{channel}`
- **方法**：GET
- **描述**：使用指定 OAuth 渠道进行登录认证。
- **路径参数**：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | channel | string | 是 | OAuth 渠道名称（如 github、wechat 等） |
- **响应**：
  - 302：跳转到第三方 OAuth 授权页面
  - 400：无效的渠道名称
- **接口使用示例**：
~~~shell
curl 'http://localhost:3010/v1/user/login/github'
~~~

### 7. 用户登出（GET）
- **接口路径**：`/v1/user/logout`
- **方法**：GET
- **描述**：用户登出接口（GET）。
- **响应**：
  - 200：成功，返回登出结果
- **接口使用示例**：
~~~shell
curl 'http://localhost:3010/v1/user/logout'
~~~
~~~json
{
  "message": "logout success"
}
~~~

### 8. 用户登录（邮箱方式，GET）
- **接口路径**：`/v1/user/login`
- **方法**：GET
- **描述**：用户登录接口（GET，邮箱+密码）。
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | email | string | 是 | 用户邮箱 |
  | password | string | 是 | 用户密码 |
- **响应**：
  - 200：成功，返回登录结果
  - 401：认证失败
- **接口使用示例**：
~~~shell
curl -X GET 'http://localhost:3010/v1/user/login' \
  -H 'Content-Type: application/json' \
  --data-raw '{"email":"zhangsan@example.com","password":"123456"}'
~~~
~~~json
{
  "id": "user001",
  "name": "张三"
}
~~~

### 9. 用户登录（邮箱方式，POST）
- **接口路径**：`/v1/user/login`
- **方法**：POST
- **描述**：用户登录接口（POST，邮箱+密码）。
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | email | string | 是 | 用户邮箱 |
  | password | string | 是 | 用户密码 |
- **响应**：
  - 200：成功，返回登录结果
  - 401：认证失败
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/user/login' \
  -H 'Content-Type: application/json' \
  --data-raw '{"email":"zhangsan@example.com","password":"123456"}'
~~~
~~~json
{
  "id": "user001",
  "name": "张三"
}
~~~

### 10. 用户注册（POST）
- **接口路径**：`/v1/user/register`
- **方法**：POST
- **描述**：新用户注册。
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | username | string | 是 | 用户名 |
  | password | string | 是 | 密码 |
  | email | string | 否 | 邮箱 |
  | phone | string | 否 | 手机号 |
- **响应**：
  - 200：成功，返回用户信息
- **接口使用示例**：
~~~shell
curl 'http://localhost:3010/v1/user/register' \
  -H 'Content-Type: application/json' \
  --data-raw '{"username":"wangwu","password":"123456","email":"wangwu@example.com"}'
~~~
~~~json
{
  "id": "user002",
  "name": "王五",
  "email": "wangwu@example.com"
}
~~~

---

## 租户（Tenant）相关接口（共7个接口）

### 1. 获取当前用户加入的租户列表
- **接口路径**：`/v1/tenant/list`
- **方法**：GET
- **描述**：获取当前用户加入的所有租户信息。
- **请求参数**：无
- **响应**：
  - 200：成功，返回租户列表
- **接口使用示例**：
~~~shell
curl 'http://localhost:3010/v1/tenant/list' -H 'Authorization: Bearer <token>'
~~~
~~~json
{
  "data": [
    {"id": "tenant001", "name": "企业A", "owner": "user001"},
    {"id": "tenant002", "name": "企业B", "owner": "user002"}
  ]
}
~~~

---

### 2. 同意加入租户
- **接口路径**：`/v1/tenant/agree/{tenant_id}`
- **方法**：PUT
- **描述**：同意加入指定租户。
- **路径参数**：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | tenant_id | string | 是 | 租户ID |
- **响应**：
  - 200：成功，返回是否加入成功
- **接口使用示例**：
~~~shell
curl -X PUT 'http://localhost:3010/v1/tenant/agree/tenant001' -H 'Authorization: Bearer <token>'
~~~
~~~json
{"data": true}
~~~

---

### 3. 邀请用户加入租户
- **接口路径**：`/v1/tenant/{tenant_id}/user`
- **方法**：POST
- **描述**：邀请新用户加入指定租户。
- **路径参数**：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | tenant_id | string | 是 | 租户ID |
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | email | string | 是 | 用户邮箱 |
- **响应**：
  - 200：成功，返回用户信息
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/tenant/tenant001/user' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"email":"newuser@example.com"}'
~~~
~~~json
{"data": {"id": "user003", "email": "newuser@example.com"}}
~~~

---

### 4. 租户移除用户
- **接口路径**：`/v1/tenant/{tenant_id}/user`
- **方法**：DELETE
- **描述**：将用户从指定租户移除。
- **路径参数**：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | tenant_id | string | 是 | 租户ID |
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | email | string | 是 | 用户邮箱 |
- **响应**：
  - 200：成功，返回操作结果
- **接口使用示例**：
~~~shell
curl -X DELETE 'http://localhost:3010/v1/tenant/tenant001/user' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"email":"user003@example.com"}'
~~~
~~~json
{"data": true}
~~~

---

### 5. 创建租户
- **接口路径**：`/v1/tenant/create`
- **方法**：POST
- **描述**：创建新租户。
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | name | string | 是 | 租户名称 |
- **响应**：
  - 200：成功，返回租户信息
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/tenant/create' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"name":"新企业"}'
~~~
~~~json
{"data": {"id": "tenant003", "name": "新企业"}}
~~~

---

### 6. 更新租户信息
- **接口路径**：`/v1/tenant/update`
- **方法**：POST
- **描述**：更新租户的基本信息。
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | id | string | 是 | 租户ID |
  | name | string | 否 | 新名称 |
- **响应**：
  - 200：成功，返回更新后的租户信息
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/tenant/update' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"id":"tenant001","name":"企业A（新）"}'
~~~
~~~json
{"data": {"id": "tenant001", "name": "企业A（新）"}}
~~~

---

### 7. 删除租户
- **接口路径**：`/v1/tenant/delete`
- **方法**：POST
- **描述**：删除指定租户。
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | id | string | 是 | 租户ID |
- **响应**：
  - 200：成功，返回操作结果
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/tenant/delete' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"id":"tenant003"}'
~~~
~~~json
{"data": true}
~~~

---

### 8. 同意加入租户
- **接口路径**：`/v1/tenant/agree/{tenant_id}`
- **方法**：PUT
- **描述**：同意加入指定租户。
- **路径参数**：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | tenant_id | string | 是 | 租户ID |
- **响应**：
  - 200：成功，返回是否成功
- **接口使用示例**：
~~~shell
curl -X PUT 'http://localhost:3010/v1/tenant/agree/tenant001'
~~~
~~~json
{"data": true}
~~~

### 9. 获取当前用户加入的租户列表
- **接口路径**：`/v1/tenant/list`
- **方法**：GET
- **描述**：获取当前用户加入的所有租户列表。
- **响应**：
  - 200：成功，返回租户信息列表
- **接口使用示例**：
~~~shell
curl 'http://localhost:3010/v1/tenant/list'
~~~
~~~json
{
  "data": [
    {"id": "tenant001", "name": "企业A"},
    {"id": "tenant002", "name": "企业B"}
  ]
}
~~~

---

## LLM 相关接口（共6个接口）

### 1. 获取 LLM 列表
- **接口路径**：`/v1/llm/list`
- **方法**：GET
- **描述**：获取所有已配置的大模型（LLM）列表。
- **请求参数**：无
- **响应**：
  - 200：成功，返回 LLM 配置列表
- **接口使用示例**：
~~~shell
curl 'http://localhost:3010/v1/llm/list' -H 'Authorization: Bearer <token>'
~~~
~~~json
{
  "data": [
    {"id": "llm001", "name": "OpenAI GPT-4", "provider": "openai"},
    {"id": "llm002", "name": "Qwen-Plus", "provider": "aliyun"}
  ]
}
~~~

---

### 2. 获取 LLM 详情
- **接口路径**：`/v1/llm/detail`
- **方法**：GET
- **描述**：获取指定 LLM 的详细配置信息。
- **查询参数**：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | id | string | 是 | LLM 配置ID |
- **响应**：
  - 200：成功，返回 LLM 详情
- **接口使用示例**：
~~~shell
curl 'http://localhost:3010/v1/llm/detail?id=llm001' -H 'Authorization: Bearer <token>'
~~~
~~~json
{
  "data": {"id": "llm001", "name": "OpenAI GPT-4", "provider": "openai", "api_key": "sk-***"}
}
~~~

---

### 3. 创建 LLM 配置
- **接口路径**：`/v1/llm/create`
- **方法**：POST
- **描述**：创建新的 LLM 配置。
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | name | string | 是 | LLM 名称 |
  | provider | string | 是 | 服务商，如 openai/aliyun 等 |
  | api_key | string | 是 | API Key |
- **响应**：
  - 200：成功，返回新建 LLM 配置信息
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/llm/create' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"name":"Qwen-Plus","provider":"aliyun","api_key":"sk-***"}'
~~~
~~~json
{"data": {"id": "llm003", "name": "Qwen-Plus", "provider": "aliyun"}}
~~~

---

### 4. 更新 LLM 配置
- **接口路径**：`/v1/llm/update`
- **方法**：POST
- **描述**：更新指定 LLM 的配置信息。
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | id | string | 是 | LLM 配置ID |
  | name | string | 否 | 新名称 |
  | api_key | string | 否 | 新 API Key |
- **响应**：
  - 200：成功，返回更新后的 LLM 信息
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/llm/update' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"id":"llm001","name":"OpenAI GPT-4o"}'
~~~
~~~json
{"data": {"id": "llm001", "name": "OpenAI GPT-4o"}}
~~~

---

### 5. 删除 LLM 配置
- **接口路径**：`/v1/llm/delete`
- **方法**：POST
- **描述**：删除指定 LLM 配置。
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | id | string | 是 | LLM 配置ID |
- **响应**：
  - 200：成功，返回操作结果
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/llm/delete' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"id":"llm003"}'
~~~
~~~json
{"data": true}
~~~

---

### 6. 设置 LLM 工厂的 API Key
- **接口路径**：`/v1/llm/set_api_key`
- **方法**：POST
- **描述**：为 LLM 工厂设置 API Key。
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | api_key | string | 是 | API Key |
  | llm_factory | string | 是 | LLM 工厂名称 |
  | base_url | string | 否 | Base URL |
- **响应**：
  - 200：成功，返回操作结果
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/llm/set_api_key' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"api_key":"sk-***","llm_factory":"openai","base_url":"https://api.openai.com"}'
~~~
~~~json
{"data": true}
~~~

---

### 7. 添加自定义 LLM
- **接口路径**：`/v1/llm/add_llm`
- **方法**：POST
- **描述**：添加自定义 LLM。
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | api_base | string | 否 | Base URL |
  | api_key | string | 否 | API Key |
  | llm_factory | string | 否 | LLM 工厂名称 |
  | llm_name | string | 否 | LLM 模型名称 |
  | model_type | string | 否 | 模型类型 |
- **响应**：
  - 200：成功，返回是否成功
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/llm/add_llm' \
  -H 'Content-Type: application/json' \
  --data-raw '{"llm_factory":"openai","llm_name":"gpt-4","api_key":"sk-***","api_base":"https://api.openai.com"}'
~~~
~~~json
{"data": true}
~~~

### 8. 删除 LLM 工厂
- **接口路径**：`/v1/llm/delete_factory`
- **方法**：POST
- **描述**：删除 LLM 工厂。
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | llm_factory | string | 是 | LLM 工厂名称 |
- **响应**：
  - 200：成功，返回是否成功
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/llm/delete_factory' \
  -H 'Content-Type: application/json' \
  --data-raw '{"llm_factory":"openai"}'
~~~
~~~json
{"data": true}
~~~

### 9. 删除自定义 LLM
- **接口路径**：`/v1/llm/delete_llm`
- **方法**：POST
- **描述**：删除自定义 LLM。
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | llm_factory | string | 是 | LLM 工厂名称 |
  | llm_name | string | 是 | LLM 模型名称 |
- **响应**：
  - 200：成功，返回是否成功
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/llm/delete_llm' \
  -H 'Content-Type: application/json' \
  --data-raw '{"llm_factory":"openai","llm_name":"gpt-4"}'
~~~
~~~json
{"data": true}
~~~

### 10. 获取所有 LLM 工厂
- **接口路径**：`/v1/llm/factories`
- **方法**：GET
- **描述**：获取所有 LLM 工厂。
- **响应**：
  - 200：成功，返回工厂列表
- **接口使用示例**：
~~~shell
curl 'http://localhost:3010/v1/llm/factories'
~~~
~~~json
{
  "data": [
    {"name": "openai", "models": ["gpt-3.5", "gpt-4"]}
  ]
}
~~~

### 11. 获取当前用户的所有大模型
- **接口路径**：`/v1/llm/my_llms`
- **方法**：GET
- **描述**：获取当前用户的所有大模型。
- **响应**：
  - 200：成功，返回大模型信息
- **接口使用示例**：
~~~shell
curl 'http://localhost:3010/v1/llm/my_llms'
~~~
~~~json
{
  "data": {
    "openai": {
      "llm": [
        {"name": "gpt-4", "type": "chat", "used_token": 12345}
      ],
      "tags": ["通用"]
    }
  }
}
~~~

### 12. 获取所有 LLM 工具插件元数据
- **接口路径**：`/v1/plugin/llm_tools`
- **方法**：GET
- **描述**：获取所有 LLM 工具插件元数据。
- **请求参数**：无
- **响应**：
  - 200：成功，返回 LLM 工具插件元数据列表
- **接口使用示例**：
~~~shell
curl 'http://localhost:3010/v1/plugin/llm_tools'
~~~
~~~json
{
  "data": [
    {"name": "search", "desc": "搜索工具"},
    {"name": "calculator", "desc": "计算器工具"}
  ]
}
~~~

---

## MCP 服务器相关接口（共7个接口）

### 1. 获取 MCP 服务器列表
- **接口路径**：`/v1/mcp_server/list`
- **方法**：GET
- **描述**：获取所有已配置的 MCP 服务器列表。
- **请求参数**：无
- **响应**：
  - 200：成功，返回 MCP 服务器列表
- **接口使用示例**：
~~~shell
curl 'http://localhost:3010/v1/mcp_server/list' -H 'Authorization: Bearer <token>'
~~~
~~~json
{
  "data": [
    {"id": "mcp001", "name": "MCP-Server-A", "server_type": "openai"},
    {"id": "mcp002", "name": "MCP-Server-B", "server_type": "qwen"}
  ]
}
~~~

---

### 2. 获取 MCP 服务器详情
- **接口路径**：`/v1/mcp_server/detail`
- **方法**：GET
- **描述**：获取指定 MCP 服务器的详细信息。
- **查询参数**：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | mcp_id | string | 是 | MCP 服务器ID |
- **响应**：
  - 200：成功，返回 MCP 服务器详情
- **接口使用示例**：
~~~shell
curl 'http://localhost:3010/v1/mcp_server/detail?mcp_id=mcp001' -H 'Authorization: Bearer <token>'
~~~
~~~json
{
  "data": {"id": "mcp001", "name": "MCP-Server-A", "server_type": "openai", "url": "https://api.openai.com"}
}
~~~

---

### 3. 创建新的 MCP 服务器
- **接口路径**：`/v1/mcp_server/create`
- **方法**：POST
- **描述**：创建新的 MCP 服务器配置。
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | name | string | 是 | 服务器名称 |
  | server_type | string | 是 | 服务器类型 |
  | url | string | 是 | 服务器URL |
  | headers | object | 否 | 请求头配置 |
  | variables | object | 否 | 变量配置 |
- **响应**：
  - 200：成功，返回新建服务器ID
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/mcp_server/create' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"name":"MCP-Server-C","server_type":"openai","url":"https://api.openai.com"}'
~~~
~~~json
{"id": "mcp003"}
~~~

---

### 4. 更新 MCP 服务器信息
- **接口路径**：`/v1/mcp_server/update`
- **方法**：POST
- **描述**：更新 MCP 服务器的配置信息。
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | id | string | 是 | MCP 服务器ID |
  | name | string | 否 | 新名称 |
  | url | string | 否 | 新URL |
  | headers | object | 否 | 请求头配置 |
  | variables | object | 否 | 变量配置 |
- **响应**：
  - 200：成功，返回更新后的服务器信息
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/mcp_server/update' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"id":"mcp001","name":"MCP-Server-A-新"}'
~~~
~~~json
{"data": {"id": "mcp001", "name": "MCP-Server-A-新"}}
~~~

---

### 5. 删除 MCP 服务器
- **接口路径**：`/v1/mcp_server/delete`
- **方法**：POST
- **描述**：删除指定 MCP 服务器。
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | id | string | 是 | MCP 服务器ID |
- **响应**：
  - 200：成功，返回操作结果
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/mcp_server/delete' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"id":"mcp003"}'
~~~
~~~json
{"data": true}
~~~

---

### 6. 导出 MCP 服务器信息
- **接口路径**：`/v1/mcp_server/export`
- **方法**：POST
- **描述**：导出指定 MCP 服务器的信息。
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | mcp_ids | array[string] | 是 | MCP 服务器ID 列表 |
- **响应**：
  - 200：成功，返回导出结果
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/mcp_server/export' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"mcp_ids":["mcp001","mcp002"]}'
~~~
~~~json
{"data": [{"id": "mcp001", "name": "MCP-Server-A"}, {"id": "mcp002", "name": "MCP-Server-B"}]}
~~~

---

### 7. 缓存 MCP 服务器工具
- **接口路径**：`/v1/mcp_server/cache_tools`
- **方法**：POST
- **描述**：为 MCP 服务器缓存工具列表。
- **请求头**：
  - `Authorization` (string, 必填)：API Token
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | mcp_id | string | 是 | MCP 服务器ID |
  | tools | array[object] | 是 | 工具列表 |
- **响应**：
  - 200：成功，返回缓存信息
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/mcp_server/cache_tools' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"mcp_id":"mcp001","tools":[{"name":"toolA"},{"name":"toolB"}]}'
~~~
~~~json
{"data": {"tools": [{"name": "toolA"}, {"name": "toolB"}]}}
~~~

### 8. 批量导出 MCP 服务器
- **接口路径**：`/v1/mcp_server/export`
- **方法**：POST
- **描述**：批量导出 MCP 服务器信息。
- **请求头**：
  - `Authorization` (string, 必填)：API Token
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | mcp_ids | array[string] | 是 | MCP 服务器ID 列表 |
- **响应**：
  - 200：成功，返回导出结果
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/mcp_server/export' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"mcp_ids":["mcp001","mcp002"]}'
~~~
~~~json
{"data": [{"id": "mcp001", "name": "MCP-Server-A"}, {"id": "mcp002", "name": "MCP-Server-B"}]}
~~~

### 9. 批量导入 MCP 服务器
- **接口路径**：`/v1/mcp_server/import`
- **方法**：POST
- **描述**：批量导入 MCP 服务器配置。
- **请求头**：
  - `Authorization` (string, 必填)：API Token
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | mcpServers | object | 是 | MCP 服务器配置字典 |
- **响应**：
  - 200：成功，返回导入结果
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/mcp_server/import' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"mcpServers": {"mcp001": {"name": "MCP-Server-A"}}}'
~~~
~~~json
{"results": [{"id": "mcp001", "name": "MCP-Server-A"}]}
~~~

### 10. 查询多个 MCP 服务器的工具列表
- **接口路径**：`/v1/mcp_server/list_tools`
- **方法**：POST
- **描述**：查询多个 MCP 服务器的工具列表。
- **请求头**：
  - `Authorization` (string, 必填)：API Token
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | mcp_ids | array[string] | 是 | MCP 服务器ID 列表 |
  | timeout | number | 否 | 超时时间（秒） |
- **响应**：
  - 200：成功，返回工具列表
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/mcp_server/list_tools' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"mcp_ids":["mcp001","mcp002"]}'
~~~
~~~json
{"data": {"mcp001": ["toolA"], "mcp002": ["toolB"]}}
~~~

### 11. 删除 MCP 服务器
- **接口路径**：`/v1/mcp_server/rm`
- **方法**：POST
- **描述**：批量删除 MCP 服务器。
- **请求头**：
  - `Authorization` (string, 必填)：API Token
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | mcp_ids | array[string] | 是 | MCP 服务器ID 列表 |
- **响应**：
  - 200：成功，返回是否成功
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/mcp_server/rm' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"mcp_ids":["mcp001","mcp002"]}'
~~~
~~~json
{"data": true}
~~~

### 12. 测试 MCP 服务器连通性
- **接口路径**：`/v1/mcp_server/test_mcp`
- **方法**：POST
- **描述**：测试 MCP 服务器连通性。
- **请求头**：
  - `Authorization` (string, 必填)：API Token
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | server_type | string | 是 | 服务器类型 |
  | url | string | 是 | MCP 服务器URL |
  | headers | object | 否 | 请求头 |
  | variables | object | 否 | 变量配置 |
  | timeout | number | 否 | 超时时间 |
- **响应**：
  - 200：成功，返回测试结果
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/mcp_server/test_mcp' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"server_type":"openai","url":"https://api.openai.com"}'
~~~
~~~json
{"data": [{"tool": "toolA", "status": "ok"}]}
~~~

### 13. 测试 MCP 服务器工具
- **接口路径**：`/v1/mcp_server/test_tool`
- **方法**：POST
- **描述**：测试指定 MCP 服务器的工具。
- **请求头**：
  - `Authorization` (string, 必填)：API Token
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | mcp_id | string | 是 | MCP 服务器ID |
  | tool_name | string | 是 | 工具名称 |
  | arguments | object | 否 | 工具参数 |
  | timeout | number | 否 | 超时时间 |
- **响应**：
  - 200：成功，返回测试结果
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/mcp_server/test_tool' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"mcp_id":"mcp001","tool_name":"toolA","arguments":{}}'
~~~
~~~json
{"data": {"toolA": "ok"}}
~~~

---

## 插件（Plugin）相关接口（共8个接口）

### 1. 获取插件列表
- **接口路径**：`/v1/plugin/list`
- **方法**：GET
- **描述**：获取所有已安装插件的列表。
- **请求参数**：无
- **响应**：
  - 200：成功，返回插件列表
- **接口使用示例**：
~~~shell
curl 'http://localhost:3010/v1/plugin/list' -H 'Authorization: Bearer <token>'
~~~
~~~json
{
  "data": [
    {"id": "plugin001", "name": "搜索插件", "enabled": true},
    {"id": "plugin002", "name": "翻译插件", "enabled": false}
  ]
}
~~~

---

### 2. 获取插件详情
- **接口路径**：`/v1/plugin/detail`
- **方法**：GET
- **描述**：获取指定插件的详细信息。
- **查询参数**：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | id | string | 是 | 插件ID |
- **响应**：
  - 200：成功，返回插件详情
- **接口使用示例**：
~~~shell
curl 'http://localhost:3010/v1/plugin/detail?id=plugin001' -H 'Authorization: Bearer <token>'
~~~
~~~json
{
  "data": {"id": "plugin001", "name": "搜索插件", "enabled": true, "config": {}}
}
~~~

---

### 3. 创建插件
- **接口路径**：`/v1/plugin/create`
- **方法**：POST
- **描述**：创建新的插件。
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | name | string | 是 | 插件名称 |
  | config | object | 否 | 插件配置 |
- **响应**：
  - 200：成功，返回新建插件信息
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/plugin/create' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"name":"天气插件","config":{}}'
~~~
~~~json
{"data": {"id": "plugin003", "name": "天气插件"}}
~~~

---

### 4. 更新插件
- **接口路径**：`/v1/plugin/update`
- **方法**：POST
- **描述**：更新指定插件的配置信息。
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | id | string | 是 | 插件ID |
  | name | string | 否 | 新名称 |
  | config | object | 否 | 新配置 |
- **响应**：
  - 200：成功，返回更新后的插件信息
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/plugin/update' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"id":"plugin001","name":"搜索插件Pro"}'
~~~
~~~json
{"data": {"id": "plugin001", "name": "搜索插件Pro"}}
~~~

---

### 5. 删除插件
- **接口路径**：`/v1/plugin/delete`
- **方法**：POST
- **描述**：删除指定插件。
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | id | string | 是 | 插件ID |
- **响应**：
  - 200：成功，返回操作结果
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/plugin/delete' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"id":"plugin003"}'
~~~
~~~json
{"data": true}
~~~

---

### 6. 启用插件
- **接口路径**：`/v1/plugin/enable`
- **方法**：POST
- **描述**：启用指定插件。
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | id | string | 是 | 插件ID |
- **响应**：
  - 200：成功，返回操作结果
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/plugin/enable' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"id":"plugin001"}'
~~~
~~~json
{"data": true}
~~~

---

### 7. 禁用插件
- **接口路径**：`/v1/plugin/disable`
- **方法**：POST
- **描述**：禁用指定插件。
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | id | string | 是 | 插件ID |
- **响应**：
  - 200：成功，返回操作结果
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/plugin/disable' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"id":"plugin001"}'
~~~
~~~json
{"data": true}
~~~

---

### 8. 调用插件
- **接口路径**：`/v1/plugin/call`
- **方法**：POST
- **描述**：调用指定插件执行操作。
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | id | string | 是 | 插件ID |
  | params | object | 否 | 调用参数 |
- **响应**：
  - 200：成功，返回插件执行结果
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/plugin/call' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"id":"plugin001","params":{"query":"天气"}}'
~~~
~~~json
{"data": {"result": "今天天气晴"}}
~~~

---

## 对话（Dialog/Conversation）相关接口（共14个接口）

### 1. 获取对话列表
- **接口路径**：`/v1/dialog/list`
- **方法**：GET
- **描述**：获取当前用户的所有对话列表。
- **请求参数**：无
- **响应**：
  - 200：成功，返回对话列表
- **接口使用示例**：
~~~shell
curl 'http://localhost:3010/v1/dialog/list' -H 'Authorization: Bearer <token>'
~~~
~~~json
{
  "data": [
    {"id": "dialog001", "title": "与AI助手的对话"},
    {"id": "dialog002", "title": "项目讨论"}
  ]
}
~~~

### 2. 创建对话
- **接口路径**：`/v1/dialog/create`
- **方法**：POST
- **描述**：创建新的对话。
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | title | string | 是 | 对话标题 |
- **响应**：
  - 200：成功，返回新建对话信息
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/dialog/create' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"title":"新对话"}'
~~~
~~~json
{"data": {"id": "dialog003", "title": "新对话"}}
~~~

### 3. 更新对话
- **接口路径**：`/v1/dialog/update`
- **方法**：POST
- **描述**：更新指定对话的标题。
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | id | string | 是 | 对话ID |
  | title | string | 是 | 新标题 |
- **响应**：
  - 200：成功，返回更新后的对话信息
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/dialog/update' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"id":"dialog001","title":"AI助手对话（更新）"}'
~~~
~~~json
{"data": {"id": "dialog001", "title": "AI助手对话（更新）"}}
~~~

### 4. 删除对话
- **接口路径**：`/v1/dialog/delete`
- **方法**：POST
- **描述**：删除指定对话。
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | id | string | 是 | 对话ID |
- **响应**：
  - 200：成功，返回操作结果
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/dialog/delete' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"id":"dialog003"}'
~~~
~~~json
{"data": true}
~~~

---

### 5. 重命名对话
- **接口路径**：`/v1/dialog/rename`
- **方法**：POST
- **描述**：重命名指定对话。
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | id | string | 是 | 对话ID |
  | title | string | 是 | 新标题 |
- **响应**：
  - 200：成功，返回更新后的对话信息
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/dialog/rename' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"id":"dialog002","title":"项目讨论（重命名）"}'
~~~
~~~json
{"data": {"id": "dialog002", "title": "项目讨论（重命名）"}}
~~~

---

### 6. 清空对话内容
- **接口路径**：`/v1/dialog/clear`
- **方法**：POST
- **描述**：清空指定对话的所有消息内容。
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | id | string | 是 | 对话ID |
- **响应**：
  - 200：成功，返回操作结果
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/dialog/clear' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"id":"dialog001"}'
~~~
~~~json
{"data": true}
~~~

---

### 7. 对话补全
- **接口路径**：`/v1/dialog/completions`
- **方法**：POST
- **描述**：对话补全，生成 AI 回复。
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | dialog_id | string | 是 | 对话ID |
  | messages | array[object] | 是 | 消息内容 |
  | stream | boolean | 否 | 是否流式返回 |
- **响应**：
  - 200：成功，返回补全结果
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/dialog/completions' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"dialog_id":"dialog001","messages":[{"role":"user","content":"你好"}]}'
~~~
~~~json
{"data": {"reply": "你好，有什么可以帮您？"}}
~~~

---

### 8. 获取会话列表
- **接口路径**：`/v1/conversation/list`
- **方法**：GET
- **描述**：获取指定对话下的所有会话列表。
- **查询参数**：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | dialog_id | string | 是 | 对话ID |
- **响应**：
  - 200：成功，返回会话列表
- **接口使用示例**：
~~~shell
curl 'http://localhost:3010/v1/conversation/list?dialog_id=dialog001' -H 'Authorization: Bearer <token>'
~~~
~~~json
{
  "data": [
    {"id": "conv001", "content": "你好"},
    {"id": "conv002", "content": "请帮我总结一下"}
  ]
}
~~~

---

### 9. 获取会话详情
- **接口路径**：`/v1/conversation/get`
- **方法**：GET
- **描述**：获取指定会话的详细信息。
- **查询参数**：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | conversation_id | string | 是 | 会话ID |
- **响应**：
  - 200：成功，返回会话详情
- **接口使用示例**：
~~~shell
curl 'http://localhost:3010/v1/conversation/get?conversation_id=conv001' -H 'Authorization: Bearer <token>'
~~~
~~~json
{
  "data": {"id": "conv001", "content": "你好", "created_at": "2024-07-01T10:00:00Z"}
}
~~~

---

### 10. SSE 获取对话详情
- **接口路径**：`/v1/conversation/getsse/{dialog_id}`
- **方法**：GET
- **描述**：通过 SSE 实时获取指定对话的详情。
- **路径参数**：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | dialog_id | string | 是 | 对话ID |
- **响应**：
  - 200：成功，返回对话详情（SSE 流）
- **接口使用示例**：
~~~shell
curl 'http://localhost:3010/v1/conversation/getsse/dialog001' -H 'Authorization: Bearer <token>'
~~~
~~~json
{
  "data": {"id": "dialog001", "title": "与AI助手的对话", "messages": []}
}
~~~

---

### 11. 删除会话消息
- **接口路径**：`/v1/conversation/delete_msg`
- **方法**：POST
- **描述**：删除指定会话中的消息。
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | conversation_id | string | 是 | 会话ID |
  | message_id | string | 是 | 消息ID |
- **响应**：
  - 200：成功，返回删除后的会话信息
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/conversation/delete_msg' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"conversation_id":"conv001","message_id":"msg001"}'
~~~
~~~json
{"data": {"id": "conv001", "content": "你好"}}
~~~

---

### 12. 获取会话脑图
- **接口路径**：`/v1/conversation/mindmap`
- **方法**：POST
- **描述**：获取指定会话的脑图信息。
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | kb_ids | array[string] | 是 | 知识库ID列表 |
  | question | string | 是 | 问题 |
- **响应**：
  - 200：成功，返回脑图信息
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/conversation/mindmap' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"kb_ids":["kb001"],"question":"什么是RAG？"}'
~~~
~~~json
{"data": {"mindmap": {}}}
~~~

---

### 13. 会话补全
- **接口路径**：`/v1/conversation/completions`
- **方法**：POST
- **描述**：对会话进行补全，生成 AI 回复。
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | conversation_id | string | 是 | 会话ID |
  | messages | array[object] | 是 | 消息内容 |
  | stream | boolean | 否 | 是否流式返回 |
- **响应**：
  - 200：成功，返回补全结果
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/conversation/completions' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"conversation_id":"conv001","messages":[{"role":"user","content":"你好"}]}'
~~~
~~~json
{"data": {"reply": "你好，有什么可以帮您？"}}
~~~

---

## 画布（Canvas）相关接口（共18个接口）

### 1. 获取当前用户的画布列表
- **接口路径**：`/v1/canvas/list`
- **方法**：GET
- **描述**：获取当前用户拥有的所有画布。
- **请求参数**：无
- **响应**：
  - 200：成功，返回画布列表
- **接口使用示例**：
~~~shell
curl 'http://localhost:3010/v1/canvas/list' -H 'Authorization: Bearer <token>'
~~~
~~~json
{
  "data": [
    {"id": "canvas001", "name": "流程A"},
    {"id": "canvas002", "name": "流程B"}
  ]
}
~~~

---

### 2. 获取团队画布列表
- **接口路径**：`/v1/canvas/listteam`
- **方法**：GET
- **描述**：获取团队下的所有画布。
- **查询参数**：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | keywords | string | 否 | 关键字搜索 |
  | page | integer | 否 | 页码 |
  | page_size | integer | 否 | 每页数量 |
  | orderby | string | 否 | 排序字段 |
  | desc | boolean | 否 | 是否降序 |
- **响应**：
  - 200：成功，返回团队画布列表
- **接口使用示例**：
~~~shell
curl 'http://localhost:3010/v1/canvas/listteam?page=1&page_size=10' -H 'Authorization: Bearer <token>'
~~~
~~~json
{
  "data": {
    "kbs": [
      {"id": "canvas003", "name": "团队流程A"}
    ],
    "total": 1
  }
}
~~~

---

### 3. 重置画布
- **接口路径**：`/v1/canvas/reset`
- **方法**：POST
- **描述**：重置指定画布。
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | id | string | 是 | 画布ID |
- **响应**：
  - 200：成功，返回重置后的画布DSL
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/canvas/reset' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"id":"canvas001"}'
~~~
~~~json
{"data": {"dsl": {}}}
~~~

---

### 4. 删除画布
- **接口路径**：`/v1/canvas/rm`
- **方法**：POST
- **描述**：删除指定画布。
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | canvas_ids | array[string] | 是 | 画布ID列表 |
- **响应**：
  - 200：成功，返回操作结果
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/canvas/rm' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"canvas_ids":["canvas001"]}'
~~~
~~~json
{"data": true}
~~~

---

### 5. 获取画布详情
- **接口路径**：`/v1/canvas/get`
- **方法**：GET
- **描述**：获取指定画布的详细信息。
- **查询参数**：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | id | string | 是 | 画布ID |
- **响应**：
  - 200：成功，返回画布详情
- **接口使用示例**：
~~~shell
curl 'http://localhost:3010/v1/canvas/get?id=canvas001' -H 'Authorization: Bearer <token>'
~~~
~~~json
{
  "data": {"id": "canvas001", "name": "流程A", "dsl": {}}
}
~~~

---

### 6. 更新画布
- **接口路径**：`/v1/canvas/update`
- **方法**：POST
- **描述**：更新指定画布的配置信息。
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | id | string | 是 | 画布ID |
  | dsl | object | 是 | 画布DSL配置 |
- **响应**：
  - 200：成功，返回更新后的画布信息
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/canvas/update' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"id":"canvas001","dsl":{}}'
~~~
~~~json
{"data": {"id": "canvas001", "dsl": {}}}
~~~

---

### 7. 创建画布
- **接口路径**：`/v1/canvas/create`
- **方法**：POST
- **描述**：创建新的画布。
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | name | string | 是 | 画布名称 |
  | dsl | object | 否 | 画布DSL配置 |
- **响应**：
  - 200：成功，返回新建画布信息
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/canvas/create' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"name":"新流程","dsl":{}}'
~~~
~~~json
{"data": {"id": "canvas004", "name": "新流程"}}
~~~

---

### 8. 获取组件输入元素
- **接口路径**：`/v1/canvas/component`
- **方法**：GET
- **描述**：获取画布可用的组件输入元素。
- **请求参数**：无
- **响应**：
  - 200：成功，返回组件输入元素列表
- **接口使用示例**：
~~~shell
curl 'http://localhost:3010/v1/canvas/component' -H 'Authorization: Bearer <token>'
~~~
~~~json
{
  "data": [
    {"type": "input", "label": "文本输入"},
    {"type": "select", "label": "下拉选择"}
  ]
}
~~~

### 9. 画布推理
- **接口路径**：`/v1/canvas/completion`
- **方法**：POST
- **描述**：执行画布推理。
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | canvas_id | string | 是 | 画布ID |
  | input | object | 是 | 推理输入 |
- **响应**：
  - 200：成功，返回推理结果
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/canvas/completion' \
  -H 'Content-Type: application/json' \
  --data-raw '{"canvas_id":"canvas001","input":{}}'
~~~
~~~json
{"result": {}}
~~~

### 10. 画布调试
- **接口路径**：`/v1/canvas/debug`
- **方法**：POST
- **描述**：调试画布组件。
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | canvas_id | string | 是 | 画布ID |
  | node_id | string | 是 | 组件ID |
  | input | object | 是 | 输入内容 |
- **响应**：
  - 200：成功，返回调试结果
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/canvas/debug' \
  -H 'Content-Type: application/json' \
  --data-raw '{"canvas_id":"canvas001","node_id":"node01","input":{}}'
~~~
~~~json
{"debug": {}}
~~~

### 11. 获取画布详情
- **接口路径**：`/v1/canvas/get/{canvas_id}`
- **方法**：GET
- **描述**：获取指定画布的详细信息。
- **路径参数**：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | canvas_id | string | 是 | 画布ID |
- **响应**：
  - 200：成功，返回画布详情
- **接口使用示例**：
~~~shell
curl 'http://localhost:3010/v1/canvas/get/canvas001'
~~~
~~~json
{"data": {"id": "canvas001", "name": "流程A", "dsl": {}}}
~~~

### 12. 获取画布历史版本列表
- **接口路径**：`/v1/canvas/getlistversion/{canvas_id}`
- **方法**：GET
- **描述**：获取指定画布的历史版本列表。
- **路径参数**：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | canvas_id | string | 是 | 画布ID |
- **响应**：
  - 200：成功，返回历史版本列表
- **接口使用示例**：
~~~shell
curl 'http://localhost:3010/v1/canvas/getlistversion/canvas001'
~~~
~~~json
{"versions": [{"id": "v1", "created_at": "2024-07-01T10:00:00Z"}]}
~~~

### 13. SSE 获取画布详情
- **接口路径**：`/v1/canvas/getsse/{canvas_id}`
- **方法**：GET
- **描述**：通过 SSE 实时获取指定画布的详情。
- **路径参数**：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | canvas_id | string | 是 | 画布ID |
- **响应**：
  - 200：成功，返回画布详情（SSE 流）
- **接口使用示例**：
~~~shell
curl 'http://localhost:3010/v1/canvas/getsse/canvas001'
~~~
~~~json
{"data": {"id": "canvas001", "name": "流程A", "dsl": {}}}
~~~

### 14. 获取指定历史版本详情
- **接口路径**：`/v1/canvas/getversion/{version_id}`
- **方法**：GET
- **描述**：获取指定历史版本的画布详情。
- **路径参数**：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | version_id | string | 是 | 版本ID |
- **响应**：
  - 200：成功，返回历史版本详情
- **接口使用示例**：
~~~shell
curl 'http://localhost:3010/v1/canvas/getversion/v1'
~~~
~~~json
{"data": {"id": "canvas001", "dsl": {}}}
~~~

### 15. 获取画布组件输入元素
- **接口路径**：`/v1/canvas/input_elements`
- **方法**：GET
- **描述**：获取画布可用的组件输入元素。
- **响应**：
  - 200：成功，返回组件输入元素列表
- **接口使用示例**：
~~~shell
curl 'http://localhost:3010/v1/canvas/input_elements'
~~~
~~~json
{"data": [
  {"type": "input", "label": "文本输入"},
  {"type": "select", "label": "下拉选择"}
]}
~~~

### 16. 设置画布属性
- **接口路径**：`/v1/canvas/setting`
- **方法**：POST
- **描述**：设置画布属性。
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | canvas_id | string | 是 | 画布ID |
  | settings | object | 是 | 属性设置 |
- **响应**：
  - 200：成功，返回设置结果
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/canvas/setting' \
  -H 'Content-Type: application/json' \
  --data-raw '{"canvas_id":"canvas001","settings":{"theme":"dark"}}'
~~~
~~~json
{"data": true}
~~~

### 17. 获取所有画布模板
- **接口路径**：`/v1/canvas/templates`
- **方法**：GET
- **描述**：获取所有画布模板。
- **响应**：
  - 200：成功，返回模板列表
- **接口使用示例**：
~~~shell
curl 'http://localhost:3010/v1/canvas/templates'
~~~
~~~json
{"templates": [{"id": "tpl001", "name": "标准流程"}]}
~~~

### 18. 测试数据库连接
- **接口路径**：`/v1/canvas/test_db_connect`
- **方法**：POST
- **描述**：测试数据库连接。
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | db_config | object | 是 | 数据库配置 |
- **响应**：
  - 200：成功，返回测试结果
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/canvas/test_db_connect' \
  -H 'Content-Type: application/json' \
  --data-raw '{"db_config":{}}'
~~~
~~~json
{"success": true}
~~~

---

## File2Document 相关接口（共2个接口）

### 1. 文件转文档并插入知识库
- **接口路径**：`/v1/file2document/convert`
- **方法**：POST
- **描述**：将上传的文件转换为文档并插入指定知识库。
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | file_id | string | 是 | 文件ID |
  | kb_id | string | 是 | 知识库ID |
- **响应**：
  - 200：成功，返回插入结果
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/file2document/convert' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"file_id":"file001","kb_id":"kb001"}'
~~~
~~~json
{"data": {"doc_id": "doc001", "kb_id": "kb001"}}
~~~

---

### 2. 删除文件与文档映射
- **接口路径**：`/v1/file2document/rm`
- **方法**：POST
- **描述**：删除文件与文档的映射关系。
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | file_ids | array[string] | 是 | 文件ID列表 |
- **响应**：
  - 200：成功，返回操作结果
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/file2document/rm' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"file_ids":["file001","file002"]}'
~~~
~~~json
{"data": true}
~~~

---

## 知识库（KnowledgeBase/KB）相关接口（共4个接口）

### 1. 创建知识库
- **接口路径**：`/v1/kb/create`
- **方法**：POST
- **描述**：创建新的知识库。
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | name | string | 是 | 知识库名称 |
- **响应**：
  - 200：成功，返回知识库ID
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/kb/create' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"name":"新知识库"}'
~~~
~~~json
{"kb_id": "kb002"}
~~~

---

### 2. 获取知识库详情
- **接口路径**：`/v1/kb/detail`
- **方法**：GET
- **描述**：获取指定知识库的详细信息。
- **查询参数**：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | kb_id | string | 是 | 知识库ID |
- **响应**：
  - 200：成功，返回知识库详情
- **接口使用示例**：
~~~shell
curl 'http://localhost:3010/v1/kb/detail?kb_id=kb001' -H 'Authorization: Bearer <token>'
~~~
~~~json
{
  "data": {"id": "kb001", "name": "产品知识库", "desc": "产品相关文档"}
}
~~~

---

### 3. 获取知识库列表
- **接口路径**：`/v1/kb/list`
- **方法**：POST
- **描述**：获取知识库列表，支持分页和关键词过滤。
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | owner_ids | array[string] | 否 | 所有者ID列表 |
- **查询参数**：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | keywords | string | 否 | 关键词 |
  | page | integer | 否 | 页码 |
  | page_size | integer | 否 | 每页数量 |
- **响应**：
  - 200：成功，返回知识库列表
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/kb/list?page=1&page_size=10' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"owner_ids":["user001"]}'
~~~
~~~json
{
  "kbs": [
    {"id": "kb001", "name": "产品知识库"},
    {"id": "kb002", "name": "新知识库"}
  ],
  "total": 2
}
~~~

---

### 4. 删除知识库
- **接口路径**：`/v1/kb/rm`
- **方法**：POST
- **描述**：删除指定知识库。
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | kb_id | string | 是 | 知识库ID |
- **响应**：
  - 200：成功，返回操作结果
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/kb/rm' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"kb_id":"kb002"}'
~~~
~~~json
{"data": true}
~~~

---

### 5. 获取多个知识库的标签列表
- **接口路径**：`/v1/kb/tags`
- **方法**：GET
- **描述**：获取多个知识库的标签列表。
- **请求头**：
  - `Authorization` (string, 必填)：API Token
- **查询参数**：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | kb_ids | string | 是 | 知识库ID列表（逗号分隔） |
- **响应**：
  - 200：成功，返回标签列表
- **接口使用示例**：
~~~shell
curl 'http://localhost:3010/v1/kb/tags?kb_ids=kb001,kb002' -H 'Authorization: Bearer <token>'
~~~
~~~json
{
  "data": ["标签A", "标签B"]
}
~~~

### 6. 获取指定知识库的标签列表
- **接口路径**：`/v1/kb/{kb_id}/tags`
- **方法**：GET
- **描述**：获取指定知识库的标签列表。
- **请求头**：
  - `Authorization` (string, 必填)：API Token
- **路径参数**：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | kb_id | string | 是 | 知识库ID |
- **响应**：
  - 200：成功，返回标签列表
- **接口使用示例**：
~~~shell
curl 'http://localhost:3010/v1/kb/kb001/tags' -H 'Authorization: Bearer <token>'
~~~
~~~json
{
  "data": ["标签A", "标签B"]
}
~~~

### 7. 重命名知识库标签
- **接口路径**：`/v1/kb/{kb_id}/rename_tag`
- **方法**：POST
- **描述**：重命名指定知识库的标签。
- **请求头**：
  - `Authorization` (string, 必填)：API Token
- **路径参数**：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | kb_id | string | 是 | 知识库ID |
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | from_tag | string | 是 | 原标签名 |
  | to_tag | string | 是 | 新标签名 |
- **响应**：
  - 200：成功，返回是否成功
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/kb/kb001/rename_tag' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"from_tag":"旧标签","to_tag":"新标签"}'
~~~
~~~json
{"data": true}
~~~

### 8. 删除知识库标签
- **接口路径**：`/v1/kb/{kb_id}/rm_tags`
- **方法**：POST
- **描述**：删除指定知识库的标签。
- **请求头**：
  - `Authorization` (string, 必填)：API Token
- **路径参数**：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | kb_id | string | 是 | 知识库ID |
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | tags | array[string] | 是 | 要删除的标签列表 |
- **响应**：
  - 200：成功，返回是否成功
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/kb/kb001/rm_tags' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"tags":["标签A","标签B"]}'
~~~
~~~json
{"data": true}
~~~

---

## Langfuse 相关接口（共6个接口）

### 1. Langfuse 追踪数据
- **接口路径**：`/v1/langfuse/track`
- **方法**：POST
- **描述**：上报 Langfuse 追踪数据。
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | event | string | 是 | 事件类型 |
  | data | object | 是 | 事件数据 |
- **响应**：
  - 200：成功，返回追踪结果
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/langfuse/track' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"event":"chat","data":{"msg":"hello"}}'
~~~
~~~json
{"data": true}
~~~

### 2. 获取 Langfuse 数据列表
- **接口路径**：`/v1/langfuse/list`
- **方法**：GET
- **描述**：获取 Langfuse 追踪数据列表。
- **请求参数**：无
- **响应**：
  - 200：成功，返回数据列表
- **接口使用示例**：
~~~shell
curl 'http://localhost:3010/v1/langfuse/list' -H 'Authorization: Bearer <token>'
~~~
~~~json
{
  "data": [
    {"id": "track001", "event": "chat", "data": {"msg": "hello"}}
  ]
}
~~~

### 3. 获取 Langfuse API Key
- **接口路径**：`/v1/langfuse/api_key`
- **方法**：GET
- **描述**：获取 Langfuse API Key 及配置信息。
- **响应**：
  - 200：成功，返回 API Key 信息
- **接口使用示例**：
~~~shell
curl 'http://localhost:3010/v1/langfuse/api_key'
~~~
~~~json
{
  "host": "https://langfuse.example.com",
  "project_id": "proj_001",
  "project_name": "演示项目",
  "public_key": "pk-***",
  "secret_key": "sk-***",
  "tenant_id": "tenant_001"
}
~~~

### 4. 设置 Langfuse API Key
- **接口路径**：`/v1/langfuse/api_key`
- **方法**：POST
- **描述**：设置 Langfuse API Key。
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | host | string | 是 | Langfuse Host |
  | public_key | string | 是 | Public Key |
  | secret_key | string | 是 | Secret Key |
- **响应**：
  - 200：成功，返回配置信息
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/langfuse/api_key' \
  -H 'Content-Type: application/json' \
  --data-raw '{"host":"https://langfuse.example.com","public_key":"pk-***","secret_key":"sk-***"}'
~~~
~~~json
{
  "host": "https://langfuse.example.com",
  "public_key": "pk-***",
  "secret_key": "sk-***",
  "tenant_id": "tenant_001"
}
~~~

### 5. 更新 Langfuse API Key
- **接口路径**：`/v1/langfuse/api_key`
- **方法**：PUT
- **描述**：更新 Langfuse API Key。
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | host | string | 是 | Langfuse Host |
  | public_key | string | 是 | Public Key |
  | secret_key | string | 是 | Secret Key |
- **响应**：
  - 200：成功，返回配置信息
- **接口使用示例**：
~~~shell
curl -X PUT 'http://localhost:3010/v1/langfuse/api_key' \
  -H 'Content-Type: application/json' \
  --data-raw '{"host":"https://langfuse.example.com","public_key":"pk-***","secret_key":"sk-***"}'
~~~
~~~json
{
  "host": "https://langfuse.example.com",
  "public_key": "pk-***",
  "secret_key": "sk-***",
  "tenant_id": "tenant_001"
}
~~~

### 6. 删除 Langfuse API Key
- **接口路径**：`/v1/langfuse/api_key`
- **方法**：DELETE
- **描述**：删除 Langfuse API Key。
- **响应**：
  - 200：成功，返回是否成功
- **接口使用示例**：
~~~shell
curl -X DELETE 'http://localhost:3010/v1/langfuse/api_key'
~~~
~~~json
{"data": true}
~~~

---

## SearchApp 相关接口（共2个接口）

### 1. 搜索应用查询
- **接口路径**：`/v1/search/query`
- **方法**：POST
- **描述**：对应用进行搜索查询。
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | query | string | 是 | 查询关键词 |
  | filters | object | 否 | 过滤条件 |
- **响应**：
  - 200：成功，返回搜索结果
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/search/query' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"query":"AI","filters":{}}'
~~~
~~~json
{"data": [{"id": "app001", "name": "AI助手"}]}
~~~

---

### 2. 搜索建议
- **接口路径**：`/v1/search/suggest`
- **方法**：GET
- **描述**：获取搜索建议关键词。
- **查询参数**：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | q | string | 是 | 查询前缀 |
- **响应**：
  - 200：成功，返回建议列表
- **接口使用示例**：
~~~shell
curl 'http://localhost:3010/v1/search/suggest?q=AI' -H 'Authorization: Bearer <token>'
~~~
~~~json
{
  "data": ["AI助手", "AI写作"]
}
~~~

---

### 3. 创建搜索应用
- **接口路径**：`/v1/search/create`
- **方法**：POST
- **描述**：创建新的搜索应用。
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | name | string | 是 | 搜索应用名称 |
  | description | string | 否 | 描述 |
- **响应**：
  - 200：成功，返回搜索应用ID
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/search/create' \
  -H 'Content-Type: application/json' \
  --data-raw '{"name":"AI助手","description":"智能搜索"}'
~~~
~~~json
{"search_id": "search_001"}
~~~

### 4. 获取搜索应用详情
- **接口路径**：`/v1/search/detail`
- **方法**：GET
- **描述**：获取指定搜索应用的详细信息。
- **查询参数**：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | search_id | string | 是 | 搜索应用ID |
- **响应**：
  - 200：成功，返回搜索应用详情
- **接口使用示例**：
~~~shell
curl 'http://localhost:3010/v1/search/detail?search_id=search_001'
~~~
~~~json
{
  "data": {"id": "search_001", "name": "AI助手", "description": "智能搜索"}
}
~~~

### 5. 获取搜索应用列表
- **接口路径**：`/v1/search/list`
- **方法**：POST
- **描述**：获取搜索应用列表，支持分页和关键词过滤。
- **查询参数**：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | keywords | string | 否 | 关键词 |
  | page | integer | 否 | 页码 |
  | page_size | integer | 否 | 每页数量 |
- **响应**：
  - 200：成功，返回搜索应用列表
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/search/list?page=1&page_size=10&keywords=AI助手'
~~~
~~~json
{
  "search_apps": [
    {"id": "search_001", "name": "AI助手"}
  ],
  "total": 1
}
~~~

### 6. 删除搜索应用
- **接口路径**：`/v1/search/rm`
- **方法**：POST
- **描述**：删除指定搜索应用。
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | search_id | string | 是 | 搜索应用ID |
- **响应**：
  - 200：成功，返回是否成功
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/search/rm' \
  -H 'Content-Type: application/json' \
  --data-raw '{"search_id":"search_001"}'
~~~
~~~json
{"data": true}
~~~

---

## OAuth 相关接口（共2个接口）

### 1. OAuth 登录
- **接口路径**：`/v1/oauth/login`
- **方法**：POST
- **描述**：发起 OAuth 登录流程。
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | provider | string | 是 | 第三方平台名称（如 github、wechat 等） |
  | redirect_uri | string | 是 | 回调地址 |
- **响应**：
  - 200：成功，返回授权跳转链接
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/oauth/login' \
  -H 'Content-Type: application/json' \
  --data-raw '{"provider":"github","redirect_uri":"https://yourapp.com/callback"}'
~~~
~~~json
{"url": "https://github.com/login/oauth/authorize?..."}
~~~

### 2. OAuth 回调
- **接口路径**：`/v1/oauth/callback`
- **方法**：GET
- **描述**：OAuth 登录回调，处理第三方平台返回的授权信息。
- **查询参数**：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | code | string | 是 | 授权码 |
  | state | string | 否 | 状态参数 |
- **响应**：
  - 200：成功，返回用户信息或 Token
- **接口使用示例**：
~~~shell
curl 'http://localhost:3010/v1/oauth/callback?code=abc123&state=xyz'
~~~
~~~json
{"token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."}
~~~

---

## Auth 相关接口（共3个接口）

### 1. 认证登录
- **接口路径**：`/v1/auth/login`
- **方法**：POST
- **描述**：用户认证登录，获取 Token。
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | username | string | 是 | 用户名/邮箱/手机号 |
  | password | string | 是 | 密码 |
- **响应**：
  - 200：成功，返回 Token 信息
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/auth/login' \
  -H 'Content-Type: application/json' \
  --data-raw '{"username":"zhangsan","password":"123456"}'
~~~
~~~json
{"token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."}
~~~

### 2. 认证登出
- **接口路径**：`/v1/auth/logout`
- **方法**：POST
- **描述**：用户认证登出，注销当前 Token。
- **请求参数**：无
- **响应**：
  - 200：成功
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/auth/logout' -H 'Authorization: Bearer <token>'
~~~
~~~json
{"message": "logout success"}
~~~

### 3. 刷新认证 Token
- **接口路径**：`/v1/auth/refresh`
- **方法**：POST
- **描述**：刷新认证 Token。
- **请求参数**：无
- **响应**：
  - 200：成功，返回新的 Token
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/auth/refresh' -H 'Authorization: Bearer <token>'
~~~
~~~json
{"token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."}
~~~

---

## API 相关接口（共13个接口）

### 1. 对话补全（流式/非流式）
- **接口路径**：`/v1/api/completion`
- **方法**：POST
- **描述**：对话补全（支持流式/非流式）。
- **请求头**：
  - `Authorization` (string, 必填)：API Token
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | conversation_id | string | 否 | 会话ID |
  | messages | array[object] | 否 | 消息内容 |
  | stream | boolean | 否 | 是否流式 |
- **响应**：
  - 200：成功，返回补全结果
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/api/completion' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"conversation_id":"conv_001","messages":[{"role":"user","content":"你好"}],"stream":false}'
~~~
~~~json
{
  "data": {
    "result": "您好，有什么可以帮您？"
  }
}
~~~

---

### 2. FAQ 智能补全
- **接口路径**：`/v1/api/completion_aibotk`
- **方法**：POST
- **描述**：FAQ 智能补全。
- **请求头**：
  - `Authorization` (string, 必填)：API Token
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | conversation_id | string | 否 | 会话ID |
  | word | string | 否 | 关键词 |
- **响应**：
  - 200：成功，返回补全结果
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/api/completion_aibotk' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"conversation_id":"conv_001","word":"RAGFlow"}'
~~~
~~~json
{
  "data": {
    "result": "RAGFlow 是一套..."
  }
}
~~~

---

### 3. 获取会话详情
- **接口路径**：`/v1/api/conversation/{conversation_id}`
- **方法**：GET
- **描述**：获取指定会话详情。
- **路径参数**：
  - `conversation_id` (string, 必填)：会话ID
- **响应**：
  - 200：成功，返回会话详情
- **接口使用示例**：
~~~shell
curl 'http://localhost:3010/v1/api/conversation/conv_001' \
  -H 'Authorization: Bearer <token>'
~~~
~~~json
{
  "data": {
    "id": "conv_001",
    "messages": [
      {"role": "user", "content": "你好"}
    ]
  }
}
~~~

---

### 4. 删除文档
- **接口路径**：`/v1/api/document`
- **方法**：DELETE
- **描述**：删除指定文档。
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | doc_id | string | 是 | 文档ID |
- **响应**：
  - 200：成功
- **接口使用示例**：
~~~shell
curl -X DELETE 'http://localhost:3010/v1/api/document' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"doc_id":"doc_001"}'
~~~
~~~json
{"message": "删除成功"}
~~~

---

### 5. 获取文档信息（批量）
- **接口路径**：`/v1/api/document/infos`
- **方法**：POST
- **描述**：批量获取文档信息。
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | doc_ids | array[string] | 是 | 文档ID列表 |
- **响应**：
  - 200：成功，返回文档信息
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/api/document/infos' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"doc_ids":["doc_001","doc_002"]}'
~~~
~~~json
{
  "data": [
    {"id": "doc_001", "name": "文档A"},
    {"id": "doc_002", "name": "文档B"}
  ]
}
~~~

---

### 6. 上传文档
- **接口路径**：`/v1/api/document/upload`
- **方法**：POST
- **描述**：上传文档到知识库。
- **表单参数**：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | kb_name | string | 是 | 知识库名称 |
  | file | file | 是 | 上传文件 |
- **响应**：
  - 200：成功，返回文件信息
- **接口使用示例**：
~~~shell
curl -F 'kb_name=产品知识库' -F 'file=@test.pdf' 'http://localhost:3010/v1/api/document/upload' \
  -H 'Authorization: Bearer <token>'
~~~
~~~json
{
  "data": [
    {"id": "doc_001", "name": "test.pdf"}
  ]
}
~~~

---

### 7. 上传并解析文档
- **接口路径**：`/v1/api/document/upload_and_parse`
- **方法**：POST
- **描述**：上传并解析文档。
- **表单参数**：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | conversation_id | string | 是 | 会话ID |
  | file | file | 是 | 上传文件 |
- **响应**：
  - 200：成功，返回解析结果
- **接口使用示例**：
~~~shell
curl -F 'conversation_id=conv_001' -F 'file=@test.pdf' 'http://localhost:3010/v1/api/document/upload_and_parse' \
  -H 'Authorization: Bearer <token>'
~~~
~~~json
{
  "data": [
    {"id": "doc_001", "name": "test.pdf"}
  ]
}
~~~

---

### 8. 获取分块详情
- **接口路径**：`/v1/api/get_chunk/{chunk_id}`
- **方法**：GET
- **描述**：获取指定分块详情。
- **路径参数**：
  - `chunk_id` (string, 必填)：分块ID
- **响应**：
  - 200：成功，返回分块详情
- **接口使用示例**：
~~~shell
curl 'http://localhost:3010/v1/api/get_chunk/chunk_001' \
  -H 'Authorization: Bearer <token>'
~~~
~~~json
{
  "data": {
    "id": "chunk_001",
    "content": "分块内容"
  }
}
~~~

---

### 9. 获取分块列表
- **接口路径**：`/v1/api/list_chunks`
- **方法**：POST
- **描述**：获取分块列表。
- **请求体**（JSON）：可选查询参数
- **响应**：
  - 200：成功，返回分块列表
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/api/list_chunks' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{}'
~~~
~~~json
{
  "data": [
    {"id": "chunk_001", "content": "分块内容A"},
    {"id": "chunk_002", "content": "分块内容B"}
  ]
}
~~~

---

### 10. 获取知识库文档列表
- **接口路径**：`/v1/api/list_kb_docs`
- **方法**：POST
- **描述**：获取知识库文档列表。
- **请求体**（JSON）：可选查询参数
- **响应**：
  - 200：成功，返回文档列表
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/api/list_kb_docs' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{}'
~~~
~~~json
{
  "data": [
    {"id": "doc_001", "name": "文档A"},
    {"id": "doc_002", "name": "文档B"}
  ]
}
~~~

---

### 11. 新建会话
- **接口路径**：`/v1/api/new_conversation`
- **方法**：GET
- **描述**：新建会话。
- **请求头**：
  - `Authorization` (string, 必填)：API Token
- **查询参数**：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | user_id | string | 否 | 用户ID |
- **响应**：
  - 200：成功，返回会话信息
- **接口使用示例**：
~~~shell
curl 'http://localhost:3010/v1/api/new_conversation?user_id=user_001' \
  -H 'Authorization: Bearer <token>'
~~~
~~~json
{
  "data": {
    "id": "conv_002",
    "user_id": "user_001"
  }
}
~~~

---

### 12. 新建 API Token
- **接口路径**：`/v1/api/new_token`
- **方法**：POST
- **描述**：新建 API Token。
- **请求体**（JSON）：可选参数
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | canvas_id | string | 否 | 画布ID |
  | dialog_id | string | 否 | 对话ID |
- **响应**：
  - 200：成功，返回 Token 信息
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/api/new_token' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"canvas_id":"canvas_001"}'
~~~
~~~json
{
  "data": {
    "token": "new_token_value"
  }
}
~~~

---

### 13. 知识库检索
- **接口路径**：`/v1/api/retrieval`
- **方法**：POST
- **描述**：知识库检索。
- **请求体**（JSON）：
  | 字段   | 类型   | 必填 | 说明     |
  |--------|--------|------|----------|
  | kb_id  | string | 是   | 知识库ID |
  | question | string | 是 | 问题     |
- **响应**：
  - 200：成功，返回检索结果
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/api/retrieval' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"kb_id":"kb_001","question":"什么是RAGFlow？"}'
~~~
~~~json
{
  "data": [
    {"id": "chunk_001", "content": "RAGFlow是一套RAG系统..."}
  ]
}
~~~

---

## Chunks 相关接口（共4个接口）

### 1. 文档分块解析启动
- **接口路径**：`/api/v1/datasets/{dataset_id}/chunks`
- **方法**：POST
- **描述**：将指定数据集下的文档解析为分块。
- **路径参数**：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | dataset_id | string | 是 | 数据集ID |
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | document_ids | array[string] | 是 | 需要解析的文档ID列表 |
- **请求头**：
  - `Authorization` (string, 必填)：API Token
- **响应**：
  - 200：成功，返回解析任务启动结果
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/api/v1/datasets/ds_001/chunks' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"document_ids":["doc_001","doc_002"]}'
~~~
~~~json
{"message": "解析任务已启动"}
~~~

### 2. 停止文档分块解析
- **接口路径**：`/api/v1/datasets/{dataset_id}/chunks`
- **方法**：DELETE
- **描述**：停止指定数据集下文档的分块解析。
- **路径参数**：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | dataset_id | string | 是 | 数据集ID |
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | document_ids | array[string] | 是 | 需要停止解析的文档ID列表 |
- **请求头**：
  - `Authorization` (string, 必填)：API Token
- **响应**：
  - 200：成功，返回停止结果
- **接口使用示例**：
~~~shell
curl -X DELETE 'http://localhost:3010/api/v1/datasets/ds_001/chunks' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"document_ids":["doc_001"]}'
~~~
~~~json
{"message": "解析已停止"}
~~~

### 3. 获取文档分块列表
- **接口路径**：`/api/v1/datasets/{dataset_id}/documents/{document_id}/chunks`
- **方法**：GET
- **描述**：获取指定文档下的所有分块信息。
- **路径参数**：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | dataset_id | string | 是 | 数据集ID |
  | document_id | string | 是 | 文档ID |
- **请求头**：
  - `Authorization` (string, 必填)：API Token
- **响应**：
  - 200：成功，返回分块列表
- **接口使用示例**：
~~~shell
curl 'http://localhost:3010/api/v1/datasets/ds_001/documents/doc_001/chunks' \
  -H 'Authorization: Bearer <token>'
~~~
~~~json
{
  "chunks": [
    {"id": "chunk_001", "content": "内容A"},
    {"id": "chunk_002", "content": "内容B"}
  ],
  "total": 2
}
~~~

### 4. 删除文档分块
- **接口路径**：`/api/v1/datasets/{dataset_id}/documents/{document_id}/chunks`
- **方法**：DELETE
- **描述**：删除指定文档下的分块。
- **路径参数**：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | dataset_id | string | 是 | 数据集ID |
  | document_id | string | 是 | 文档ID |
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | chunk_ids | array[string] | 是 | 需要删除的分块ID列表 |
- **请求头**：
  - `Authorization` (string, 必填)：API Token
- **响应**：
  - 200：成功，返回删除结果
- **接口使用示例**：
~~~shell
curl -X DELETE 'http://localhost:3010/api/v1/datasets/ds_001/documents/doc_001/chunks' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"chunk_ids":["chunk_001","chunk_002"]}'
~~~
~~~json
{"message": "分块已删除"}
~~~

---

## 对话机器人相关接口（共7个接口）

### 1. 智能体 OpenAI 兼容补全
- **接口路径**：`/api/v1/agents_openai/{agent_id}/chat/completions`
- **方法**：POST
- **描述**：智能体 OpenAI 兼容补全接口。
- **路径参数**：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | agent_id | string | 是 | 智能体ID |
- **请求头**：
  - `Authorization` (string, 必填)：API Token
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | messages | array[object] | 是 | 消息历史 |
  | model | string | 是 | 模型名称 |
  | stream | boolean | 否 | 是否流式返回 |
- **响应**：
  - 200：成功，返回补全结果
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/api/v1/agents_openai/agent_001/chat/completions' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"messages":[{"role":"user","content":"你好"}],"model":"gpt-3.5-turbo"}'
~~~
~~~json
{
  "data": {"content": "你好，有什么可以帮您？"}
}
~~~

### 2. 对话机器人补全
- **接口路径**：`/api/v1/chatbots/{dialog_id}/completions`
- **方法**：POST
- **描述**：对话机器人补全接口，支持 iframe 场景。
- **路径参数**：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | dialog_id | string | 是 | 对话ID |
- **请求头**：
  - `Authorization` (string, 必填)：API Token
- **请求体**（JSON，可选）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | quote | boolean | 否 | 是否引用 |
  | stream | boolean | 否 | 是否流式返回 |
- **响应**：
  - 200：成功，返回补全结果
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/api/v1/chatbots/dialog_001/completions' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"quote":false,"stream":false}'
~~~
~~~json
{
  "data": {"content": "您好，这里是对话机器人。"}
}
~~~

### 3. 获取对话列表
- **接口路径**：`/api/v1/chats`
- **方法**：GET
- **描述**：获取对话机器人对话列表。
- **请求头**：
  - `Authorization` (string, 必填)：API Token
- **查询参数**：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | id | string | 否 | 对话ID |
  | name | string | 否 | 对话名称 |
  | page | integer | 否 | 页码，默认1 |
  | page_size | integer | 否 | 每页数量，默认30 |
  | orderby | string | 否 | 排序字段，默认create_time |
  | desc | boolean | 否 | 是否降序，默认true |
- **响应**：
  - 200：成功，返回对话列表
- **接口使用示例**：
~~~shell
curl 'http://localhost:3010/api/v1/chats?page=1&page_size=10' \
  -H 'Authorization: Bearer <token>'
~~~
~~~json
{
  "data": [
    {"id": "chat_001", "name": "与AI助手的对话"},
    {"id": "chat_002", "name": "与客服机器人的对话"}
  ]
}
~~~

### 4. 创建对话
- **接口路径**：`/api/v1/chats`
- **方法**：POST
- **描述**：创建新的对话机器人对话。
- **请求头**：
  - `Authorization` (string, 必填)：API Token
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | name | string | 是 | 对话名称 |
  | avatar | string | 否 | 头像 |
  | dataset_ids | array[string] | 否 | 关联数据集ID列表 |
  | description | string | 否 | 对话描述 |
  | llm | object | 否 | LLM配置 |
  | prompt | object | 否 | 提示词配置 |
- **响应**：
  - 200：成功，返回新建对话信息
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/api/v1/chats' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"name":"与AI助手的对话"}'
~~~
~~~json
{
  "data": {"id": "chat_003", "name": "与AI助手的对话"}
}
~~~

### 5. 更新对话
- **接口路径**：`/api/v1/chats/{chat_id}`
- **方法**：PUT
- **描述**：更新指定对话机器人的对话信息。
- **路径参数**：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | chat_id | string | 是 | 对话ID |
- **请求头**：
  - `Authorization` (string, 必填)：API Token
- **请求体**（JSON）：
  - 可更新字段（如 name, description, avatar, llm, prompt 等）
- **响应**：
  - 200：成功
- **接口使用示例**：
~~~shell
curl -X PUT 'http://localhost:3010/api/v1/chats/chat_001' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"name":"新对话名称"}'
~~~
~~~json
{"message": "更新成功"}
~~~

### 6. 删除对话
- **接口路径**：`/api/v1/chats`
- **方法**：DELETE
- **描述**：批量删除对话机器人对话。
- **请求头**：
  - `Authorization` (string, 必填)：API Token
- **请求体**（JSON，可选）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | ids | array[string] | 否 | 要删除的对话ID列表 |
- **响应**：
  - 200：成功
- **接口使用示例**：
~~~shell
curl -X DELETE 'http://localhost:3010/api/v1/chats' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"ids":["chat_001","chat_002"]}'
~~~
~~~json
{"message": "删除成功"}
~~~

### 7. 对话补全
- **接口路径**：`/api/v1/chats/{chat_id}/completions`
- **方法**：POST
- **描述**：对指定对话进行补全（流式/非流式）。
- **路径参数**：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | chat_id | string | 是 | 对话ID |
- **请求头**：
  - `Authorization` (string, 必填)：API Token
- **请求体**（JSON，可选）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | question | string | 否 | 问题内容 |
  | session_id | string | 否 | 会话ID |
  | stream | boolean | 否 | 是否流式返回 |
- **响应**：
  - 200：成功，返回补全结果
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/api/v1/chats/chat_001/completions' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"question":"你好"}'
~~~
~~~json
{
  "data": {"content": "你好，有什么可以帮您？"}
}
~~~

---

## agentbot 相关接口

### 1. 智能体 Bot 补全
- **接口路径**：`/api/v1/agentbots/{agent_id}/completions`
- **方法**：POST
- **描述**：智能体 Bot 补全接口，支持 iframe 场景。
- **路径参数**：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | agent_id | string | 是 | 智能体ID |
- **请求头**：
  - `Authorization` (string, 必填)：API Token
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | messages | array[object] | 是 | 消息历史 |
  | model | string | 是 | 模型名称 |
  | stream | boolean | 否 | 是否流式返回 |
- **响应**：
  - 200：成功，返回补全结果
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/api/v1/agentbots/agent_001/completions' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"messages":[{"role":"user","content":"你好"}],"model":"gpt-3.5-turbo"}'
~~~
~~~json
{
  "data": {"content": "你好，有什么可以帮您？"}
}
~~~

---

## dify 检索相关接口

### 1. dify 知识库检索
- **接口路径**：`/api/v1/dify/retrieval`
- **方法**：POST
- **描述**：dify 知识库检索接口。
- **请求头**：
  - `Authorization` (string, 必填)：API Token
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | kb_id | string | 是 | 知识库ID |
  | question | string | 是 | 检索问题 |
- **响应**：
  - 200：成功，返回检索结果
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/api/v1/dify/retrieval' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"kb_id":"kb001","question":"什么是RAG？"}'
~~~
~~~json
{
  "data": [
    {"id": "chunk_001", "content": "RAGFlow是一套RAG系统..."}
  ]
}
~~~

---

## 用户认证渠道相关接口

### 1. 获取所有支持的认证渠道
- **接口路径**：`/v1/user/login/channels`
- **方法**：GET
- **描述**：获取所有支持的第三方认证渠道。
- **响应**：
  - 200：成功，返回渠道列表
- **接口使用示例**：
~~~shell
curl 'http://localhost:3010/v1/user/login/channels'
~~~
~~~json
{
  "channels": ["github", "wechat", "feishu"]
}
~~~

### 2. 飞书 OAuth 回调
- **接口路径**：`/v1/user/feishu_callback`
- **方法**：GET
- **描述**：飞书 OAuth 登录回调接口。
- **查询参数**：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | code | string | 是 | 授权码 |
  | state | string | 否 | 状态参数 |
- **响应**：
  - 200：成功，返回用户信息或 Token
- **接口使用示例**：
~~~shell
curl 'http://localhost:3010/v1/user/feishu_callback?code=abc123&state=xyz'
~~~
~~~json
{"token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."}
~~~

### 3. GitHub OAuth 回调
- **接口路径**：`/v1/user/github_callback`
- **方法**：GET
- **描述**：GitHub OAuth 登录回调接口。
- **查询参数**：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | code | string | 是 | 授权码 |
  | state | string | 否 | 状态参数 |
- **响应**：
  - 200：成功，返回用户信息或 Token
- **接口使用示例**：
~~~shell
curl 'http://localhost:3010/v1/user/github_callback?code=abc123&state=xyz'
~~~
~~~json
{"token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."}
~~~

### 4. 更新用户设置
- **接口路径**：`/v1/user/setting`
- **方法**：POST
- **描述**：更新当前用户的设置。
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | settings | object | 是 | 用户设置内容 |
- **响应**：
  - 200：成功，返回更新结果
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/user/setting' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"settings":{"theme":"dark"}}'
~~~
~~~json
{"data": true}
~~~

### 5. 获取租户信息
- **接口路径**：`/v1/user/tenant_info`
- **方法**：GET
- **描述**：获取当前用户的租户信息。
- **响应**：
  - 200：成功，返回租户信息
- **接口使用示例**：
~~~shell
curl 'http://localhost:3010/v1/user/tenant_info' -H 'Authorization: Bearer <token>'
~~~
~~~json
{"tenant_id": "tenant001", "name": "企业A"}
~~~

### 6. 设置租户信息
- **接口路径**：`/v1/user/set_tenant_info`
- **方法**：POST
- **描述**：设置当前用户的租户信息。
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | tenant_id | string | 是 | 租户ID |
  | name | string | 否 | 租户名称 |
- **响应**：
  - 200：成功，返回设置结果
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/user/set_tenant_info' \
  -H 'Authorization: Bearer <token>' \
  -H 'Content-Type: application/json' \
  --data-raw '{"tenant_id":"tenant001","name":"企业A"}'
~~~
~~~json
{"data": true}
~~~

---

## 租户管理相关接口

### 1. 获取租户下用户列表
- **接口路径**：`/v1/tenant/{tenant_id}/user/list`
- **方法**：GET
- **描述**：获取指定租户下的用户列表。
- **路径参数**：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | tenant_id | string | 是 | 租户ID |
- **响应**：
  - 200：成功，返回用户列表
- **接口使用示例**：
~~~shell
curl 'http://localhost:3010/v1/tenant/tenant001/user/list' -H 'Authorization: Bearer <token>'
~~~
~~~json
{"users": [{"id": "user001", "name": "张三"}]}
~~~

### 2. 租户移除用户
- **接口路径**：`/v1/tenant/{tenant_id}/user/{user_id}`
- **方法**：DELETE
- **描述**：将指定用户从租户移除。
- **路径参数**：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | tenant_id | string | 是 | 租户ID |
  | user_id | string | 是 | 用户ID |
- **响应**：
  - 200：成功，返回操作结果
- **接口使用示例**：
~~~shell
curl -X DELETE 'http://localhost:3010/v1/tenant/tenant001/user/user001' -H 'Authorization: Bearer <token>'
~~~
~~~json
{"data": true}
~~~

---

## 知识库管理相关接口

### 1. 获取知识库知识图谱
- **接口路径**：`/v1/kb/{kb_id}/knowledge_graph`
- **方法**：GET
- **描述**：获取指定知识库的知识图谱。
- **路径参数**：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | kb_id | string | 是 | 知识库ID |
- **响应**：
  - 200：成功，返回知识图谱信息
- **接口使用示例**：
~~~shell
curl 'http://localhost:3010/v1/kb/kb001/knowledge_graph' -H 'Authorization: Bearer <token>'
~~~
~~~json
{"graph": {}}
~~~

### 2. 删除知识库知识图谱
- **接口路径**：`/v1/kb/{kb_id}/knowledge_graph`
- **方法**：DELETE
- **描述**：删除指定知识库的知识图谱。
- **路径参数**：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | kb_id | string | 是 | 知识库ID |
- **响应**：
  - 200：成功，返回删除结果
- **接口使用示例**：
~~~shell
curl -X DELETE 'http://localhost:3010/v1/kb/kb001/knowledge_graph' -H 'Authorization: Bearer <token>'
~~~
~~~json
{"data": true}
~~~

---

## 插件/LLM工具相关接口

### 1. 获取所有 LLM 工具插件元数据
- **接口路径**：`/v1/plugin/llm_tools`
- **方法**：GET
- **描述**：获取所有 LLM 工具插件元数据。
- **响应**：
  - 200：成功，返回 LLM 工具插件元数据列表
- **接口使用示例**：
~~~shell
curl 'http://localhost:3010/v1/plugin/llm_tools'
~~~
~~~json
{
  "data": [
    {"name": "search", "desc": "搜索工具"},
    {"name": "calculator", "desc": "计算器工具"}
  ]
}
~~~

---

## SearchApp 搜索应用相关接口

### 1. 创建搜索应用
- **接口路径**：`/v1/search/create`
- **方法**：POST
- **描述**：创建新的搜索应用。
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | name | string | 是 | 搜索应用名称 |
  | description | string | 否 | 描述 |
- **响应**：
  - 200：成功，返回搜索应用ID
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/search/create' \
  -H 'Content-Type: application/json' \
  --data-raw '{"name":"AI助手","description":"智能搜索"}'
~~~
~~~json
{"search_id": "search_001"}
~~~

### 2. 获取搜索应用详情
- **接口路径**：`/v1/search/detail`
- **方法**：GET
- **描述**：获取指定搜索应用的详细信息。
- **查询参数**：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | search_id | string | 是 | 搜索应用ID |
- **响应**：
  - 200：成功，返回搜索应用详情
- **接口使用示例**：
~~~shell
curl 'http://localhost:3010/v1/search/detail?search_id=search_001'
~~~
~~~json
{
  "data": {"id": "search_001", "name": "AI助手", "description": "智能搜索"}
}
~~~

### 3. 获取搜索应用列表
- **接口路径**：`/v1/search/list`
- **方法**：POST
- **描述**：获取搜索应用列表，支持分页和关键词过滤。
- **查询参数**：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | keywords | string | 否 | 关键词 |
  | page | integer | 否 | 页码 |
  | page_size | integer | 否 | 每页数量 |
- **响应**：
  - 200：成功，返回搜索应用列表
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/search/list?page=1&page_size=10&keywords=AI助手'
~~~
~~~json
{
  "search_apps": [
    {"id": "search_001", "name": "AI助手"}
  ],
  "total": 1
}
~~~

### 4. 删除搜索应用
- **接口路径**：`/v1/search/rm`
- **方法**：POST
- **描述**：删除指定搜索应用。
- **请求体**（JSON）：
  | 字段 | 类型 | 必填 | 说明 |
  |------|------|------|------|
  | search_id | string | 是 | 搜索应用ID |
- **响应**：
  - 200：成功，返回是否成功
- **接口使用示例**：
~~~shell
curl -X POST 'http://localhost:3010/v1/search/rm' \
  -H 'Content-Type: application/json' \
  --data-raw '{"search_id":"search_001"}'
~~~
~~~json
{"data": true}
~~~

---



---

</rewritten_file>