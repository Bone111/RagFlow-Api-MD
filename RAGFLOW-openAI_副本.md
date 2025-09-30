错误代码

代码	信息	描述
400	错误请求	请求参数无效
401	未经授权的	未经授权的访问
403	禁止的	访问被拒绝
404	未找到	未找到资源
500	内部服务器错误	服务器内部错误
1001	块ID无效	块ID无效
1002	块更新失败	块更新失败
OpenAI兼容API

创建聊天完成

发布 /api/v1/chats_openai/{chat_id}/chat/completions

为给定的聊天对话创建模型响应。

此API遵循与OpenAI的API相同的请求和响应格式。它允许您以类似于OpenAI的API的方式与模型进行交互。

请求

方法：POST
URL：/api/v1/chats_openai/{chat_id}/chat/completions
标题：
'content-Type: application/json'
'Authorization: Bearer <YOUR_API_KEY>'
身体：
"model"：string
"messages"：object list
"stream"：boolean
请求示例

curl --request POST \
     --url http://{address}/api/v1/chats_openai/{chat_id}/chat/completions \
     --header 'Content-Type: application/json' \
     --header 'Authorization: Bearer <YOUR_API_KEY>' \
     --data '{
        "model": "model",
        "messages": [{"role": "user", "content": "Say this is a test!"}],
        "stream": true
      }'
请求参数

model（正文参数）string，必填
用于生成响应的模型。服务器将自动解析此，因此您现在可以将其设置为任何值。

messages（正文参数）list[object]，必填
用于生成响应的历史聊天消息列表。这必须包含至少一条具有user角色的消息。

stream（主体参数）boolean
是否以流的形式接收响应。如果您更喜欢一次性接收整个响应，而不是作为流，请明确将其设置为false。

回应

流：

{
    "id": "chatcmpl-3a9c3572f29311efa69751e139332ced",
    "choices": [
        {
            "delta": {
                "content": "This is a test. If you have any specific questions or need information, feel",
                "role": "assistant",
                "function_call": null,
                "tool_calls": null
            },
            "finish_reason": null,
            "index": 0,
            "logprobs": null
        }
    ],
    "created": 1740543996,
    "model": "model",
    "object": "chat.completion.chunk",
    "system_fingerprint": "",
    "usage": null
}
// omit duplicated information
{"choices":[{"delta":{"content":" free to ask, and I will do my best to provide an answer based on","role":"assistant"}}]}
{"choices":[{"delta":{"content":" the knowledge I have. If your question is unrelated to the provided knowledge base,","role":"assistant"}}]}
{"choices":[{"delta":{"content":" I will let you know.","role":"assistant"}}]}
// the last chunk
{
    "id": "chatcmpl-3a9c3572f29311efa69751e139332ced",
    "choices": [
        {
            "delta": {
                "content": null,
                "role": "assistant",
                "function_call": null,
                "tool_calls": null
            },
            "finish_reason": "stop",
            "index": 0,
            "logprobs": null
        }
    ],
    "created": 1740543996,
    "model": "model",
    "object": "chat.completion.chunk",
    "system_fingerprint": "",
    "usage": {
        "prompt_tokens": 18,
        "completion_tokens": 225,
        "total_tokens": 243
    }
}
非流：

{
    "choices":[
        {
            "finish_reason":"stop",
            "index":0,
            "logprobs":null,
            "message":{
                "content":"This is a test. If you have any specific questions or need information, feel free to ask, and I will do my best to provide an answer based on the knowledge I have. If your question is unrelated to the provided knowledge base, I will let you know.",
                "role":"assistant"
            }
        }
    ],
    "created":1740543499,
    "id":"chatcmpl-3a9c3572f29311efa69751e139332ced",
    "model":"model",
    "object":"chat.completion",
    "usage":{
        "completion_tokens":246,
        "completion_tokens_details":{
            "accepted_prediction_tokens":246,
            "reasoning_tokens":18,
            "rejected_prediction_tokens":0
        },
        "prompt_tokens":18,
        "total_tokens":264
    }
}
失败：

{
  "code": 102,
  "message": "The last content of this conversation is not from user."
}
创建代理完成

发布 /api/v1/agents_openai/{agent_id}/chat/completions

为给定的聊天对话创建模型响应。

此API遵循与OpenAI的API相同的请求和响应格式。它允许您以类似于OpenAI的API的方式与模型进行交互。

请求

方法：POST
URL：/api/v1/agents_openai/{agent_id}/chat/completions
标题：
'content-Type: application/json'
'Authorization: Bearer <YOUR_API_KEY>'
身体：
"model"：string
"messages"：object list
"stream"：boolean
请求示例

curl --request POST \
     --url http://{address}/api/v1/agents_openai/{agent_id}/chat/completions \
     --header 'Content-Type: application/json' \
     --header 'Authorization: Bearer <YOUR_API_KEY>' \
     --data '{
        "model": "model",
        "messages": [{"role": "user", "content": "Say this is a test!"}],
        "stream": true
      }'
请求参数

model（正文参数）string，必填用于生成响应的模型。服务器将自动解析此，因此您现在可以将其设置为任何值。

messages（正文参数）list[object]，必填用于生成响应的历史聊天消息列表。这必须包含至少一条具有user角色的消息。

stream（正文参数）boolean是否作为流接收响应。如果您更喜欢一次性接收整个响应，而不是作为流，请明确将其设置为false。

回应

流：

{
    "id": "chatcmpl-3a9c3572f29311efa69751e139332ced",
    "choices": [
        {
            "delta": {
                "content": "This is a test. If you have any specific questions or need information, feel",
                "role": "assistant",
                "function_call": null,
                "tool_calls": null
            },
            "finish_reason": null,
            "index": 0,
            "logprobs": null
        }
    ],
    "created": 1740543996,
    "model": "model",
    "object": "chat.completion.chunk",
    "system_fingerprint": "",
    "usage": null
}
// omit duplicated information
{"choices":[{"delta":{"content":" free to ask, and I will do my best to provide an answer based on","role":"assistant"}}]}
{"choices":[{"delta":{"content":" the knowledge I have. If your question is unrelated to the provided knowledge base,","role":"assistant"}}]}
{"choices":[{"delta":{"content":" I will let you know.","role":"assistant"}}]}
// the last chunk
{
    "id": "chatcmpl-3a9c3572f29311efa69751e139332ced",
    "choices": [
        {
            "delta": {
                "content": null,
                "role": "assistant",
                "function_call": null,
                "tool_calls": null
            },
            "finish_reason": "stop",
            "index": 0,
            "logprobs": null
        }
    ],
    "created": 1740543996,
    "model": "model",
    "object": "chat.completion.chunk",
    "system_fingerprint": "",
    "usage": {
        "prompt_tokens": 18,
        "completion_tokens": 225,
        "total_tokens": 243
    }
}
非流：

{
    "choices":[
        {
            "finish_reason":"stop",
            "index":0,
            "logprobs":null,
            "message":{
                "content":"This is a test. If you have any specific questions or need information, feel free to ask, and I will do my best to provide an answer based on the knowledge I have. If your question is unrelated to the provided knowledge base, I will let you know.",
                "role":"assistant"
            }
        }
    ],
    "created":1740543499,
    "id":"chatcmpl-3a9c3572f29311efa69751e139332ced",
    "model":"model",
    "object":"chat.completion",
    "usage":{
        "completion_tokens":246,
        "completion_tokens_details":{
            "accepted_prediction_tokens":246,
            "reasoning_tokens":18,
            "rejected_prediction_tokens":0
        },
        "prompt_tokens":18,
        "total_tokens":264
    }
}
失败：

{
  "code": 102,
  "message": "The last content of this conversation is not from user."
}
数据集管理

创建数据集

发布 /api/v1/datasets

创建数据集。

请求

方法：POST
URL：/api/v1/datasets
标题：
'content-Type: application/json'
'Authorization: Bearer <YOUR_API_KEY>'
身体：
"name"：string
"avatar"：string
"description"：string
"embedding_model"：string
"permission"：string
"chunk_method"：string
"parser_config"：object
请求示例

curl --request POST \
     --url http://{address}/api/v1/datasets \
     --header 'Content-Type: application/json' \
     --header 'Authorization: Bearer <YOUR_API_KEY>' \
     --data '{
      "name": "test_1"
      }'
请求参数

"name"：（正文参数），string，必填
要创建的数据集的唯一名称。它必须遵守以下要求：

仅限基本多语言平面（BMP）
最多128个字符
不区分大小写
"avatar"：（主体参数），string
头像的Base64编码。

最多65535个字符
"description"：（主体参数），string
要创建的数据集的简要描述。

最多65535个字符
"embedding_model"：（主体参数），string
要使用的嵌入模型的名称。例如："BAAI/bge-large-zh-v1.5@BAAI"

最多255个字符
必须遵循model_name@model_factory格式
"permission"：（主体参数），string
指定谁可以访问要创建的数据集。可用选项：

"me"：（默认）只有您可以管理数据集。
"team"：所有团队成员都可以管理数据集。
"chunk_method"：（主体参数），enum<string>
要创建的数据集的分块方法。可用选项：

"naive"：一般（默认）
"book"：书
"email"：电子邮件
"laws"：法律
"manual"：手册
"one"：一个
"paper"：纸张
"picture"：图片
"presentation"：演示
"qa"：问答
"table"：桌子
"tag"：标签
"parser_config"：（主体参数），object
数据集解析器的配置设置。此JSON对象中的属性因所选的"chunk_method"而异：

如果"chunk_method"是"naive"则"parser_config"对象包含以下属性：
"auto_keywords"：int
默认为0
最低：0
最大值：32
"auto_questions"：int
默认为0
最低：0
最大值：10
"chunk_token_num"：int
默认为512
最低：1
最大值：2048
"delimiter"：string
默认为"\n"
"html4excel"：bool指示是否将Excel文档转换为HTML格式。
默认为false
"layout_recognize"：string
默认为DeepDOC
"tag_kb_ids"：array<string>参考使用标签集
必须包含数据集ID列表，其中每个数据集都使用标签块法进行解析
"task_page_size": int For PDF only.
默认为12
最低：1
"raptor"：objectRAPTOR特定设置。
默认为：{"use_raptor": false}
"graphrag"：object图形特定设置。
默认为：{"use_graphrag": false}
如果"chunk_method"是"qa""manuel""paper""book""laws"或"presentation"则"parser_config"对象包含以下属性：
"raptor"：objectRAPTOR特定设置。
默认为：{"use_raptor": false}。
如果"chunk_method"是"table""picture""one"或"email""parser_config"是一个空的JSON对象。
回应

