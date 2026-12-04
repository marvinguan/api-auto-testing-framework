import pytest
import yaml
import allure
import os
from api.api_login import LoginApi

# 动态获取项目根目录，确保不管在哪个环境都能读到文件
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
YAML_PATH = os.path.join(BASE_DIR, "data", "auth_cases.yaml")


# 1. 封装读取 YAML 数据的工具
def load_yaml_data(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


@allure.feature("AI 辅助生成用例-数据驱动验证")
class TestAuthWithAI:

    # 2. 使用 parametrize 参数化，循环读取 YAML 里的每一条用例
    @pytest.mark.parametrize("case", load_yaml_data(YAML_PATH))
    def test_login_scenarios(self, case):
        with allure.step(f"测试场景: {case['title']}"):
            login_api = LoginApi()

            # 发送请求
            res = login_api.get_token(case["data"])

            # ⚠️ 注意：由于 Restful-Booker 靶场的特殊性，无论成功失败都返回 200
            # 所以这里我们统一断言 HTTP 状态码为 200
            assert res.status_code == 200, f"预期状态码 200，实际 {res.status_code}"

            # 3. 根据 AI 给出的预期（200 代表正向，400/401 代表异常）进行 Body 校验
            if case["expected_status"] == 200:
                # 正向用例：必须返回 token
                assert "token" in res.json(), "正向用例未获取到 token"
            else:
                # 异常用例：Restful-Booker 会返回 {"reason": "Bad credentials"}
                assert "reason" in res.json(), "异常用例未返回 reason 字段"