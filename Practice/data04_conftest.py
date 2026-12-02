import pytest
import os 
from dotenv import load_dotenv
from data03_ai_client import ZhipuClient
load_dotenv()
API_KEY=os.getenv("ZHIPU_API_KEY")
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item,call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        if "critical" in item.name:
            print(f"\n发现核心用例[{item.name}]崩溃！正在呼叫AI分析。。。")
            error_log=str(report.longrepr)
            client = ZhipuClient(
                base_url="https://open.bigmodel.cn/api/paas/v4/chat/completions", 
                api_key=API_KEY
            )
            prompt = "你是一个资深测试开发专家，请分析以下自动化测试报错日志，输出一份包含『Bug标题、严重程度、根因分析、修复建议』的 Markdown 报告。"
            
            # 4. 调用类的方法发请求（这就是用锤子砸玻璃）?why????
            bug_report = client.ask_ai(prompt=prompt, user_content=error_log)
            file_name = f"BugReport_{item.name}.md"
            with open(file_name,"w",encoding="utf-8") as f:
                f.write(bug_report)
            print(f"\n报告已保存为：{file_name}")


            
            
            
            
            
            
            # file_name = f"BugReport_{item.name}.md"
            # with open(file_name, "w", encoding="utf-8") as f:
            #     f.write(bug_report)
            # print(f"✅ 报告已保存为：{file_name}")