成功：

{
    "code": 0,
    "data": {
        "avatar": null,
        "chunk_count": 0,
        "chunk_method": "naive",
        "create_date": "Mon, 28 Apr 2025 18:40:41 GMT",
        "create_time": 1745836841611,
        "created_by": "3af81804241d11f0a6a79f24fc270c7f",
        "description": null,
        "document_count": 0,
        "embedding_model": "BAAI/bge-large-zh-v1.5@BAAI",
        "id": "3b4de7d4241d11f0a6a79f24fc270c7f",
        "language": "English",
        "name": "RAGFlow example",
        "pagerank": 0,
        "parser_config": {
            "chunk_token_num": 128, 
            "delimiter": "\\n!?;。；！？", 
            "html4excel": false, 
            "layout_recognize": "DeepDOC", 
            "raptor": {
                "use_raptor": false
                }
            },
        "permission": "me",
        "similarity_threshold": 0.2,
        "status": "1",
        "tenant_id": "3af81804241d11f0a6a79f24fc270c7f",
        "token_num": 0,
        "update_date": "Mon, 28 Apr 2025 18:40:41 GMT",
        "update_time": 1745836841611,
        "vector_similarity_weight": 0.3,
    },
}
失败：

{
    "code": 101,
    "message": "Dataset name 'RAGFlow example' already exists"
}
删除数据集

删除 /api/v1/datasets

按ID删除数据集。

请求

方法：删除
URL：/api/v1/datasets
标题：
'content-Type: application/json'
'Authorization: Bearer <YOUR_API_KEY>'
身体：
"ids"：list[string]或null
请求示例

curl --request DELETE \
     --url http://{address}/api/v1/datasets \
     --header 'Content-Type: application/json' \
     --header 'Authorization: Bearer <YOUR_API_KEY>' \
     --data '{
     "ids": ["d94a8dc02c9711f0930f7fbc369eab6d", "e94a8dc02c9711f0930f7fbc369eab6e"]
     }'
请求参数

"ids"：（正文参数），list[string]或null，必填
指定要删除的数据集：
如果null，所有数据集都将被删除。
如果是一个ID数组，则只有指定的数据集才会被删除。
如果数组为空，则不会删除任何数据集。
回应

成功：

{
    "code": 0 
}
失败：

{
    "code": 102,
    "message": "You don't own the dataset."
}
更新数据集

放 /api/v1/datasets/{dataset_id}

更新指定数据集的配置。

请求

方法：PUT
URL：/api/v1/datasets/{dataset_id}
标题：
'content-Type: application/json'
'Authorization: Bearer <YOUR_API_KEY>'
身体：
"name"：string
"avatar"：string
"description"：string
"embedding_model"：string
"permission"：string
"chunk_method"：string
"pagerank"：int
"parser_config"：object
请求示例

curl --request PUT \
     --url http://{address}/api/v1/datasets/{dataset_id} \
     --header 'Content-Type: application/json' \
     --header 'Authorization: Bearer <YOUR_API_KEY>' \
     --data '
     {
          "name": "updated_dataset"
     }'
请求参数

dataset_id：（路径参数）
要更新的数据集的ID。
"name"：（主体参数），string
数据集的修订名称。
仅限基本多语言平面（BMP）
最多128个字符
不区分大小写
"avatar"：（主体参数），string
头像的更新base64编码。
最多65535个字符
"embedding_model"：（主体参数），string
更新的嵌入模型名称。
在更新"embedding_model"之前，确保"chunk_count"为0
最多255个字符
必须遵循model_name@model_factory格式
"permission"：（主体参数），string
更新的数据集权限。可用选项：
"me"：（默认）只有您可以管理数据集。
"team"：所有团队成员都可以管理数据集。
"pagerank"：（主体参数），int
参考“设置页面排名”
默认：0
最低：0
最大值：100
"chunk_method"：（主体参数），enum<string>
数据集的分块方法。可用选项：
"naive"：一般（默认）
"book"：书
"email"：电子邮件
"laws"：法律
"manual"：手册
"one"：一个
"paper"：纸张
"picture"：图片
"presentation"：演示
"qa"：问答
"table"：桌子
"tag"：标签
"parser_config"：（主体参数），object
数据集解析器的配置设置。此JSON对象中的属性因所选的"chunk_method"而异：
如果"chunk_method"是"naive"则"parser_config"对象包含以下属性：
"auto_keywords"：int
默认为0
最低：0
最大值：32
"auto_questions"：int
默认为0
最低：0
最大值：10
"chunk_token_num"：int
默认为512
最低：1
最大值：2048
"delimiter"：string
默认为"\n"
"html4excel"：bool指示是否将Excel文档转换为HTML格式。
默认为false
"layout_recognize"：string
默认为DeepDOC
"tag_kb_ids"：array<string>参考使用标签集
必须包含数据集ID列表，其中每个数据集都使用标签块法进行解析
"task_page_size": int For PDF only.
默认为12
最低：1
"raptor"：objectRAPTOR特定设置。
默认为：{"use_raptor": false}
"graphrag"：object图形特定设置。
默认为：{"use_graphrag": false}
如果"chunk_method"是"qa""manuel""paper""book""laws"或"presentation"则"parser_config"对象包含以下属性：
"raptor"：objectRAPTOR特定设置。
默认为：{"use_raptor": false}。
如果"chunk_method"是"table""picture""one"或"email""parser_config"是一个空的JSON对象。
回应

成功：

{
    "code": 0 
}
失败：

{
    "code": 102,
    "message": "Can't change tenant_id."
}
列出数据集

获得 /api/v1/datasets?page={page}&page_size={page_size}&orderby={orderby}&desc={desc}&name={dataset_name}&id={dataset_id}

列出数据集。

请求

方法：GET
URL：/api/v1/datasets?page={page}&page_size={page_size}&orderby={orderby}&desc={desc}&name={dataset_name}&id={dataset_id}
标题：
'Authorization: Bearer <YOUR_API_KEY>'
请求示例

curl --request GET \
     --url http://{address}/api/v1/datasets?page={page}&page_size={page_size}&orderby={orderby}&desc={desc}&name={dataset_name}&id={dataset_id} \
     --header 'Authorization: Bearer <YOUR_API_KEY>'
请求参数

page：（过滤器参数）
指定将显示数据集的页面。默认为1。
page_size：（过滤器参数）
每个页面上的数据集数量。默认为30。
orderby：（过滤器参数）
数据集应该被排序的字段。可用选项：
create_time（默认）
update_time
desc：（过滤器参数）
指示检索到的数据集是否应按降序排序。默认为true。
name：（过滤器参数）
要检索的数据集的名称。
id：（过滤器参数）
要检索的数据集的ID。
回应

成功：

{
    "code": 0,
    "data": [
        {
            "avatar": "",
            "chunk_count": 59,
            "create_date": "Sat, 14 Sep 2024 01:12:37 GMT",
            "create_time": 1726276357324,
            "created_by": "69736c5e723611efb51b0242ac120007",
            "description": null,
            "document_count": 1,
            "embedding_model": "BAAI/bge-large-zh-v1.5",
            "id": "6e211ee0723611efa10a0242ac120007",
            "language": "English",
            "name": "mysql",
            "chunk_method": "naive",
            "parser_config": {
                "chunk_token_num": 8192,
                "delimiter": "\\n",
                "entity_types": [
                    "organization",
                    "person",
                    "location",
                    "event",
                    "time"
                ]
            },
            "permission": "me",
            "similarity_threshold": 0.2,
            "status": "1",
            "tenant_id": "69736c5e723611efb51b0242ac120007",
            "token_num": 12744,
            "update_date": "Thu, 10 Oct 2024 04:07:23 GMT",
            "update_time": 1728533243536,
            "vector_similarity_weight": 0.3
        }
    ]
}
失败：

{
    "code": 102,
    "message": "The dataset doesn't exist"
}
数据集中的文件管理

上传文件

发布 /api/v1/datasets/{dataset_id}/documents

将文档上传到指定的数据集。

请求

方法：POST
URL：/api/v1/datasets/{dataset_id}/documents
标题：
'Content-Type: multipart/form-data'
'Authorization: Bearer <YOUR_API_KEY>'
形式：
'file=@{FILE_PATH}'
请求示例

curl --request POST \
     --url http://{address}/api/v1/datasets/{dataset_id}/documents \
     --header 'Content-Type: multipart/form-data' \
     --header 'Authorization: Bearer <YOUR_API_KEY>' \
     --form 'file=@./test1.txt' \
     --form 'file=@./test2.pdf'
请求参数

dataset_id：（路径参数）
文档将要上传的数据集的ID。
'file'：（正文参数）
要上传的文档。
回应

成功：

{
    "code": 0,
    "data": [
        {
            "chunk_method": "naive",
            "created_by": "69736c5e723611efb51b0242ac120007",
            "dataset_id": "527fa74891e811ef9c650242ac120006",
            "id": "b330ec2e91ec11efbc510242ac120004",
            "location": "1.txt",
            "name": "1.txt",
            "parser_config": {
                "chunk_token_num": 128,
                "delimiter": "\\n",
                "html4excel": false,
                "layout_recognize": true,
                "raptor": {
                    "use_raptor": false
                }
            },
            "run": "UNSTART",
            "size": 17966,
            "thumbnail": "",
            "type": "doc"
        }
    ]
}
失败：

{
    "code": 101,
    "message": "No file part!"
}
更新文档

放 /api/v1/datasets/{dataset_id}/documents/{document_id}

更新指定文档的配置。

请求

方法：PUT
URL：/api/v1/datasets/{dataset_id}/documents/{document_id}
标题：
'content-Type: application/json'
'Authorization: Bearer <YOUR_API_KEY>'
身体：
"name"：string
"meta_fields"：object
"chunk_method"：string
"parser_config"：object
请求示例

curl --request PUT \
     --url http://{address}/api/v1/datasets/{dataset_id}/info/{document_id} \
     --header 'Authorization: Bearer <YOUR_API_KEY>' \
     --header 'Content-Type: application/json' \
     --data '
     {
          "name": "manual.txt", 
          "chunk_method": "manual", 
          "parser_config": {"chunk_token_num": 128}
     }'

请求参数

