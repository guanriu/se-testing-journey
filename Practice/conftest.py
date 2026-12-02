import pytest
import requests
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item,call):
    print(f"\n--发现有人跑完了，当前的用例名字是：{item.name}")
    outcome = yield
    report = outcome.get_result()
    print(f"【监听器报告】用例 {item.name} 跑完了，当前阶段是: {report.when}，状态是失败吗？ {report.failed}")
    if report.when == "call" and report.failed:
        if "critical" in item.name:
            print(f"\n[命中目标]核心用例{item.name},真的挂了！我准备好呼叫AI了！")
        else:
            print(f"\n[忽略],普通用例{item.name}挂了，但我b不理他")

@pytest.fixture
def api_access():
    session = requests.Session()
    session.headers.update({
        "Content-Type":"application/json"
    })
    return session