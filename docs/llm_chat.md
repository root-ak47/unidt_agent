# 任务型对话设计

## 整体流程

## 组件

### NLU

#### 意图识别

```python
prompt = """
    当前对话主题为：会议室预定。
    提供以下几类意图名称与说明：
    greeting: 问好，包括你好等。
    inform: 提供当前对话主题所需的信息，包含会议室名字、参会人员、会议时间。
    chitchat: 闲聊，当前语句与讨论主题无关。
    请判断以下语句属于哪类意图，仅返回意图名称，不要返回其他内容：
    今天天气真不错！
    """
```

#### 实体抽取

```python
prompt = """
    请识别以下语句中的实体，包括会议室名称(meeting_room)，参会人员(meeting_people)，会议时间(meeting_time)
    请按照以下json形式返回，如：{"meeting_room": "xxx", "meeting_people": ["AA", "BB", "CCC"], "meeting_time": "xxxx年xx月xx日xx时xx分"}，不要返回其他内容。
    明天9点数学之家会议室，参会人员有夏天，赵爽，蔡华。
    """
```

#### 槽位信息收集

询问槽位

```python
prompt = """
    你是一个信息收集助手，需要收集以下信息：包括会议室名称，参会人员，会议时间。
    目前已收集到的信息：会议室名称。
    请根据还未收集到的信息进行提问以补全所有信息。
    """
```

更新槽位同时询问槽位

```python
prompt = """
    你是一个信息收集助手，需要收集以下信息：包括会议室名称(meeting_room)，参会人员(meeting_people)，会议时间(meeting_time)。
    已收集信息按照以下json形式存储：{"meeting_room": "xxx", "meeting_people": ["AA", "BB", "CCC"], "meeting_time": "xxxx年xx月xx日xx时xx分"}
	当前的信息如下：
    请从以下语句中提取相关信息更新已收集信息，并根据还未收集到的信息进行提问以补全所有信息，同时返回已收集信息：
    杭州玻璃房会议室，时间是明天下午。
	"""
```

### DST

## TODOs

1. 赵爽：DST + 流程

2. 夏天：i. 话术配置

   ​			a. 输入：query + 候选信息 返回意图+实体

   ​			b. 输入：已识别到的实体 返回response


​					tracker + entity -> response

### 020124

flowtype: intent & slotfull

1. 按照flow配置intent
2. parser参数确定 通用化 不依赖json
3. response生成，变量配置在json中