dataset_id：（路径参数）
关联数据集的ID。
document_id：（路径参数）
要更新的文档的ID。
"name"：（主体参数），string
"meta_fields"：（正文参数），dict[str, Any]文档的元字段。
"chunk_method"：（主体参数），string
应用于文档的解析方法：
"naive"：一般
"manual：手册
"qa"：问答
"table"：桌子
"paper"：纸张
"book"：书
"laws"：法律
"presentation"：演示
"picture"：图片
"one"：一个
"email"：电子邮件
"parser_config"：（主体参数），object
数据集解析器的配置设置。此JSON对象中的属性因所选的"chunk_method"而异：
如果"chunk_method"是"naive"则"parser_config"对象包含以下属性：
"chunk_token_num"：默认为256。
"layout_recognize"：默认为true。
"html4excel"：指示是否将Excel文档转换为HTML格式。默认为false。
"delimiter"：默认为"\n"
"task_page_size"：默认为12。仅限PDF。
"raptor"：RAPTOR特定设置。默认为：{"use_raptor": false}。
如果"chunk_method"是"qa""manuel""paper""book""laws"或"presentation"则"parser_config"对象包含以下属性：
"raptor"：RAPTOR特定设置。默认为：{"use_raptor": false}。
如果"chunk_method"是"table""picture""one"或"email""parser_config"是一个空的JSON对象。
回应

成功：

{
    "code": 0
}
失败：

{
    "code": 102,
    "message": "The dataset does not have the document."
}
下载文档

获得 /api/v1/datasets/{dataset_id}/documents/{document_id}

从指定数据集中下载文档。

请求

方法：GET
URL：/api/v1/datasets/{dataset_id}/documents/{document_id}
标题：
'Authorization: Bearer <YOUR_API_KEY>'
输出：
'{PATH_TO_THE_FILE}'
请求示例

curl --request GET \
     --url http://{address}/api/v1/datasets/{dataset_id}/documents/{document_id} \
     --header 'Authorization: Bearer <YOUR_API_KEY>' \
     --output ./ragflow.txt
请求参数

dataset_id：（路径参数）
关联的数据集ID。
documents_id：（路径参数）
要下载的文件的ID。
回应

成功：

This is a test to verify the file download feature.
失败：

{
    "code": 102,
    "message": "You do not own the dataset 7898da028a0511efbf750242ac1220005."
}
列出文件

获得 /api/v1/datasets/{dataset_id}/documents?page={page}&page_size={page_size}&orderby={orderby}&desc={desc}&keywords={keywords}&id={document_id}&name={document_name}

在指定数据集中列出文档。

请求

方法：GET
URL：/api/v1/datasets/{dataset_id}/documents?page={page}&page_size={page_size}&orderby={orderby}&desc={desc}&keywords={keywords}&id={document_id}&name={document_name}
标题：
'content-Type: application/json'
'Authorization: Bearer <YOUR_API_KEY>'
请求示例

curl --request GET \
     --url http://{address}/api/v1/datasets/{dataset_id}/documents?page={page}&page_size={page_size}&orderby={orderby}&desc={desc}&keywords={keywords}&id={document_id}&name={document_name} \
     --header 'Authorization: Bearer <YOUR_API_KEY>'
请求参数

dataset_id：（路径参数）
关联的数据集ID。
keywords：（过滤参数），string
用于匹配文档标题的关键字。
page：（过滤器参数），integer指定将显示文档的页面。默认为1。
page_size：（过滤参数），integer
每页文件的最大数量。默认为30。
orderby：（过滤参数），string
应该对文档进行排序的字段。可用选项：
create_time（默认）
update_time
desc：（过滤参数），boolean
指示检索到的文档是否应按降序排序。默认为true。
id：（过滤参数），string
要检索的文档的ID。
回应

成功：

{
    "code": 0,
    "data": {
        "docs": [
            {
                "chunk_count": 0,
                "create_date": "Mon, 14 Oct 2024 09:11:01 GMT",
                "create_time": 1728897061948,
                "created_by": "69736c5e723611efb51b0242ac120007",
                "id": "3bcfbf8a8a0c11ef8aba0242ac120006",
                "knowledgebase_id": "7898da028a0511efbf750242ac120005",
                "location": "Test_2.txt",
                "name": "Test_2.txt",
                "parser_config": {
                    "chunk_token_count": 128,
                    "delimiter": "\n",
                    "layout_recognize": true,
                    "task_page_size": 12
                },
                "chunk_method": "naive",
                "process_begin_at": null,
                "process_duration": 0.0,
                "progress": 0.0,
                "progress_msg": "",
                "run": "0",
                "size": 7,
                "source_type": "local",
                "status": "1",
                "thumbnail": null,
                "token_count": 0,
                "type": "doc",
                "update_date": "Mon, 14 Oct 2024 09:11:01 GMT",
                "update_time": 1728897061948
            }
        ],
        "total": 1
    }
}
失败：

{
    "code": 102,
    "message": "You don't own the dataset 7898da028a0511efbf750242ac1220005. "
}
删除文档

删除 /api/v1/datasets/{dataset_id}/documents

按ID删除文档。

请求

方法：删除
URL：/api/v1/datasets/{dataset_id}/documents
标题：
'Content-Type: application/json'
'Authorization: Bearer <YOUR_API_KEY>'
身体：
"ids"：list[string]
请求示例

curl --request DELETE \
     --url http://{address}/api/v1/datasets/{dataset_id}/documents \
     --header 'Content-Type: application/json' \
     --header 'Authorization: Bearer <YOUR_API_KEY>' \
     --data '
     {
          "ids": ["id_1","id_2"]
     }'
请求参数

dataset_id：（路径参数）
关联的数据集ID。
"ids"：（主体参数），list[string]
要删除的文档的ID。如果未指定，指定数据集中的所有文档都将被删除。
回应

成功：

{
    "code": 0
}.
失败：

{
    "code": 102,
    "message": "You do not own the dataset 7898da028a0511efbf750242ac1220005."
}
解析文档

发布 /api/v1/datasets/{dataset_id}/chunks

解析指定数据集中的文档。

请求

方法：POST
URL：/api/v1/datasets/{dataset_id}/chunks
标题：
'content-Type: application/json'
'Authorization: Bearer <YOUR_API_KEY>'
身体：
"document_ids"：list[string]
请求示例

curl --request POST \
     --url http://{address}/api/v1/datasets/{dataset_id}/chunks \
     --header 'Content-Type: application/json' \
     --header 'Authorization: Bearer <YOUR_API_KEY>' \
     --data '
     {
          "document_ids": ["97a5f1c2759811efaa500242ac120004","97ad64b6759811ef9fc30242ac120004"]
     }'
请求参数

dataset_id：（路径参数）
数据集ID。
"document_ids"：（正文参数），list[string]，必填
要解析的文档的ID。
回应

成功：

{
    "code": 0
}
失败：

{
    "code": 102,
    "message": "`document_ids` is required"
}
停止解析文档

删除 /api/v1/datasets/{dataset_id}/chunks

停止解析指定文档。

请求

方法：删除
URL：/api/v1/datasets/{dataset_id}/chunks
标题：
'content-Type: application/json'
'Authorization: Bearer <YOUR_API_KEY>'
身体：
"document_ids"：list[string]
请求示例

curl --request DELETE \
     --url http://{address}/api/v1/datasets/{dataset_id}/chunks \
     --header 'Content-Type: application/json' \
     --header 'Authorization: Bearer <YOUR_API_KEY>' \
     --data '
     {
          "document_ids": ["97a5f1c2759811efaa500242ac120004","97ad64b6759811ef9fc30242ac120004"]
     }'
请求参数

dataset_id：（路径参数）
关联的数据集ID。
"document_ids"：（正文参数），list[string]，必填
应停止解析的文档的ID。
回应

成功：

{
    "code": 0
}
失败：

{
    "code": 102,
    "message": "`document_ids` is required"
}
数据集中的块管理

添加块

发布 /api/v1/datasets/{dataset_id}/documents/{document_id}/chunks

将块添加到指定数据集中的指定文档中。

请求

方法：POST
URL：/api/v1/datasets/{dataset_id}/documents/{document_id}/chunks
标题：
'content-Type: application/json'
'Authorization: Bearer <YOUR_API_KEY>'
身体：
"content"：string
"important_keywords"：list[string]
请求示例

curl --request POST \
     --url http://{address}/api/v1/datasets/{dataset_id}/documents/{document_id}/chunks \
     --header 'Content-Type: application/json' \
     --header 'Authorization: Bearer <YOUR_API_KEY>' \
     --data '
     {
          "content": "<CHUNK_CONTENT_HERE>"
     }'
请求参数

dataset_id：（路径参数）
关联的数据集ID。
document_ids：（路径参数）
关联的文档 ID。
"content"：（正文参数），string，必填
块的文本内容。
"important_keywords（正文参数），list[string]
用块标记的关键术语或短语。
"questions"（正文参数），list[string]如果有给定的问题，嵌入的块将基于它们
回应

成功：

{
    "code": 0,
    "data": {
        "chunk": {
            "content": "who are you",
            "create_time": "2024-12-30 16:59:55",
            "create_timestamp": 1735549195.969164,
            "dataset_id": "72f36e1ebdf411efb7250242ac120006",
            "document_id": "61d68474be0111ef98dd0242ac120006",
            "id": "12ccdc56e59837e5",
            "important_keywords": [],
            "questions": []
        }
    }
}
失败：

{
    "code": 102,
    "message": "`content` is required"
}
列表块

获得 /api/v1/datasets/{dataset_id}/documents/{document_id}/chunks?keywords={keywords}&page={page}&page_size={page_size}&id={id}

列出指定文档中的块。

请求

方法：GET
URL：/api/v1/datasets/{dataset_id}/documents/{document_id}/chunks?keywords={keywords}&page={page}&page_size={page_size}&id={chunk_id}
标题：
'Authorization: Bearer <YOUR_API_KEY>'
请求示例

curl --request GET \
     --url http://{address}/api/v1/datasets/{dataset_id}/documents/{document_id}/chunks?keywords={keywords}&page={page}&page_size={page_size}&id={chunk_id} \
     --header 'Authorization: Bearer <YOUR_API_KEY>' 
请求参数

dataset_id：（路径参数）
关联的数据集ID。
document_id：（路径参数）
关联的文档 ID。
keywords（过滤器参数），string
用于匹配块内容的关键字。
page（过滤器参数），integer
指定将显示块的页面。默认为1。
page_size（过滤器参数），integer
每页上的最大块数。默认为1024。
id（过滤器参数），string
要检索的块的ID。
回应

成功：

