from flask import Flask, render_template, request, jsonify
import requests
import json
import uuid
import time

app = Flask(__name__)

url = "http://121.46.237.139:18691/"
url = "http://192.168.130.6:8691/"


def get_api_res(endpoint, **kwargs):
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

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/start_session", methods=["POST"])
def start_session():
    session_id = str(uuid.uuid4())
    scene_name = "get_premium"
    session_config = {
        "session_id": session_id,
        "scene_name": scene_name,
    }
    response_data = ""
    resp = get_api_res(endpoint="start", **session_config)
    for _, delta in resp:
        response_data += delta
    return jsonify({"session_id": session_id, "response": response_data})

@app.route("/send_query", methods=["POST"])
def send_query():
    data = request.json
    session_id = data["session_id"]
    user_query = data["query"]

    query = {
        "session_id": session_id,
        "query": user_query
    }
    t0 = time.time()
    response_data = ""#f"^^^^^^等待时间为{time.time() - t0}^^^^^^^\n"
    resp = get_api_res(endpoint="reply", **query)
    for if_end, delta in resp:
        response_data += delta
        # if if_end:
            # print(response_data)
            # response_data += "\n###流程结束###\n"
            # break
    return jsonify({"response": response_data})

if __name__ == "__main__":
    app.run(host="0.0.0.0",port=8627)
