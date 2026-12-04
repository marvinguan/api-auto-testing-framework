import os
import yaml
from openai import OpenAI

# 从环境变量读取 API Key
API_KEY = os.environ.get("DEEPSEEK_API_KEY")


def generate_test_cases_with_ai(api_doc: str):
    if not API_KEY:
        print("⚠️ 未检测到 API Key，跳过 AI 生成。")
        return None

    # 初始化 DeepSeek 客户端 (通义千问等其他模型同理)
    client = OpenAI(
        api_key=API_KEY,
        base_url="https://api.deepseek.com"  # DeepSeek的接口地址
    )

    prompt = f"""
    你是一个资深测试工程师。请根据以下接口文档，生成正向和异常场景的测试用例。
    请仅以 YAML 格式输出，不要包含任何其他多余文字。
    格式要求：包含 title, method, path, data, expected_status 字段。

    接口文档：{api_doc}
    """

    print("正在请求大模型生成用例...")
    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.3  # 降低随机性
    )

    return response.choices[0].message.content


def save_to_yaml(yaml_content, filename="auth_cases.yaml"):
    if not yaml_content: return
    # 清理大模型可能返回的 ```yaml 标记
    yaml_content = yaml_content.replace("```yaml", "").replace("```", "").strip()

    filepath = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", filename)
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(yaml_content)
    print(f"✅ AI 用例已成功保存至: {filepath}")


if __name__ == "__main__":
    doc = "接口: POST /auth。参数: username, password。成功返回 token。"
    result = generate_test_cases_with_ai(doc)
    save_to_yaml(result)