{
    "code": 0,
    "data": {
        "chunks": [
            {
                "available": true,
                "content": "This is a test content.",
                "docnm_kwd": "1.txt",
                "document_id": "b330ec2e91ec11efbc510242ac120004",
                "id": "b48c170e90f70af998485c1065490726",
                "image_id": "",
                "important_keywords": "",
                "positions": [
                    ""
                ]
            }
        ],
        "doc": {
            "chunk_count": 1,
            "chunk_method": "naive",
            "create_date": "Thu, 24 Oct 2024 09:45:27 GMT",
            "create_time": 1729763127646,
            "created_by": "69736c5e723611efb51b0242ac120007",
            "dataset_id": "527fa74891e811ef9c650242ac120006",
            "id": "b330ec2e91ec11efbc510242ac120004",
            "location": "1.txt",
            "name": "1.txt",
            "parser_config": {
                "chunk_token_num": 128,
                "delimiter": "\\n",
                "html4excel": false,
                "layout_recognize": true,
                "raptor": {
                    "use_raptor": false
                }
            },
            "process_begin_at": "Thu, 24 Oct 2024 09:56:44 GMT",
            "process_duration": 0.54213,
            "progress": 0.0,
            "progress_msg": "Task dispatched...",
            "run": "2",
            "size": 17966,
            "source_type": "local",
            "status": "1",
            "thumbnail": "",
            "token_count": 8,
            "type": "doc",
            "update_date": "Thu, 24 Oct 2024 11:03:15 GMT",
            "update_time": 1729767795721
        },
        "total": 1
    }
}
失败：

{
    "code": 102,
    "message": "You don't own the document 5c5999ec7be811ef9cab0242ac12000e5."
}
删除块

删除 /api/v1/datasets/{dataset_id}/documents/{document_id}/chunks

按ID删除块。

请求

方法：删除
URL：/api/v1/datasets/{dataset_id}/documents/{document_id}/chunks
标题：
'content-Type: application/json'
'Authorization: Bearer <YOUR_API_KEY>'
身体：
"chunk_ids"：list[string]
请求示例

curl --request DELETE \
     --url http://{address}/api/v1/datasets/{dataset_id}/documents/{document_id}/chunks \
     --header 'Content-Type: application/json' \
     --header 'Authorization: Bearer <YOUR_API_KEY>' \
     --data '
     {
          "chunk_ids": ["test_1", "test_2"]
     }'
请求参数

dataset_id：（路径参数）
关联的数据集ID。
document_ids：（路径参数）
关联的文档 ID。
"chunk_ids"：（主体参数），list[string]
要删除的块的ID。如果没有指定，指定文档的所有块都将被删除。
回应

成功：

{
    "code": 0
}
失败：

{
    "code": 102,
    "message": "`chunk_ids` is required"
}
更新块

放 /api/v1/datasets/{dataset_id}/documents/{document_id}/chunks/{chunk_id}

更新指定块的内容或配置。

请求

方法：PUT
URL：/api/v1/datasets/{dataset_id}/documents/{document_id}/chunks/{chunk_id}
标题：
'content-Type: application/json'
'Authorization: Bearer <YOUR_API_KEY>'
身体：
"content"：string
"important_keywords"：list[string]
"available"：boolean
请求示例

curl --request PUT \
     --url http://{address}/api/v1/datasets/{dataset_id}/documents/{document_id}/chunks/{chunk_id} \
     --header 'Content-Type: application/json' \
     --header 'Authorization: Bearer <YOUR_API_KEY>' \
     --data '
     {   
          "content": "ragflow123",  
          "important_keywords": []  
     }'
请求参数

dataset_id：（路径参数）
关联的数据集ID。
document_ids：（路径参数）
关联的文档 ID。
chunk_id：（路径参数）
要更新的块的ID。
"content"：（主体参数），string
块的文本内容。
"important_keywords"：（主体参数），list[string]
用块标记的关键术语或短语列表。
"available"：（正文参数）boolean
数据集中块的可用性状态。价值选项：
true：可用（默认）
false：不可用
回应

成功：

{
    "code": 0
}
失败：

{
    "code": 102,
    "message": "Can't find this chunk 29a2d9987e16ba331fb4d7d30d99b71d2"
}
检索块

发布 /api/v1/retrieval

从指定的数据集中检索块。

请求

方法：POST
URL：/api/v1/retrieval
标题：
'content-Type: application/json'
'Authorization: Bearer <YOUR_API_KEY>'
身体：
"question"：string
"dataset_ids"：list[string]
"document_ids"：list[string]
"page"：integer
"page_size"：integer
"similarity_threshold"：float
"vector_similarity_weight"：float
"top_k"：integer
"rerank_id"：string
"keyword"：boolean
"highlight"：boolean
请求示例

curl --request POST \
     --url http://{address}/api/v1/retrieval \
     --header 'Content-Type: application/json' \
     --header 'Authorization: Bearer <YOUR_API_KEY>' \
     --data '
     {
          "question": "What is advantage of ragflow?",
          "dataset_ids": ["b2a62730759d11ef987d0242ac120004"],
          "document_ids": ["77df9ef4759a11ef8bdd0242ac120004"]
     }'
请求参数

"question"：（正文参数），string，必填
用户查询或查询关键字。
"dataset_ids"：（正文参数）list[string]
要搜索的数据集的ID。如果您没有设置此参数，请确保您设置了"document_ids"
"document_ids"：（主体参数），list[string]
要搜索的文件的ID。确保所有选定的文档都使用相同的嵌入模型。否则，会出现错误。如果您没有设置此参数，请确保您设置了"dataset_ids"
"page"：（主体参数），integer
指定将显示块的页面。默认为1。
"page_size"：（正文参数）
每页上的最大块数。默认为30。
"similarity_threshold"：（正文参数）
最低相似度分数。默认为0.2。
"vector_similarity_weight"：（主体参数），float
向量质素相似性的权重。默认为0.3。如果x表示向量等弦相似性的权重，那么（1 - x）就是术语相似权重。
"top_k"：（主体参数），integer
参与向量cosine计算的块数。默认为1024。
"rerank_id"：（主体参数），integer
重新排名模型的ID。
"keyword"：（主体参数），boolean
指示是否启用基于关键字的匹配：
true：启用基于关键字的匹配。
false：禁用基于关键字的匹配（默认）。
"highlight"：（主体参数），boolean
指定是否在结果中启用匹配的术语的突出显示：
true：启用匹配术语的突出显示。
false：禁用匹配术语的高亮显示（默认）。
回应

成功：

{
    "code": 0,
    "data": {
        "chunks": [
            {
                "content": "ragflow content",
                "content_ltks": "ragflow content",
                "document_id": "5c5999ec7be811ef9cab0242ac120005",
                "document_keyword": "1.txt",
                "highlight": "<em>ragflow</em> content",
                "id": "d78435d142bd5cf6704da62c778795c5",
                "image_id": "",
                "important_keywords": [
                    ""
                ],
                "kb_id": "c7ee74067a2c11efb21c0242ac120006",
                "positions": [
                    ""
                ],
                "similarity": 0.9669436601210759,
                "term_similarity": 1.0,
                "vector_similarity": 0.8898122004035864
            }
        ],
        "doc_aggs": [
            {
                "count": 1,
                "doc_id": "5c5999ec7be811ef9cab0242ac120005",
                "doc_name": "1.txt"
            }
        ],
        "total": 1
    }
}
失败：

{
    "code": 102,
    "message": "`datasets` is required."
}
聊天助理管理

创建聊天助手

发布 /api/v1/chats

创建聊天助手。

请求

方法：POST
URL：/api/v1/chats
标题：
'content-Type: application/json'
'Authorization: Bearer <YOUR_API_KEY>'
身体：
"name"：string
"avatar"：string
"dataset_ids"：list[string]
"llm"：object
"prompt"：object
请求示例

curl --request POST \
     --url http://{address}/api/v1/chats \
     --header 'Content-Type: application/json' \
     --header 'Authorization: Bearer <YOUR_API_KEY>' \
     --data '{
    "dataset_ids": ["0b2cbc8c877f11ef89070242ac120005"],
    "name":"new_chat_1"
}'
请求参数

"name"：（正文参数），string，必填
聊天助手的名称。
"avatar"：（主体参数），string
头像的Base64编码。
"dataset_ids"：（主体参数），list[string]
关联数据集的ID。
"llm"：（主体参数），object
The LLM settings for the chat assistant to create. If it is not explicitly set, a JSON object with the following values will be generated as the default. An llm JSON object contains the following attributes:
"model_name"，string
聊天模型名称。如果未设置，将使用用户的默认聊天模式。
"temperature"：float
控制模型预测的随机性。较低的温度会产生更保守的反应，而较高的温度会产生更有创意和多样化的反应。默认为0.1。
"top_p"：float
也称为“核采样”，该参数设置了一个阈值，用于选择一组较小的单词来抽样。它专注于最有可能的单词，切断了不太可能的单词。默认为0.3
"presence_penalty"：float
这阻止了模型通过惩罚对话中已经出现的单词来重复相同的信息。默认为0.4。
"frequency penalty"：float
类似于存在惩罚，这减少了模型频繁重复相同单词的倾向。默认为0.7。
"prompt"：（主体参数），object
法学硕士要遵循的说明。如果未显式设置，则将默认生成具有以下值的JSON对象。promptJSON对象包含以下属性：
"similarity_threshold": float RAGFlow employs either a combination of weighted keyword similarity and weighted vector cosine similarity, or a combination of weighted keyword similarity and weighted reranking score during retrieval. This argument sets the threshold for similarities between the user query and chunks. If a similarity score falls below this threshold, the corresponding chunk will be excluded from the results. The default value is 0.2.
"keywords_similarity_weight"：float此参数设置了混合相似性分数中关键字相似性与向量等式相似性或重新排名模型相似性的权重。通过调整此权重，您可以控制关键字相似性与其他相似性度量的影响。默认值是0.7。
"top_n": int This argument specifies the number of top chunks with similarity scores above the similarity_threshold that are fed to the LLM. The LLM will only access these 'top N' chunks. The default value is 6.
"variables"：object[]此参数列出了在聊天配置的“系统”字段中使用的变量。请注意：
"knowledge"是一个保留变量，它代表检索到的块。
“系统”中的所有变量都应放在括号中。
默认值为[{"key": "knowledge", "optional": true}]。
"rerank_model"：string如果未指定，将使用向量等位线相似性；否则，将使用重新排名分数。
top_k：int是指根据特定排名标准从列表或集合中重新排序或选择前k个项目的过程。默认为1024。
"empty_response": string If nothing is retrieved in the dataset for the user's question, this will be used as the response. To allow the LLM to improvise when nothing is found, leave this blank.
"opener": string The opening greeting for the user. Defaults to "Hi! I am your assistant, can I help you?".
"show_quote：boolean指示是否应显示文本源。默认为true。
"prompt"：string提示内容。
回应

