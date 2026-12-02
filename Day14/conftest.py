import requests
import sys
import os
import pytest
# # sys.path.append(os.path.join(os.path.dirname(__file__), "..", "Day13"))
# day13_path = os.path.join(os.path.dirname(__file__), "..", "Day13")
# # 2. 把这个地址塞进 Python 的搜索范围里
# sys.path.append(day13_path)
from ai_bug_analyzer import analyze_bug_log

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item,call):
    # 这里的yield代表让Pytest继续执行原本的流程，拿回结果
    outcome = yield
    # 提取测试报告对象
    report = outcome.get_result()
    # 4. 核心逻辑：如果测试用例失败了（failed），并且是在调用阶段（call）失败的
    if report.when == "call" and report.failed:
        print(f"\n🚨 检测到用例 [{item.name}] 运行失败，正在自动呼叫 AI...")
        
        # 5. 提取报错日志（转成字符串）
        error_log = str(report.longrepr)
        
        # 6. 调用昨天的函数，让 AI 分析
        bug_report = analyze_bug_log(error_log)
        
        # 7. 自动把报告存成文件
        file_name = f"bug_report_{item.name}.md"
        with open(file_name, "w", encoding="utf-8") as f:
            f.write(bug_report)
            
        print(f"✅ AI 分析完毕，报告已保存为：{file_name}")