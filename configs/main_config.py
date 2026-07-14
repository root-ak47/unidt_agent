LLM_ENGINE = "Doubao-pro-32k"
GPT_ENGINE = "gpt-4-1106-preview"
ENV = "prd"

ENV_CONFIG = {
    "meeting": {
        "port": 19066,
        "url_prefix": "service-test"
    },
    "gift": {
        "port": 19067,
        "url_prefix": "service-test"
    },
    "prd": {
        "port": 8000,
        "url_prefix": "service"
    }
}

PORT_NUM = ENV_CONFIG[ENV]["port"]
URL_PREFIX = ENV_CONFIG[ENV]["url_prefix"]

REDIS_CONFIG = {
    "host": "redis.unidtai.com",
    "port": 56379,
    "password": "Kndi8Q_tg3a",
    "db": 10
}