成功：

{
    "code": 0,
    "data": {
        "avatar": "",
        "create_date": "Thu, 24 Oct 2024 11:18:29 GMT",
        "create_time": 1729768709023,
        "dataset_ids": [
            "527fa74891e811ef9c650242ac120006"
        ],
        "description": "A helpful Assistant",
        "do_refer": "1",
        "id": "b1f2f15691f911ef81180242ac120003",
        "language": "English",
        "llm": {
            "frequency_penalty": 0.7,
            "model_name": "qwen-plus@Tongyi-Qianwen",
            "presence_penalty": 0.4,
            "temperature": 0.1,
            "top_p": 0.3
        },
        "name": "12234",
        "prompt": {
            "empty_response": "Sorry! No relevant content was found in the knowledge base!",
            "keywords_similarity_weight": 0.3,
            "opener": "Hi! I'm your assistant, what can I do for you?",
            "prompt": "You are an intelligent assistant. Please summarize the content of the knowledge base to answer the question. Please list the data in the knowledge base and answer in detail. When all knowledge base content is irrelevant to the question, your answer must include the sentence \"The answer you are looking for is not found in the knowledge base!\" Answers need to consider chat history.\n ",
            "rerank_model": "",
            "similarity_threshold": 0.2,
            "top_n": 6,
            "variables": [
                {
                    "key": "knowledge",
                    "optional": false
                }
            ]
        },
        "prompt_type": "simple",
        "status": "1",
        "tenant_id": "69736c5e723611efb51b0242ac120007",
        "top_k": 1024,
        "update_date": "Thu, 24 Oct 2024 11:18:29 GMT",
        "update_time": 1729768709023
    }
}
失败：

{
    "code": 102,
    "message": "Duplicated chat name in creating dataset."
}
更新聊天助手

放 /api/v1/chats/{chat_id}

更新指定聊天助理的配置。

请求

方法：PUT
URL：/api/v1/chats/{chat_id}
标题：
'content-Type: application/json'
'Authorization: Bearer <YOUR_API_KEY>'
身体：
"name"：string
"avatar"：string
"dataset_ids"：list[string]
"llm"：object
"prompt"：object
请求示例

curl --request PUT \
     --url http://{address}/api/v1/chats/{chat_id} \
     --header 'Content-Type: application/json' \
     --header 'Authorization: Bearer <YOUR_API_KEY>' \
     --data '
     {
          "name":"Test"
     }'
参数

chat_id：（路径参数）
要更新的聊天助手的ID。
"name"：（正文参数），string，必填
聊天助理的修改名称。
"avatar"：（主体参数），string
头像的Base64编码。
"dataset_ids"：（主体参数），list[string]
关联数据集的ID。
"llm"：（主体参数），object
聊天助手要创建的LLM设置。如果没有明确设置，将生成具有以下值的字典作为默认值。llm对象包含以下属性：
"model_name"，string
聊天模型名称。如果未设置，将使用用户的默认聊天模式。
"temperature"：float
控制模型预测的随机性。较低的温度会产生更保守的反应，而较高的温度会产生更有创意和多样化的反应。默认为0.1。
"top_p"：float
也称为“核采样”，该参数设置了一个阈值，用于选择一组较小的单词来抽样。它专注于最有可能的单词，切断了不太可能的单词。默认为0.3
"presence_penalty"：float
这阻止了模型通过惩罚对话中已经出现的单词来重复相同的信息。默认为0.2。
"frequency penalty"：float
类似于存在惩罚，这减少了模型频繁重复相同单词的倾向。默认为0.7。
"prompt"：（主体参数），object
法学硕士要遵循的说明。prompt对象包含以下属性：
"similarity_threshold": float RAGFlow employs either a combination of weighted keyword similarity and weighted vector cosine similarity, or a combination of weighted keyword similarity and weighted rerank score during retrieval. This argument sets the threshold for similarities between the user query and chunks. If a similarity score falls below this threshold, the corresponding chunk will be excluded from the results. The default value is 0.2.
"keywords_similarity_weight"：float此参数设置了混合相似性分数中关键字相似性与向量等式相似性或重新排名模型相似性的权重。通过调整此权重，您可以控制关键字相似性与其他相似性度量的影响。默认值是0.7。
"top_n": int This argument specifies the number of top chunks with similarity scores above the similarity_threshold that are fed to the LLM. The LLM will only access these 'top N' chunks. The default value is 8.
"variables"：object[]此参数列出了在聊天配置的“系统”字段中使用的变量。请注意：
"knowledge"是一个保留变量，它代表检索到的块。
“系统”中的所有变量都应放在括号中。
默认值是[{"key": "knowledge", "optional": true}]
"rerank_model"：string如果未指定，将使用向量等位线相似性；否则，将使用重新排名分数。
"empty_response": string If nothing is retrieved in the dataset for the user's question, this will be used as the response. To allow the LLM to improvise when nothing is found, leave this blank.
"opener": string The opening greeting for the user. Defaults to "Hi! I am your assistant, can I help you?".
"show_quote：boolean指示是否应显示文本源。默认为true。
"prompt"：string提示内容。
回应

成功：

{
    "code": 0
}
失败：

{
    "code": 102,
    "message": "Duplicated chat name in updating dataset."
}
删除聊天助手

删除 /api/v1/chats

按 ID 删除聊天助理。

请求

方法：删除
URL：/api/v1/chats
标题：
'content-Type: application/json'
'Authorization: Bearer <YOUR_API_KEY>'
身体：
"ids"：list[string]
请求示例

curl --request DELETE \
     --url http://{address}/api/v1/chats \
     --header 'Content-Type: application/json' \
     --header 'Authorization: Bearer <YOUR_API_KEY>' \
     --data '
     {
          "ids": ["test_1", "test_2"]
     }'
请求参数

"ids"：（主体参数），list[string]
要删除的聊天助手的ID。如果未指定，系统中的所有聊天助手都将被删除。
回应

成功：

{
    "code": 0
}
失败：

{
    "code": 102,
    "message": "ids are required"
}
列出聊天助手

获得 /api/v1/chats?page={page}&page_size={page_size}&orderby={orderby}&desc={desc}&name={chat_name}&id={chat_id}

列出聊天助手。

请求

方法：GET
URL：/api/v1/chats?page={page}&page_size={page_size}&orderby={orderby}&desc={desc}&name={chat_name}&id={chat_id}
标题：
'Authorization: Bearer <YOUR_API_KEY>'
请求示例

curl --request GET \
     --url http://{address}/api/v1/chats?page={page}&page_size={page_size}&orderby={orderby}&desc={desc}&name={chat_name}&id={chat_id} \
     --header 'Authorization: Bearer <YOUR_API_KEY>'
请求参数

page：（过滤参数），integer
指定将显示聊天助手的页面。默认为1。
page_size：（过滤参数），integer
每个页面上的聊天助手数量。默认为30。
orderby：（过滤参数），string
对结果进行排序的属性。可用选项：
create_time（默认）
update_time
desc：（过滤参数），boolean
指示检索到的聊天助手是否应按降序排序。默认为true。
id：（过滤参数），string
要检索的聊天助手的ID。
name：（过滤参数），string
要检索的聊天助手的名称。
回应

成功：

{
    "code": 0,
    "data": [
        {
            "avatar": "",
            "create_date": "Fri, 18 Oct 2024 06:20:06 GMT",
            "create_time": 1729232406637,
            "description": "A helpful Assistant",
            "do_refer": "1",
            "id": "04d0d8e28d1911efa3630242ac120006",
            "dataset_ids": ["527fa74891e811ef9c650242ac120006"],
            "language": "English",
            "llm": {
                "frequency_penalty": 0.7,
                "model_name": "qwen-plus@Tongyi-Qianwen",
                "presence_penalty": 0.4,
                "temperature": 0.1,
                "top_p": 0.3
            },
            "name": "13243",
            "prompt": {
                "empty_response": "Sorry! No relevant content was found in the knowledge base!",
                "keywords_similarity_weight": 0.3,
                "opener": "Hi! I'm your assistant, what can I do for you?",
                "prompt": "You are an intelligent assistant. Please summarize the content of the knowledge base to answer the question. Please list the data in the knowledge base and answer in detail. When all knowledge base content is irrelevant to the question, your answer must include the sentence \"The answer you are looking for is not found in the knowledge base!\" Answers need to consider chat history.\n",
                "rerank_model": "",
                "similarity_threshold": 0.2,
                "top_n": 6,
                "variables": [
                    {
                        "key": "knowledge",
                        "optional": false
                    }
                ]
            },
            "prompt_type": "simple",
            "status": "1",
            "tenant_id": "69736c5e723611efb51b0242ac120007",
            "top_k": 1024,
            "update_date": "Fri, 18 Oct 2024 06:20:06 GMT",
            "update_time": 1729232406638
        }
    ]
}
失败：

{
    "code": 102,
    "message": "The chat doesn't exist"
}
会话管理

使用聊天助手创建会话

发布 /api/v1/chats/{chat_id}/sessions

使用聊天助理创建会话。

请求

方法：POST
URL：/api/v1/chats/{chat_id}/sessions
标题：
'content-Type: application/json'
'Authorization: Bearer <YOUR_API_KEY>'
身体：
"name"：string
"user_id"：string（可选）
请求示例

curl --request POST \
     --url http://{address}/api/v1/chats/{chat_id}/sessions \
     --header 'Content-Type: application/json' \
     --header 'Authorization: Bearer <YOUR_API_KEY>' \
     --data '
     {
          "name": "new session"
     }'
请求参数

chat_id：（路径参数）
关联聊天助理的 ID。
"name"：（主体参数），string
要创建的聊天会话的名称。
"user_id"：（主体参数），string
可选的用户定义ID。
回应

成功：

{
    "code": 0,
    "data": {
        "chat_id": "2ca4b22e878011ef88fe0242ac120005",
        "create_date": "Fri, 11 Oct 2024 08:46:14 GMT",
        "create_time": 1728636374571,
        "id": "4606b4ec87ad11efbc4f0242ac120006",
        "messages": [
            {
                "content": "Hi! I am your assistant, can I help you?",
                "role": "assistant"
            }
        ],
        "name": "new session",
        "update_date": "Fri, 11 Oct 2024 08:46:14 GMT",
        "update_time": 1728636374571
    }
}
失败：

