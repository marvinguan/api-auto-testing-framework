import os
import yaml
from openai import OpenAI

# 从环境变量读取 API Key
API_KEY = os.environ.get("DEEPSEEK_API_KEY")

# 定义一份 Mock 测试数据（以防 AI 调用失败导致流水线挂掉）
MOCK_YAML_CASES = """
- title: 正向场景-Mock兜底数据
  method: POST
  path: /auth
  data:
    username: "admin"
    password: "password123"
  expected_status: 200
"""


def generate_test_cases_with_ai(api_doc: str):
    if not API_KEY:
        print("未检测到 API Key，使用本地 Mock 数据兜底。")
        return MOCK_YAML_CASES  # 原本是 return None，改为返回 Mock 数据

    # 初始化 DeepSeek 客户端
    client = OpenAI(
        api_key=API_KEY,
        base_url="https://api.deepseek.com"
    )

    prompt = f"""
    你是一个资深测试工程师。请根据以下接口文档，生成正向和异常场景的测试用例。
    请仅以 YAML 格式输出，不要包含任何其他多余文字。
    格式要求：包含 title, method, path, data, expected_status 字段。

    接口文档：{api_doc}
    """

    try:
        print("正在请求大模型生成用例...")
        response = client.chat.completions.create(
            model="deepseek-chat",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.3
        )
        return response.choices[0].message.content

    except Exception as e:  # 捕获所有 API 异常
        print(f"API 调用失败，错误原因: {e}")
        print("触发异常降级机制，自动回退使用本地 Mock 数据...")
        return MOCK_YAML_CASES


def save_to_yaml(yaml_content, filename="auth_cases.yaml"):
    if not yaml_content: return
    # 清理大模型可能返回的 ```yaml 标记
    yaml_content = yaml_content.replace("```yaml", "").replace("```", "").strip()

    filepath = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", filename)
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(yaml_content)
    print(f"AI 用例已成功保存至: {filepath}")


if __name__ == "__main__":
    doc = "接口: POST /auth。参数: username, password。成功返回 token。"
    result = generate_test_cases_with_ai(doc)
    save_to_yaml(result)
