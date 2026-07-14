# AI造梦机寄语生成

收集用户基本信息，根据用户提供的基本信息生成10年之后的AI寄语（名人名言向）。

目前该服务部署于：http://113.31.111.86:18691

## 用户基本信息

支持用户基本信息扩展。

| 用户信息 | 可选项     |
| -------- | ---------- |
| 年龄     | /          |
| 职业     | /          |
| 性别     | 男性、女性 |
| 梦想     | /          |

## 大模型内核

本场景流程分为用户信息收集，寄语生成两个子流程，子流程可单独配置大模型内核。

| 方案         | 信息收集      | 寄语生成           | 说明                                                 |
| ------------ | ------------- | ------------------ | ---------------------------------------------------- |
| tourism_lite | Qwen-72B-Chat | Qwen-72B-Chat      | 通义千问Qwen-72B-Chat支持本地化部署、微调。          |
| tourism      | Qwen-72B-Chat | gpt-4-1106-preview | 调用GPT-4生成寄语将产生费用，当前场景￥0.02/条寄语。 |

## APIs

### 1. 获取所有场景名称

url: http://113.31.111.86:18691/get_scene_name

获取所有可用场景名称。

#### 请求

请求类型：GET

#### 返回值

返回当前所有可用场景名称列表。

### 2. 开始场景

url: http://113.31.111.86:18691/start

指定场景id与场景名称，开始一个场景对话流程。

#### 请求

请求类型：POST

请求输入：

| 参数名     | 参数值   | 说明           |
| ---------- | -------- | -------------- |
| session_id | 场景id   | 场景唯一标识id |
| scene_name | 场景名称 | 场景名称       |

#### 返回值

流式输出交互起始文本，获取方式见样例。

### 3.  获取回复

用户提交query，获取回复。

#### 请求

请求类型：POST

请求输入：

| 参数名     | 参数值    | 说明           |
| ---------- | --------- | -------------- |
| session_id | 场景id    | 场景唯一标识id |
| query      | 用户query |                |

#### 返回值

流式输出交互文本，获取方式见样例。

### 4. 结束场景

指定场景id，结束该对话场景。

#### 请求

请求类型：POST

请求输入：

| 参数名     | 参数值 | 说明           |
| ---------- | ------ | -------------- |
| session_id | 场景id | 场景唯一标识id |

#### 返回值

| 参数名  | 参数值   | 说明                |
| ------- | -------- | ------------------- |
| code    | 状态码   | 200: 成功 500: 异常 |
| message | 状态信息 | success: 成功       |

## 使用示例

调用上述API开始对话。

```python
import requests
import json
import time

url = "http://113.31.111.86:18691/"


def get_api_res(endpoint, **kwargs):
    """
    Get streaming response from corresponding APIs.
    :param endpoint: endpoint
    :param kwargs: payload
    :return:
    """
    headers = {
        "Content-Type": "application/json"
    }

    payload = json.dumps(kwargs)

    response = requests.request("POST", f"{url}{endpoint}", headers=headers, data=payload, stream=True)

    whole_text = ""
    for chunk in response.iter_lines(chunk_size=1024):
        chunk = chunk.decode("UTF-8")
        if chunk and "data: " in chunk and "data: [DONE]" not in chunk:
            delta = json.loads(chunk.replace("data: ", ""))["delta"]
            end_flag = json.loads(chunk.replace("data: ", ""))["if_end"]
            whole_text += delta
            yield end_flag, delta


def test(session_id, scene_name):
    """
    Dialogue interation via API calling.
    :param session_id: dialogue session id
    :param scene_name: dialogue scene name
    :return:
    """
    ## Start session
    print("Bot:")
    session_config = {
        "session_id": session_id,
        "scene_name": scene_name,
    }
    resp = get_api_res(endpoint="start", **session_config)
    for idx, i in enumerate(resp):
        print(i[1], end="", flush=True)

    ## Get responses
    print()
    while True:
        user_query = input("User:")
        query = {
            "session_id": session_id,
            "query": user_query
        }
        t0 = time.time()
        resp = get_api_res(endpoint="reply", **query)
        for idx, i in enumerate(resp):
            if idx == 0:
                print(f"^^^^^^等待时间为{time.time() - t0}^^^^^^^")
            print(i[1], end="", flush=True)
        if_end = i[0]

        print()
        if if_end:
            break
    print("###流程结束###")


if __name__ == "__main__":
    ## Determine session id & scene name for testing
    test_session_id = "031324005"
    test_scene_name = "tourism"

    test(session_id=test_session_id, scene_name=test_scene_name)

```

## 对话样例

收集用户基本信息，根据用户提供的基本信息生成10年之后的AI寄语（**名人名言向**)。

```text
Bot:
你好，我是时光机，能为你生成一段来自未来的寄语。在开始之前，我能收集一些你的基本信息吗？比如你的年龄、职业、性别和梦想。
User:可以 我29岁
^^^^^^等待时间为2.259636640548706^^^^^^^
很高兴你能提供你的年龄，你的职业是什么呢？
User:算法工程师
^^^^^^等待时间为2.7117745876312256^^^^^^^
非常棒，你是一名算法工程师。请问你能告诉我你的性别是男性还是女性吗？
User:男性
^^^^^^等待时间为2.7412705421447754^^^^^^^
非常感谢你提供了你的年龄、职业和性别。你对未来有什么梦想或目标吗？例如，想在工作中取得什么样的成就，或者在生活中实现什么样的目标。
User:我想暴富
^^^^^^等待时间为2.4212517738342285^^^^^^^
Bot: 感谢你的分享，我记录了你的信息如下：年龄29岁，职业为算法工程师，性别是男性，你的梦想是想暴富。请确认这些信息是否有误或需要补充的。
User:不需要了
^^^^^^等待时间为4.698211669921875^^^^^^^
承担未来的代码，铸就今日的财富。
###流程结束###
```