{
    "code": 102,
    "message": "Name cannot be empty."
}
更新聊天助理的会话

放 /api/v1/chats/{chat_id}/sessions/{session_id}

更新指定聊天助理的会话。

请求

方法：PUT
URL：/api/v1/chats/{chat_id}/sessions/{session_id}
标题：
'content-Type: application/json'
'Authorization: Bearer <YOUR_API_KEY>'
身体：
"name：string
"user_id：string（可选）
请求示例

curl --request PUT \
     --url http://{address}/api/v1/chats/{chat_id}/sessions/{session_id} \
     --header 'Content-Type: application/json' \
     --header 'Authorization: Bearer <YOUR_API_KEY>' \
     --data '
     {
          "name": "<REVISED_SESSION_NAME_HERE>"
     }'
请求参数

chat_id：（路径参数）
关联聊天助理的 ID。
session_id：（路径参数）
要更新的会话ID。
"name"：（身体参数），string
会议的修订名称。
"user_id"：（主体参数），string
可选的用户定义ID。
回应

成功：

{
    "code": 0
}
失败：

{
    "code": 102,
    "message": "Name cannot be empty."
}
列出聊天助理的会话

获得 /api/v1/chats/{chat_id}/sessions?page={page}&page_size={page_size}&orderby={orderby}&desc={desc}&name={session_name}&id={session_id}

列出与指定聊天助手关联的会话。

请求

方法：GET
URL：/api/v1/chats/{chat_id}/sessions?page={page}&page_size={page_size}&orderby={orderby}&desc={desc}&name={session_name}&id={session_id}&user_id={user_id}
标题：
'Authorization: Bearer <YOUR_API_KEY>'
请求示例

curl --request GET \
     --url http://{address}/api/v1/chats/{chat_id}/sessions?page={page}&page_size={page_size}&orderby={orderby}&desc={desc}&name={session_name}&id={session_id} \
     --header 'Authorization: Bearer <YOUR_API_KEY>'
请求参数

chat_id：（路径参数）
关联聊天助理的 ID。
page：（过滤参数），integer
指定将显示会话的页面。默认为1。
page_size：（过滤参数），integer
每个页面上的会话数量。默认为30。
orderby：（过滤参数），string
会话应该排序的字段。可用选项：
create_time（默认）
update_time
desc：（过滤参数），boolean
指示检索到的会话是否应按降序排序。默认为true。
name：（过滤器参数）string
要检索的聊天会话的名称。
id：（过滤参数），string
要检索的聊天会话的ID。
user_id：（过滤参数），string
创建会话时传递的可选用户定义ID。
回应

成功：

{
    "code": 0,
    "data": [
        {
            "chat": "2ca4b22e878011ef88fe0242ac120005",
            "create_date": "Fri, 11 Oct 2024 08:46:43 GMT",
            "create_time": 1728636403974,
            "id": "578d541e87ad11ef96b90242ac120006",
            "messages": [
                {
                    "content": "Hi! I am your assistant, can I help you?",
                    "role": "assistant"
                }
            ],
            "name": "new session",
            "update_date": "Fri, 11 Oct 2024 08:46:43 GMT",
            "update_time": 1728636403974
        }
    ]
}
失败：

{
    "code": 102,
    "message": "The session doesn't exist"
}
删除聊天助理的会话

删除 /api/v1/chats/{chat_id}/sessions

按 ID 删除聊天助理的会话。

请求

方法：删除
URL：/api/v1/chats/{chat_id}/sessions
标题：
'content-Type: application/json'
'Authorization: Bearer <YOUR_API_KEY>'
身体：
"ids"：list[string]
请求示例

curl --request DELETE \
     --url http://{address}/api/v1/chats/{chat_id}/sessions \
     --header 'Content-Type: application/json' \
     --header 'Authorization: Bearer <YOUR_API_KEY>' \
     --data '
     {
          "ids": ["test_1", "test_2"]
     }'
请求参数

chat_id：（路径参数）
关联聊天助理的 ID。
"ids"：（身体参数），list[string]
要删除的会话ID。如果未指定，与指定聊天助手关联的所有会话都将被删除。
回应

成功：

{
    "code": 0
}
失败：

{
    "code": 102,
    "message": "The chat doesn't own the session"
}
与聊天助手对话

发布 /api/v1/chats/{chat_id}/completions

向指定的聊天助理提问，以开始人工智能驱动的对话。

:::提示说明

在流媒体模式下，并非所有响应都包含参考，因为这取决于系统的判断。

在流媒体模式下，最后一条消息是一条空消息：

data:
{
  "code": 0,
  "data": true
}
::：

请求

方法：POST
URL：/api/v1/chats/{chat_id}/completions
标题：
'content-Type: application/json'
'Authorization: Bearer <YOUR_API_KEY>'
身体：
"question"：string
"stream"：boolean
"session_id"：string（可选）
"user_id：string（可选）
请求示例

curl --request POST \
     --url http://{address}/api/v1/chats/{chat_id}/completions \
     --header 'Content-Type: application/json' \
     --header 'Authorization: Bearer <YOUR_API_KEY>' \
     --data-binary '
     {
     }'
curl --request POST \
     --url http://{address}/api/v1/chats/{chat_id}/completions \
     --header 'Content-Type: application/json' \
     --header 'Authorization: Bearer <YOUR_API_KEY>' \
     --data-binary '
     {
          "question": "Who are you",
          "stream": true,
          "session_id":"9fa7691cb85c11ef9c5f0242ac120005"
     }'
请求参数

chat_id：（路径参数）
关联聊天助理的 ID。
"question"：（正文参数），string，必填
开始人工智能驱动的对话的问题。
"stream"：（身体参数），boolean
指示是否以流式输出响应：
true：启用流媒体（默认）。
false：禁用流媒体。
"session_id"：（身体参数）
会话的ID。如果没有提供，将生成一个新的会话。
"user_id"：（主体参数），string
可选的用户定义ID。仅在未提供session_id有效。
回应

没有session_id的成功：

data:{
    "code": 0,
    "message": "",
    "data": {
        "answer": "Hi! I'm your assistant, what can I do for you?",
        "reference": {},
        "audio_binary": null,
        "id": null,
        "session_id": "b01eed84b85611efa0e90242ac120005"
    }
}
data:{
    "code": 0,
    "message": "",
    "data": true
}
session_id成功：

data:{
    "code": 0,
    "data": {
        "answer": "I am an intelligent assistant designed to help answer questions by summarizing content from a",
        "reference": {},
        "audio_binary": null,
        "id": "a84c5dd4-97b4-4624-8c3b-974012c8000d",
        "session_id": "82b0ab2a9c1911ef9d870242ac120006"
    }
}
data:{
    "code": 0,
    "data": {
        "answer": "I am an intelligent assistant designed to help answer questions by summarizing content from a knowledge base. My responses are based on the information available in the knowledge base and",
        "reference": {},
        "audio_binary": null,
        "id": "a84c5dd4-97b4-4624-8c3b-974012c8000d",
        "session_id": "82b0ab2a9c1911ef9d870242ac120006"
    }
}
data:{
    "code": 0,
    "data": {
        "answer": "I am an intelligent assistant designed to help answer questions by summarizing content from a knowledge base. My responses are based on the information available in the knowledge base and any relevant chat history.",
        "reference": {},
        "audio_binary": null,
        "id": "a84c5dd4-97b4-4624-8c3b-974012c8000d",
        "session_id": "82b0ab2a9c1911ef9d870242ac120006"
    }
}
data:{
    "code": 0,
    "data": {
        "answer": "I am an intelligent assistant designed to help answer questions by summarizing content from a knowledge base ##0$$. My responses are based on the information available in the knowledge base and any relevant chat history.",
        "reference": {
            "total": 1,
            "chunks": [
                {
                    "id": "faf26c791128f2d5e821f822671063bd",
                    "content": "xxxxxxxx",
                    "document_id": "dd58f58e888511ef89c90242ac120006",
                    "document_name": "1.txt",
                    "dataset_id": "8e83e57a884611ef9d760242ac120006",
                    "image_id": "",
                    "similarity": 0.7,
                    "vector_similarity": 0.0,
                    "term_similarity": 1.0,
                    "positions": [
                        ""
                    ]
                }
            ],
            "doc_aggs": [
                {
                    "doc_name": "1.txt",
                    "doc_id": "dd58f58e888511ef89c90242ac120006",
                    "count": 1
                }
            ]
        },
        "prompt": "xxxxxxxxxxx",
        "id": "a84c5dd4-97b4-4624-8c3b-974012c8000d",
        "session_id": "82b0ab2a9c1911ef9d870242ac120006"
    }
}
data:{
    "code": 0,
    "data": true
}
失败：

{
    "code": 102,
    "message": "Please input your question."
}
与代理创建会话

发布 /api/v1/agents/{agent_id}/sessions

与代理创建会话。

请求

方法：POST
URL：/api/v1/agents/{agent_id}/sessions?user_id={user_id}
标题：
'content-Type: application/json' or 'multipart/form-data'
'Authorization: Bearer <YOUR_API_KEY>'
身体：
所需的参数：str
其他参数：开始组件中指定的参数。
请求示例

如果您的代理中的Begin组件不使用所需的参数：

curl --request POST \
     --url http://{address}/api/v1/agents/{agent_id}/sessions \
     --header 'Content-Type: application/json' \
     --header 'Authorization: Bearer <YOUR_API_KEY>' \
     --data '{
     }'
如果您代理中的开始组件需要所需的参数：

curl --request POST \
     --url http://{address}/api/v1/agents/{agent_id}/sessions \
     --header 'Content-Type: application/json' \
     --header 'Authorization: Bearer <YOUR_API_KEY>' \
     --data '{
            "lang":"Japanese",
            "file":"Who are you"
     }'
如果您的代理中的Begin组件需要所需的文件参数：

curl --request POST \
     --url http://{address}/api/v1/agents/{agent_id}/sessions?user_id={user_id} \
     --header 'Content-Type: multipart/form-data' \
     --header 'Authorization: Bearer <YOUR_API_KEY>' \
     --form '<FILE_KEY>=@./test1.png'    
请求参数

agent_id：（路径参数）
关联代理的ID。
user_id：（过滤器参数）在上传文件时创建会话时，用于解析文档（特别是图像）的可选用户定义ID。
回应

成功：

