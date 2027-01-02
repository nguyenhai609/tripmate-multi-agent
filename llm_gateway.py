import logging
from functools import lru_cache

import psycopg
from langchain_core.callbacks import BaseCallbackHandler
from langchain_openai import ChatOpenAI

from config.setting_env import get_settings


class CostLogger(BaseCallbackHandler):
    """Sau mỗi lần gọi LLM thành công, ghi một dòng vào database của app."""

    def on_llm_end(self, response, **kwargs):
        try:
            message = response.generations[0][0].message
            headers = message.response_metadata.get("headers", {})
            usage = message.usage_metadata or {}
            with psycopg.connect(str(get_settings().database_url)) as conn:
                conn.execute(
                    "INSERT INTO llm_usage (model, input_tokens, output_tokens, cost_usd) "
                    "VALUES (%s, %s, %s, %s)",
                    (
                        message.response_metadata.get("model_name"),
                        usage.get("input_tokens"),
                        usage.get("output_tokens"),
                        headers.get("x-litellm-response-cost"),
                    ),
                )
        except Exception:
            # Lưu lỗi thì không được làm hỏng câu trả lời
            logging.exception("Không lưu được chi phí LLM")


@lru_cache
def get_llm(model: str | None = None) -> ChatOpenAI:
    settings = get_settings()
    return ChatOpenAI(
        model=model or settings.llm_gateway_model,
        api_key=settings.llm_gateway_api_key,
        base_url=settings.llm_gateway_base_url,
        temperature=settings.llm_temperature,
        timeout=settings.llm_timeout_seconds,
        max_retries=settings.llm_max_retries,
        include_response_headers=True,
        callbacks=[CostLogger()],
    )