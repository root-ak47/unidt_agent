# 富卫保费计算Agent

通过对话交互收集用户的基本信息与保险产品的有关信息，调用Get Premium Value (v2)接口获取毛保费和净保费等保费信息。

service url：

Test: http://121.46.237.139:18691

PRD: https://fwd-quotation-agent.unidtai.com/

## 更新日志

v1.0.0-demo20241226: 

- 支持用户基本信息收集；
- 支持两种保险产品信息收集：**自心安意外保障計劃**和**尊衛您醫療計劃**

fwd-quotation-agent:v1.0.0:

- 目前只要求支持尊衛您（寰譽版）醫療計劃：
- Remove question on currency as only HKD is allowed
- Remove HKlD question, default as yes
- 保险计划选项代码 change to 自付費
- Translate to traditional chinese
- Don't ask for confirmation, directly provide the premium quotation and ask if need to change any fields

## 用户基本信息

收集以下用户基本信息：

| 名称               | 参数名称       | 是否必需 | 描述                                  |
| ------------------ | -------------- | -------- | ------------------------------------- |
| 出生日期           | dateOfBirth    | 是       | 出生日期                              |
| 性别               | gender         | 是       | 性别（M 或 F）                        |
| 是否吸烟           | smoker         | 否       | 是否吸烟，默认为 `false`              |
| 是否使用香港身份证 | hasLocalIdCard | 是       | 客户是否使用香港身份证，默认为 `true` |

## 保险产品信息

根据目前已配置的两种保险产品：**自心安意外保障計劃**和**尊衛您醫療計劃**，支持的保险产品信息：

| 名称         | 参数名称            | 是否必需 | 描述                                           |
| ------------ | ------------------- | -------- | ---------------------------------------------- |
| 计划名字     | planName            | 是       | 产品的计划名必须提供，如"自心安意外保障計劃"   |
| 产品代码     | productId           | 否       | 产品ID，可根据计划代码反推                     |
| 计划代码     | planCode            | 否       | 计划代码，可根据计划名字反推                   |
| 选项代码     | optionCode          | 否       | 选项代码，不同的计划有不同的可选代码           |
| 保费         | premium             | 否       | 保费（根据产品可能为必填项）                   |
| 保额金额     | sumInsured          | 否       | 保额金额（根据产品可能为必填项）               |
| 名义金额     | notionalAmount      | 否       | 名义金额（根据产品可能为必填项）               |
| 计算依据     | calcBy              | 否       | 计算依据                                       |
| 保额货币     | currency            | 是       | 保额货币，默认无，可选值为 `HKD`, `USD`, `RMB` |
| 缴费频率     | paymentFrequency    | 是       | 缴费频率，默认无，可选年缴、月缴               |
| 收入支持福利 | supportAfterConfine | 否       | 是否选择每月收入支持福利，则为 `true`          |

根据目前已配置的两种保险产品不涉及到以下信息，**还未支持**的保险产品信息：

| 参数名称     | 是否必需 | 描述                                                         |
| ------------ | -------- | ------------------------------------------------------------ |
| classes      | 否       | 计划级别配置对象，`classes` 和 `optionCode` 互斥，如果两者都存在且不为空，则使用 `classes` 并忽略 `optionCode` |
| classlevel1  | 是       | 第一级别分类代码（需参照具体产品配置）                       |
| classlevel2  | 是       | 第二级别分类代码（需参照具体产品配置）                       |
| campaignCode | 否       | 活动代码，默认为空                                           |

## APIs

### 1. 获取所有场景名称

url: http://121.46.237.139:18691/get_scene_name

获取所有可用场景名称。

#### 请求

请求类型：GET

#### 返回值

返回当前所有可用场景名称列表。

### 2. 开始场景

url: http://121.46.237.139:18691/start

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

url = " http://121.46.237.139:18691/"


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
        print("Bot:")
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
    test_session_id = "122624000"
    ## Determine FWD get premium value scenario
    test_scene_name = "get_premium"

    test(session_id=test_session_id, scene_name=test_scene_name)

