# API Automation Testing Framework

![API Test CI](https://github.com/marvinguan/api-auto-testing-framework/actions/workflows/ci.yml/badge.svg)

## 📌 项目简介
基于 Python + Pytest + Requests 搭建的接口自动化测试框架。采用标准分层架构，集成高级日志收集、Allure 测试报告与 GitHub Actions 持续集成。

## 🛠️ 技术栈
- **测试框架**: Pytest
- **请求库**: Requests
- **报告**: Allure
- **CI/CD**: GitHub Actions
- **靶场环境**: Restful-Booker (Node.js 源码启动)

## 📂 框架设计亮点
1. **分层架构**: 划分为 `api` (接口封装)、`script` (测试用例)、`data` (数据驱动) 与 `util` (工具类)。
2. **高级日志系统**: 支持按日期切割，且在云端环境中会自动创建 log 目录。
3. **业务闭环**: 覆盖鉴权 Token 传递，实现创建、修改、删除的完整业务链路断言。
4. **CI/CD 质量门禁**: 代码 Push 自动触发流水线，自动拉起测试环境，用例失败即阻断流水线（门禁），并归档 Allure 报告。

## 🚀 如何本地运行
1. 启动本地环境: `git clone https://github.com/mwinteringham/restful-booker.git` (进入目录后 `npm install` & `npm start`)
2. 安装依赖: `pip install -r requirements.txt`
3. 运行测试: `pytest`