{
    "code": 0,
    "data": {
        "agent_id": "b4a39922b76611efaa1a0242ac120006",
        "dsl": {
            "answer": [],
            "components": {
                "Answer:GreenReadersDrum": {
                    "downstream": [],
                    "obj": {
                        "component_name": "Answer",
                        "inputs": [],
                        "output": null,
                        "params": {}
                    },
                    "upstream": []
                },
                "begin": {
                    "downstream": [],
                    "obj": {
                        "component_name": "Begin",
                        "inputs": [],
                        "output": {},
                        "params": {}
                    },
                    "upstream": []
                }
            },
            "embed_id": "",
            "graph": {
                "edges": [],
                "nodes": [
                    {
                        "data": {
                            "label": "Begin",
                            "name": "begin"
                        },
                        "dragging": false,
                        "height": 44,
                        "id": "begin",
                        "position": {
                            "x": 53.25688640427177,
                            "y": 198.37155679786412
                        },
                        "positionAbsolute": {
                            "x": 53.25688640427177,
                            "y": 198.37155679786412
                        },
                        "selected": false,
                        "sourcePosition": "left",
                        "targetPosition": "right",
                        "type": "beginNode",
                        "width": 200
                    },
                    {
                        "data": {
                            "form": {},
                            "label": "Answer",
                            "name": "dialog_0"
                        },
                        "dragging": false,
                        "height": 44,
                        "id": "Answer:GreenReadersDrum",
                        "position": {
                            "x": 360.43473114516974,
                            "y": 207.29298425089348
                        },
                        "positionAbsolute": {
                            "x": 360.43473114516974,
                            "y": 207.29298425089348
                        },
                        "selected": false,
                        "sourcePosition": "right",
                        "targetPosition": "left",
                        "type": "logicNode",
                        "width": 200
                    }
                ]
            },
            "history": [],
            "messages": [],
            "path": [
                [
                    "begin"
                ],
                []
            ],
            "reference": []
        },
        "id": "2581031eb7a311efb5200242ac120005",
        "message": [
            {
                "content": "Hi! I'm your smart assistant. What can I do for you?",
                "role": "assistant"
            }
        ],
        "source": "agent",
        "user_id": "69736c5e723611efb51b0242ac120007"
    }
}
失败：

{
    "code": 102,
    "message": "Agent not found."
}
与经纪人交谈

发布 /api/v1/agents/{agent_id}/completions

向指定的代理提问，以开始人工智能驱动的对话。

:::提示说明

在流媒体模式下，并非所有响应都包含参考，因为这取决于系统的判断。

在流媒体模式下，最后一条消息是一条空消息：

data:
{
  "code": 0,
  "data": true
}
::：

请求

方法：POST
URL：/api/v1/agents/{agent_id}/completions
标题：
'content-Type: application/json'
'Authorization: Bearer <YOUR_API_KEY>'
身体：
"question"：string
"stream"：boolean
"session_id"：string
"user_id"：string（可选）
"sync_dsl"：boolean（可选）
其他参数：string
:::info 重要，您可以在请求正文中包含自定义参数，但首先确保它们在Begin代理组件中定义。:::

请求示例

如果Begin组件不接受参数，以下代码将创建一个会话。
curl --request POST \
     --url http://{address}/api/v1/agents/{agent_id}/completions \
     --header 'Content-Type: application/json' \
     --header 'Authorization: Bearer <YOUR_API_KEY>' \
     --data-binary '
     {
     }'
如果Begin组件接受参数，以下代码将创建一个会话。
curl --request POST \
     --url http://{address}/api/v1/agents/{agent_id}/completions \
     --header 'Content-Type: application/json' \
     --header 'Authorization: Bearer <YOUR_API_KEY>' \
     --data-binary '
     {
          "lang":"English",
          "file":"How is the weather tomorrow?"
     }'
以下代码将执行完成过程

curl --request POST \
     --url http://{address}/api/v1/agents/{agent_id}/completions \
     --header 'Content-Type: application/json' \
     --header 'Authorization: Bearer <YOUR_API_KEY>' \
     --data-binary '
     {
          "question": "Hello",
          "stream": true,
          "session_id": "cb2f385cb86211efa36e0242ac120005"
     }'
请求参数

agent_id：（路径参数），string
关联代理的ID。
"question"：（正文参数），string，必填
开始人工智能驱动的对话的问题。
"stream"：（身体参数），boolean
指示是否以流式输出响应：
true：启用流媒体（默认）。
false：禁用流媒体。
"session_id"：（身体参数）
会话的 ID。如果没有提供，将生成一个新的会话。
"user_id"：（主体参数），string
可选的用户定义ID。仅在未提供session_id有效。
"sync_dsl": (Body parameter), boolean Whether to synchronize the changes to existing sessions when an agent is modified, defaults to false.
其他参数：（身体参数）
Begin 组件中指定的参数。
回应

成功没有提供session_id，并且在Begin组件中没有指定参数：

data:{
    "code": 0,
    "message": "",
    "data": {
        "answer": "Hi! I'm your smart assistant. What can I do for you?",
        "reference": {},
        "id": "31e6091d-88d4-441b-ac65-eae1c055be7b",
        "session_id": "2987ad3eb85f11efb2a70242ac120005"
    }
}
data:{
    "code": 0,
    "message": "",
    "data": true
}
在没有提供session_id，并且在Begin组件中指定了参数，成功：

data:{
    "code": 0,
    "message": "",
    "data": {
        "session_id": "eacb36a0bdff11ef97120242ac120006",
        "answer": "",
        "reference": [],
        "param": [
            {
                "key": "lang",
                "name": "Target Language",
                "optional": false,
                "type": "line",
                "value": "English"
            },
            {
                "key": "file",
                "name": "Files",
                "optional": false,
                "type": "file",
                "value": "How is the weather tomorrow?"
            },
            {
                "key": "hhyt",
                "name": "hhty",
                "optional": true,
                "type": "line"
            }
        ]
    }
}
data:
在开始组件中指定的参数成功：

data:{
    "code": 0,
    "message": "",
    "data": {
        "answer": "How",
        "reference": {},
        "id": "0379ac4c-b26b-4a44-8b77-99cebf313fdf",
        "session_id": "4399c7d0b86311efac5b0242ac120005"
    }
}
data:{
    "code": 0,
    "message": "",
    "data": {
        "answer": "How is",
        "reference": {},
        "id": "0379ac4c-b26b-4a44-8b77-99cebf313fdf",
        "session_id": "4399c7d0b86311efac5b0242ac120005"
    }
}
data:{
    "code": 0,
    "message": "",
    "data": {
        "answer": "How is the",
        "reference": {},
        "id": "0379ac4c-b26b-4a44-8b77-99cebf313fdf",
        "session_id": "4399c7d0b86311efac5b0242ac120005"
    }
}
data:{
    "code": 0,
    "message": "",
    "data": {
        "answer": "How is the weather",
        "reference": {},
        "id": "0379ac4c-b26b-4a44-8b77-99cebf313fdf",
        "session_id": "4399c7d0b86311efac5b0242ac120005"
    }
}
data:{
    "code": 0,
    "message": "",
    "data": {
        "answer": "How is the weather tomorrow",
        "reference": {},
        "id": "0379ac4c-b26b-4a44-8b77-99cebf313fdf",
        "session_id": "4399c7d0b86311efac5b0242ac120005"
    }
}
data:{
    "code": 0,
    "message": "",
    "data": {
        "answer": "How is the weather tomorrow?",
        "reference": {},
        "id": "0379ac4c-b26b-4a44-8b77-99cebf313fdf",
        "session_id": "4399c7d0b86311efac5b0242ac120005"
    }
}
data:{
    "code": 0,
    "message": "",
    "data": {
        "answer": "How is the weather tomorrow?",
        "reference": {},
        "id": "0379ac4c-b26b-4a44-8b77-99cebf313fdf",
        "session_id": "4399c7d0b86311efac5b0242ac120005"
    }
}
data:{
    "code": 0,
    "message": "",
    "data": true
}
失败：

{
    "code": 102,
    "message": "`question` is required."
}
列表代理会话

获得 /api/v1/agents/{agent_id}/sessions?page={page}&page_size={page_size}&orderby={orderby}&desc={desc}&id={session_id}&user_id={user_id}&dsl={dsl}

列出与指定代理关联的会话。

请求

方法：GET
URL：/api/v1/agents/{agent_id}/sessions?page={page}&page_size={page_size}&orderby={orderby}&desc={desc}&id={session_id}
标题：
'Authorization: Bearer <YOUR_API_KEY>'
请求示例

curl --request GET \
     --url http://{address}/api/v1/agents/{agent_id}/sessions?page={page}&page_size={page_size}&orderby={orderby}&desc={desc}&id={session_id}&user_id={user_id} \
     --header 'Authorization: Bearer <YOUR_API_KEY>'
请求参数

agent_id：（路径参数）
关联代理的ID。
page：（过滤参数），integer
指定将显示会话的页面。默认为1。
page_size：（过滤参数），integer
每个页面上的会话数量。默认为30。
orderby：（过滤参数），string
会话应该排序的字段。可用选项：
create_time（默认）
update_time
desc：（过滤参数），boolean
指示检索到的会话是否应按降序排序。默认为true。
id：（过滤参数），string
要检索的代理会话的ID。
user_id：（过滤参数），string
创建会话时传递的可选用户定义ID。
dsl：（过滤参数），boolean
指示是否在响应中包含会话的 dsl 字段。默认为true。
回应

成功：

