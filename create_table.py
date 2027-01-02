import psycopg
from config.setting_env import get_settings

with psycopg.connect(str(get_settings().database_url)) as conn:
    conn.execute("""
        CREATE TABLE IF NOT EXISTS llm_usage (
            id BIGSERIAL PRIMARY KEY,
            created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
            model TEXT,
            input_tokens INT,
            output_tokens INT,
            cost_usd NUMERIC(14,8)
        )
    """)
print("Đã tạo bảng")