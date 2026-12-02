import requests as rq
import os
import pytest
import json
from dotenv import load_dotenv
load_dotenv()
API_KEY=os.getenv("ZHIPU_API_KEY")

# @pytest.fixture
# def base_url():
#     return  "https://open.bigmodel.cn/api/paas/v4/chat/completions"

# def ai_translator_chinse(chinese_word):
def ai_translator_ChinesetoEnglish(zh_text):
    # url = base_url
    url = "https://open.bigmodel.cn/api/paas/v4/chat/completions"
    headers={
        "Content-Type":"application/json",
        "Authorization":f"Bearer {API_KEY}"
    }
    prompt = """
            你是一个资深的翻译官，拥有10年的翻译经历，
            请翻译我提供的中文文档，输出一份专业的TXT文本格式的文件
            文本内容必须包括以下内容：
            ### 原文内容
            ### 翻译内容
            ### 中英文逐句对照内容
    """
    payload = {
        "model":"glm-4-flash",
        "messages":[
            {"role":"system","content":prompt},
            {"role":"user","content":f"\n翻译原文如下:{zh_text}"}
        ],
        "temperature":0.2
    }
    print("==== 准备发送给服务器的数据 ====")
    print(json.dumps(payload,ensure_ascii=False,indent=2))
    print("====== 正在调用AI翻译 ======")
    respons = rq.post(url,headers=headers,json=payload)

    if respons.status_code == 200:
        return respons.json()["choices"][0]["message"]["content"]
    else:
        return print(f"详细报错原因{respons.text}")
        return f"AI分析失败，状态码:{response.status_code}"
if __name__ == "__main__":
    # 模拟你从终端里复制下来的报错日志（这里我们把上面的错报截取一段）
    chines_log = """
    追梦不凡人生，造就伟大时代。大学讲师陈炎顺把报国之梦书写到工厂车间、
    书写在祖国大地上，带领团队相继在全国建立14条半导体显示生产线，推动京
    东方从一个濒临破产的电子管厂，成为全球半导体显示龙头企业，助力中国新
    型显示产业由“少屏”到“强屏”转变。河北塞罕坝林场的建设者们，坚定“绿水
    青山就是金山银山”的绿色发展之梦，艰苦奋斗，甘于奉献，栽种下一棵又一
    棵绿植，创造了荒原变林海的奇迹，是推进生态文明建设的一个生动范例。广
    西都安高中校长莫振高，将“让瑶乡儿女走向世界”作为自己的座右铭，任教三
    十余年跑遍每一位贫困生的家，点亮了数以万计贫困孩子的命运之路，用实际
    行动助力教育强国的梦想。追梦人之所以不凡，是因为他们将个人的梦想融入
    时代发展的蓝图，成就自我，也参与造就了伟大时代。
    """
    
    print(f"接收到的报错日志：\n{chines_log}")
    print("-" * 30)
    
    # 让 AI 分析
    tra_report = ai_translator_ChinesetoEnglish(chines_log)
    
    # 保存结果
    print(tra_report)
    with open("bug_report.md", "w", encoding="utf-8") as f:
        f.write(tra_report)
    print("\n✅ 已成功自动生成 Bug 报告：bug_report.md")