{
    "code": 0,
    "data": [{
        "agent_id": "e9e2b9c2b2f911ef801d0242ac120006",
        "dsl": {
            "answer": [],
            "components": {
                "Answer:OrangeTermsBurn": {
                    "downstream": [],
                    "obj": {
                        "component_name": "Answer",
                        "params": {}
                    },
                    "upstream": []
                },
                "Generate:SocialYearsRemain": {
                    "downstream": [],
                    "obj": {
                        "component_name": "Generate",
                        "params": {
                            "cite": true,
                            "frequency_penalty": 0.7,
                            "llm_id": "gpt-4o___OpenAI-API@OpenAI-API-Compatible",
                            "message_history_window_size": 12,
                            "parameters": [],
                            "presence_penalty": 0.4,
                            "prompt": "Please summarize the following paragraph. Pay attention to the numbers and do not make things up. The paragraph is as follows:\n{input}\nThis is what you need to summarize.",
                            "temperature": 0.1,
                            "top_p": 0.3
                        }
                    },
                    "upstream": []
                },
                "begin": {
                    "downstream": [],
                    "obj": {
                        "component_name": "Begin",
                        "params": {}
                    },
                    "upstream": []
                }
            },
            "graph": {
                "edges": [],
                "nodes": [
                    {
                        "data": {
                            "label": "Begin",
                            "name": "begin"
                        },
                        "height": 44,
                        "id": "begin",
                        "position": {
                            "x": 50,
                            "y": 200
                        },
                        "sourcePosition": "left",
                        "targetPosition": "right",
                        "type": "beginNode",
                        "width": 200
                    },
                    {
                        "data": {
                            "form": {
                                "cite": true,
                                "frequencyPenaltyEnabled": true,
                                "frequency_penalty": 0.7,
                                "llm_id": "gpt-4o___OpenAI-API@OpenAI-API-Compatible",
                                "maxTokensEnabled": true,
                                "message_history_window_size": 12,
                                "parameters": [],
                                "presencePenaltyEnabled": true,
                                "presence_penalty": 0.4,
                                "prompt": "Please summarize the following paragraph. Pay attention to the numbers and do not make things up. The paragraph is as follows:\n{input}\nThis is what you need to summarize.",
                                "temperature": 0.1,
                                "temperatureEnabled": true,
                                "topPEnabled": true,
                                "top_p": 0.3
                            },
                            "label": "Generate",
                            "name": "Generate Answer_0"
                        },
                        "dragging": false,
                        "height": 105,
                        "id": "Generate:SocialYearsRemain",
                        "position": {
                            "x": 561.3457829707513,
                            "y": 178.7211182312641
                        },
                        "positionAbsolute": {
                            "x": 561.3457829707513,
                            "y": 178.7211182312641
                        },
                        "selected": true,
                        "sourcePosition": "right",
                        "targetPosition": "left",
                        "type": "generateNode",
                        "width": 200
                    },
                    {
                        "data": {
                            "form": {},
                            "label": "Answer",
                            "name": "Dialogue_0"
                        },
                        "height": 44,
                        "id": "Answer:OrangeTermsBurn",
                        "position": {
                            "x": 317.2368194777658,
                            "y": 218.30635555445093
                        },
                        "sourcePosition": "right",
                        "targetPosition": "left",
                        "type": "logicNode",
                        "width": 200
                    }
                ]
            },
            "history": [],
            "messages": [],
            "path": [],
            "reference": []
        },
        "id": "792dde22b2fa11ef97550242ac120006",
        "message": [
            {
                "content": "Hi! I'm your smart assistant. What can I do for you?",
                "role": "assistant"
            }
        ],
        "source": "agent",
        "user_id": ""
    }]
}
失败：

{
    "code": 102,
    "message": "You don't own the agent ccd2f856b12311ef94ca0242ac1200052."
}
删除代理的会话

删除 /api/v1/agents/{agent_id}/sessions

通过ID删除代理的会话。

请求

方法：删除
URL：/api/v1/agents/{agent_id}/sessions
标题：
'content-Type: application/json'
'Authorization: Bearer <YOUR_API_KEY>'
身体：
"ids"：list[string]
请求示例

curl --request DELETE \
     --url http://{address}/api/v1/agents/{agent_id}/sessions \
     --header 'Content-Type: application/json' \
     --header 'Authorization: Bearer <YOUR_API_KEY>' \
     --data '
     {
          "ids": ["test_1", "test_2"]
     }'
请求参数

agent_id：（路径参数）
关联代理的ID。
"ids"：（身体参数），list[string]
要删除的会话ID。如果未指定，与指定代理关联的所有会话都将被删除。
回应

成功：

{
    "code": 0
}
失败：

{
    "code": 102,
    "message": "The agent doesn't own the session cbd31e52f73911ef93b232903b842af6"
}
生成相关问题

发布 /v1/sessions/related_questions

从用户的原始查询中生成五到十个替代问题字符串，以检索更相关的搜索结果。

此操作需要Bearer Login Token，通常在24小时内过期。您可以在浏览器的请求标题中轻松找到它，如下所示：

图像

:::提示注：聊天模型根据指令自主决定生成的问题数量，通常在五到十个之间。:::

请求

方法：POST
URL：/v1/sessions/related_questions
标题：
'content-Type: application/json'
'Authorization: Bearer <YOUR_LOGIN_TOKEN>'
身体：
"question"：string
请求示例

curl --request POST \
     --url http://{address}/v1/sessions/related_questions \
     --header 'Content-Type: application/json' \
     --header 'Authorization: Bearer <YOUR_LOGIN_TOKEN>' \
     --data '
     {
          "question": "What are the key advantages of Neovim over Vim?"
     }'
请求参数

"question"：（正文参数），string原始用户问题。
回应

成功：

{
    "code": 0,
    "data": [
        "What makes Neovim superior to Vim in terms of features?",
        "How do the benefits of Neovim compare to those of Vim?",
        "What advantages does Neovim offer that are not present in Vim?",
        "In what ways does Neovim outperform Vim in functionality?",
        "What are the most significant improvements in Neovim compared to Vim?",
        "What unique advantages does Neovim bring to the table over Vim?",
        "How does the user experience in Neovim differ from Vim in terms of benefits?",
        "What are the top reasons to switch from Vim to Neovim?",
        "What features of Neovim are considered more advanced than those in Vim?"
    ],
    "message": "success"
}
失败：

{
    "code": 401,
    "data": null,
    "message": "<Unauthorized '401: Unauthorized'>"
}
代理管理

列表代理

获得 /api/v1/agents?page={page}&page_size={page_size}&orderby={orderby}&desc={desc}&name={agent_name}&id={agent_id}

列出代理。

请求

方法：GET
URL：/api/v1/agents?page={page}&page_size={page_size}&orderby={orderby}&desc={desc}&name={agent_name}&id={agent_id}
标题：
'Authorization: Bearer <YOUR_API_KEY>'
请求示例

curl --request GET \
     --url http://{address}/api/v1/agents?page={page}&page_size={page_size}&orderby={orderby}&desc={desc}&name={agent_name}&id={agent_id} \
     --header 'Authorization: Bearer <YOUR_API_KEY>'
请求参数

page：（过滤参数），integer
指定将显示代理的页面。默认为1。
page_size：（过滤参数），integer
每页上的代理数量。默认为30。
orderby：（过滤参数），string
对结果进行排序的属性。可用选项：
create_time（默认）
update_time
desc：（过滤参数），boolean
指示是否应按降序排序检索到的代理。默认为true。
id：（过滤参数），string
要检索的代理的ID。
name：（过滤参数），string
要检索的代理的名称。
回应

成功：

{
    "code": 0,
    "data": [
        {
            "avatar": null,
            "canvas_type": null,
            "create_date": "Thu, 05 Dec 2024 19:10:36 GMT",
            "create_time": 1733397036424,
            "description": null,
            "dsl": {
                "answer": [],
                "components": {
                    "begin": {
                        "downstream": [],
                        "obj": {
                            "component_name": "Begin",
                            "params": {}
                        },
                        "upstream": []
                    }
                },
                "graph": {
                    "edges": [],
                    "nodes": [
                        {
                            "data": {
                                "label": "Begin",
                                "name": "begin"
                            },
                            "height": 44,
                            "id": "begin",
                            "position": {
                                "x": 50,
                                "y": 200
                            },
                            "sourcePosition": "left",
                            "targetPosition": "right",
                            "type": "beginNode",
                            "width": 200
                        }
                    ]
                },
                "history": [],
                "messages": [],
                "path": [],
                "reference": []
            },
            "id": "8d9ca0e2b2f911ef9ca20242ac120006",
            "title": "123465",
            "update_date": "Thu, 05 Dec 2024 19:10:56 GMT",
            "update_time": 1733397056801,
            "user_id": "69736c5e723611efb51b0242ac120007"
        }
    ]
}
失败：

{
    "code": 102,
    "message": "The agent doesn't exist."
}
创建代理

发布 /api/v1/agents

创建一个代理。

请求

方法：POST
URL：/api/v1/agents
标题：
'Content-Type: application/json
'Authorization: Bearer <YOUR_API_KEY>'
身体：
"title"：string
"description"：string
"dsl"：object
请求示例

curl --request POST \
     --url http://{address}/api/v1/agents \
     --header 'Content-Type: application/json' \
     --header 'Authorization: Bearer <YOUR_API_KEY>' \
     --data '{
         "title": "Test Agent",
         "description": "A test agent",
         "dsl": {
           // ... Canvas DSL here ...
         }
     }'
请求参数

title：（正文参数），string，必填
经纪人的头衔。
description：（主体参数），string
代理的描述。默认为None。
dsl：（正文参数），object，必填
代理的画布DSL对象。
回应

成功：

{
    "code": 0,
    "data": true,
    "message": "success"
}
失败：

{
    "code": 102,
    "message": "Agent with title test already exists."
}
更新代理

放 /api/v1/agents/{agent_id}

按ID更新代理。

请求

方法：PUT
URL：/api/v1/agents/{agent_id}
标题：
'Content-Type: application/json
'Authorization: Bearer <YOUR_API_KEY>'
身体：
"title"：string
"description"：string
"dsl"：object
请求示例

curl --request PUT \
     --url http://{address}/api/v1/agents/58af890a2a8911f0a71a11b922ed82d6 \
     --header 'Content-Type: application/json' \
     --header 'Authorization: Bearer <YOUR_API_KEY>' \
     --data '{
         "title": "Test Agent",
         "description": "A test agent",
         "dsl": {
           // ... Canvas DSL here ...
         }
     }'
请求参数

agent_id：（路径参数），string
要更新的代理ID。
title：（主体参数），string
经纪人的头衔。
description：（主体参数），string
代理的描述。
dsl：（主体参数），object
代理的画布DSL对象。
仅指定您要在请求正文中更改的参数。如果参数不存在或None，则不会更新。

回应

成功：

{
    "code": 0,
    "data": true,
    "message": "success"
}
失败：

{
    "code": 103,
    "message": "Only owner of canvas authorized for this operation."
}
删除代理

删除 /api/v1/agents/{agent_id}

按身份删除代理。

请求

方法：删除
URL：/api/v1/agents/{agent_id}
标题：
'Content-Type: application/json
'Authorization: Bearer <YOUR_API_KEY>'
请求示例

curl --request DELETE \
     --url http://{address}/api/v1/agents/58af890a2a8911f0a71a11b922ed82d6 \
     --header 'Content-Type: application/json' \
     --header 'Authorization: Bearer <YOUR_API_KEY>' \
     --data '{}'
请求参数

agent_id：（路径参数），string
要删除的代理的ID。
回应

成功：

{
    "code": 0,
    "data": true,
    "message": "success"
}
失败：

{
    "code": 103,
    "message": "Only owner of canvas authorized for this operation."
}