```

## 对话样例

通过对话交互收集用户的基本信息与保险产品的有关信息，调用Get Premium Value (v2)接口获取毛保费和净保费等保费信息，提供两种对话形式样例：

1. 通过较多轮次对话逐步补全信息，获得保费计算结果；
2. 通过较少轮次对话提供全面的信息，获得保费计算结果。

### 较多轮次对话样例(v1.0.0-demo)

```
Bot:
您好，我是香港保险公司富卫FWD的保费计算助手，您是否需要计算保费呢？我会收集您的基本信息与保险产品的有关信息来获取毛保费和净保费。 
User:需要
Bot:
好的，为了准确计算保费，我需要了解一些信息。请问您的出生日期是什么时候？您的性别是？是否使用HKID？您想选择的保险计划名是？该保险计划的选项代码是？保额货币类型是？缴费频率是？ 
User:我1994年10月15日出生 男性 有香港身份证 选择自心安意外保障計劃
Bot:
好的，接下来还需要您提供以下信息：这个保险计划的选项代码是多少？保额货币类型您想选择哪种（HKD、USD、RMB）？您的缴费频率是怎样的（ANNUAL、MONTHLY）？ 
User:选项代码是2 保额是100000港币 年缴
Bot:
好的，我已经了解了您提供的信息。您的出生日期是1994年10月15日，性别为男，有香港身份证，选择的保险计划是自心安意外保障計劃，选项代码是2，保额为100000港币，缴费频率为年缴。请问这些信息是否需要修改？ 
User:不需要修改了
Bot:
您好，以下是您的保费信息：
- 年龄：31 岁
- 保费货币：港币（HKD）
- 总保费金额：150 港元
- 总保费月数：12 个月
- 保费折扣金额：0 港元
- 保费折扣月数：12 个月
- 净保费金额：150 港元
- 净保费月数：12 个月
- 征费：0.15 港元
- 每月总保费：13.5 港元
- 每年总保费：150 港元
- 保额：100000 港元
- 名义金额：无
- 保费存款金额：无
- 警告信息：无 
###流程结束###
```

### 较少轮次对话样例(v1.0.0-demo)

```
Bot:
您好，我是香港保险公司富卫 FWD 的保费计算助手，您是否需要计算保费呢？我会收集您的基本信息与保险产品的有关信息来获取毛保费和净保费。 
User:1994年10月15 性别男性 有香港身份证 不吸烟 选择尊衛您醫療計劃 选项代码是HKD50000 货币类型是港币 月缴 需要每月收入支持福利
Bot:
我已经收到您提供的信息：1994年10月15日出生，男性，有香港身份证，不吸烟，选择尊衛您醫療計劃，选项代码HKD50000，货币类型港币，月缴，需要每月收入支持福利。请问这些信息是否需要修改？ 
User:不用修改
Bot:
您好，以下是您的保费信息：
- 年龄：31岁
- 保费货币：港币（HKD）
- 总保费金额（每月）：323.64 港币
- 总保费月份：1 个月
- 保费折扣金额：0 港币
- 保费折扣月份：1 个月
- 净保费金额：323.64 港币
- 净保费月份：1 个月
- 征费：0.32 港币
- 每月总保费：323.64 港币
- 每年总保费：3596.0 港币
- 保额：未提供
- 名义金额：未提供
- 保费存款金额：未提供
- 警告信息：无 
###流程结束###
```

### 最新对话样例（fwd-quotation-agent:v1.0.0）

```
Bot: 那請您選擇保障級別，可選「STA」或「SUP」；再選擇自付費等級，可選「0」、「16000」、「25000」、「50000」、「100000」、「250000」。
User: STA和SUP分别是什么意思
Bot: “「STA」代表標準保障級別，「SUP」代表高級保障級別。接下來，請您選擇保障級別，可選「STA」或「SUP」；再選擇自付費等級，可選「0」、「16000」、「25000」、「50000」、「100000」、「250000」。”
User: 我选高级保障 自付费等级我选五万的
Bot: 好的，您已選擇高級保障級別（SUP）和自付費等級 50000。接下來，請您告知您的出生日期（格式為：xxxx-xx-xx）以及您的性別（可選 M 或 F），還有您希望的繳費頻率（可選 ANNUAL 或 MONTHLY）。
User: 我1994年10月12日出生 男性 年缴
Bot: 1. 保費信息： - 年齡：31 歲 - 保費幣種：港幣（HKD） - 總保費金額：4207.0 港幣 - 總保費月份：12 個月 - 保費折扣金額：0 港幣 - 保費折扣月份：12 個月 - 淨保費金額：4207.0 港幣 - 淨保費月份：12 個月 - 徵費：4.21 港幣 - 每月總保費：378.63 港幣 - 每年總保費：4207.0 港幣 2. 用戶已提供信息： - 出生日期：1994 年 10 月 12 日 - 性別：男（M） - 保險計劃代碼：HVS8 - 保險計劃名：尊衛您（寰譽版）醫療計劃 - 保障級別：SUP - 自付費等級：50000 - 繳費頻率：每年（ANNUAL） 請您確認以上信息是否需要修改。
User: 我其实是个女的
Bot: 好的，您的信息修改如下： - 出生日期：1994 年 10 月 12 日 - 性別：女（F） - 保險計劃代碼：HVS8 - 保險計劃名：尊衛您（寰譽版）醫療計劃 - 保障級別：SUP - 自付費等級：50000 - 繳費頻率：每年（ANNUAL） 請您確認以上信息是否正確，是否需要進一步修改？
User: 不修改了
Bot: 1. 保费信息： - 年齡：31 歲 - 保費貨幣：港元（HKD） - 總保費金額：4207.0 港元 - 每年繳費月數：12 個月 - 保費折扣金額：0 港元 - 享有保費折扣的月數：12 個月 - 淨保費金額：4207.0 港元 - 每月淨保費：378.63 港元 - 每年淨保費：4207.0 港元 - 徵費：4.21 港元 2. 用户已提供信息： - 出生日期：1994 年 10 月 12 日 - 性別：女（F） - 保險計劃代碼：HVS8 - 保險計劃名：尊衛您（寰譽版）醫療計劃 - 保障級別：SUP - 自付費等級：50000 - 繳費頻率：每年（ANNUAL） 請您確認以上信息是否需要修改。
User: 出生日期改成1987年2月11日
Bot: 1. 保费信息： - 年齡：38 歲 - 保費貨幣：港幣（HKD） - 總保費金額：4516.0 港幣 - 保費繳納月份：12 個月 - 保費折扣金額：0 港幣 - 保費折扣月份：12 個月 - 淨保費金額：4516.0 港幣 - 徵費：4.52 港幣 - 每月總保費：406.44 港幣 - 每年總保費：4516.0 港幣 2. 用户已提供信息： - 出生日期：1987 年 2 月 11 日 - 性別：女 - 保險計劃代碼：HVS8 - 保險計劃名：尊衛您（寰譽版）醫療計劃 - 保障級別：SUP - 自付費等級：50000 - 繳費頻率：每年（ANNUAL） 請您確認以上信息是否需要修改？
User: 不修改了
Bot: 您好，您的保费信息已确认无需修改。本次保费计算服务到此结束，祝您生活愉快！期待您下次有保费计算需求时再来提问。
```

