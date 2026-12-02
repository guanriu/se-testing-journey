import pytest
import requests
import sys
import os
import json
from dotenv import load_dotenv
class ZhipuClient:
    def __init__(self,base_url,api_key):
        self.base_url = base_url
        self.session = requests.Session()
        self.api_key=api_key
        self.session.headers.update({
            "Content-Type":"application/json",
            "Accept":"application/json",
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
            "Authorization":f"Bearer {self.api_key}"
            })
    def ask_ai(self,prompt,user_content):
        payload={
            "model":"glm-4-flash",
            "messages":[
                {"role":"system","content":prompt},
                {"role":"user","content":user_content}
            ]
        }
        user_contents=json.dumps(user_content)
        print(f"我们发送给机器的数据是{user_contents}")
        response = self.session.post(url=self.base_url,headers=self.session.headers,json=payload)
        return response
if __name__ == "__main__":
    load_dotenv()
    ai_key=os.getenv("ZHIPU_API_KEY")
    ask_ai_re = ZhipuClient("https://open.bigmodel.cn/api/paas/v4/chat/completions",api_key=ai_key)
    ask_ai_res = ask_ai_re.ask_ai(prompt="你是一个机器人",user_content="返回数字200和数字900给我")
    if ask_ai_res.status_code == 200 :
        ai_text = ask_ai_res.json()["choices"][0]["message"]["content"]
        with open("aiask_replay.md","w",encoding="utf-8") as f:
            f.write(ai_text)
        print("成功")
    else:
        print(f"❌ 呼叫失败！状态码: {ask_ai_res.status_code}")
        print(f"详细报错原因: {ask_ai_res.text}")


# @pytest.hookimpl(hookwrapper=True)
# def pytest_runtest_makereport(item,call):
#     print(f"\n--发现有人跑完了，当前的用例名字是：{item.name}")
#     outcome = yield
#     report = outcome.get_result()
#     print(f"【监听器报告】用例 {item.name} 跑完了，当前阶段是: {report.when}，状态是失败吗？ {report.failed}")
#     if report.when == "call" and report.failed:
#         if "critical" in item.name:
#             print(f"\n[命中目标]核心用例{item.name},真的挂了！我准备好呼叫AI了！")
#         else:
#             print(f"\n[忽略],普通用例{item.name}挂了，但我b不理他")      这里同样的这段代码放到conftest.py文件里了，虽然这段代码在这里没有用




#     set_data = """
#         我是客户，现在我只需要你返回结果200这个数字给我
# """
#     load_dotenv()
#     api_key=os.getenv("ZHIPU_API_KEY")
#     ask_ai_response = ZhipuClient(base_url="https://open.bigmodel.cn/api/paas/v4/chat/completions",api_key=api_key,set_data=set_data)
#     print(ask_ai_response)
#     with open("ask_ai_response.md","w",encoding="utf-8") as f:
#         f.write(ask_ai_response)
#         print("\n✅ 已成功自动生成 Bug 报告：ask_ai_response.md")
    # def get(self,path,psrsms=None):
    #     # 发送请求
    #     url = self.base_url+path
    #     respose = self.session.get(url,hesders=self.headers,params=psrsms,Timeout=10)
    #     return respose
    # def post(self,path,json=None,data=None):
    #     url =self.base_url+path
    #     respose = self.session.post(url,json=json,data=data,timeout=10)
    #     return respose
    # # 新增方法，用来查询用户详情封装的方法
    # def get_user_detile(self,user_id):
    #     # res = self.session.get(f"{self.url}",)
    #     return self.session.get(f"/users/{user_id}")