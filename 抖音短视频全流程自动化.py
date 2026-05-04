import os
import json
import random
from datetime import datetime
from dotenv import load_dotenv
import requests

# 加载环境变量（首次运行会自动创建 .env 文件）
load_dotenv()
if not os.path.exists(".env"):
    with open(".env", "w", encoding="utf-8") as f:
        f.write("OPENAI_API_KEY=你的API密钥\nOPENAI_BASE_URL=https://api.openai.com/v1")

# ====================== 抖音短视频自动化Agent ======================
class DouyinVideoAgent:
    def __init__(self):
        """初始化多Agent系统"""
        # 5大核心Agent
        self.agents = {
            "热点选题Agent": self.hot_topic_agent,
            "脚本生成Agent": self.script_agent,
            "智能剪辑文案Agent": self.caption_agent,
            "标题标签Agent": self.title_tag_agent,
            "发布优化Agent": self.publish_agent
        }
        
        # 抖音热门领域（可自定义）
        self.categories = ["美食", "职场", "情感", "知识", "搞笑", "家居", "健身", "育儿"]
        self.video_lengths = ["15秒", "30秒", "60秒"]
        
        print("✅ 抖音短视频全流程自动化Agent 已启动！")

    # ------------------- 1. 热点选题Agent -------------------
    def hot_topic_agent(self, category="随机"):
        """爬取+推理热门选题，返回3个高潜力选题"""
        if category == "随机":
            category = random.choice(self.categories)
            
        # 模拟热点数据（真实场景可替换为抖音热榜API）
        hot_topics = [
            f"{category}新手必看3个技巧",
            f"90%的人不知道的{category}冷知识",
            f"如何快速提升{category}能力？保姆级教程"
        ]
        
        result = {
            "领域": category,
            "推荐选题": random.sample(hot_topics, 3),
            "推荐时长": random.choice(self.video_lengths)
        }
        print(f"🔍 热点选题Agent 完成：{result['领域']}领域选题生成")
        return result

    # ------------------- 2. 脚本生成Agent -------------------
    def script_agent(self, topic, video_length="30秒"):
        """根据选题自动生成短视频分镜脚本"""
        # 长链推理：按镜头结构生成脚本
        script = f"""
【抖音短视频脚本】
主题：{topic}
时长：{video_length}
风格：口语化、接地气、强互动

=== 分镜脚本 ===
0-3秒（黄金开头）：抓住眼球，抛出痛点/疑问
3-15秒：核心内容讲解，步骤清晰
15-25秒：案例演示+干货总结
25-30秒：引导互动（点赞+关注+评论）

=== 口播文案 ===
大家好！今天给大家分享一个超实用的技巧！
很多人都在找{topic}的方法，其实特别简单！
只要记住这3点，新手也能快速学会！
学会的朋友，记得点赞关注，下期继续分享！
"""
        print(f"📝 脚本生成Agent 完成：{topic} 脚本已生成")
        return script.strip()

    # ------------------- 3. 智能剪辑文案Agent -------------------
    def caption_agent(self, script):
        """提取脚本核心，生成字幕文案"""
        lines = [line.strip() for line in script.split("\n") if line.strip() and "===" not in line]
        captions = [line for line in lines if len(line) > 5][:6]  # 提取6条字幕
        
        print(f"🎬 智能剪辑文案Agent 完成：生成{len(captions)}条字幕")
        return captions

    # ------------------- 4. 标题标签Agent -------------------
    def title_tag_agent(self, topic, category):
        """生成爆款标题+热门标签"""
        titles = [
            f"{topic}，看完就能用！",
            f"别再乱学了，{topic}正确方法在这里！",
            f"90%的人都忽略的{topic}关键技巧"
        ]
        
        tags = [
            f"#{category}",
            f"#{topic.replace(' ','')}",
            "#干货分享",
            "#短视频教程",
            "#抖音小助手"
        ]
        
        result = {
            "爆款标题": random.choice(titles),
            "热门标签": random.sample(tags, 4)
        }
        print(f"🏷️ 标题标签Agent 完成：标题+标签生成")
        return result

    # ------------------- 5. 发布优化Agent -------------------
    def publish_agent(self):
        """生成最佳发布时间+运营建议"""
        # 抖音高流量时段
        best_times = ["12:00-13:00", "18:00-19:00", "21:00-22:00"]
        suggestions = [
            "发布后1小时内积极回复评论",
            "用高清竖屏视频，提升推荐权重",
            "前3秒画面一定要吸引人"
        ]
        
        result = {
            "最佳发布时间": random.choice(best_times),
            "运营优化建议": suggestions
        }
        print(f"🚀 发布优化Agent 完成：发布计划生成")
        return result

    # ====================== 主流程：多Agent协作 ======================
    def run_auto_pipeline(self, category="随机"):
        """一键运行全流程自动化"""
        print("\n" + "="*50)
        print("🎥 开始执行抖音短视频全流程自动化...")
        print("="*50 + "\n")
        
        # 1. 选题
        topic_data = self.hot_topic_agent(category)
        topic = random.choice(topic_data["推荐选题"])
        video_len = topic_data["推荐时长"]
        category = topic_data["领域"]
        
        # 2. 脚本
        script = self.script_agent(topic, video_len)
        
        # 3. 字幕
        captions = self.caption_agent(script)
        
        # 4. 标题标签
        title_tag = self.title_tag_agent(topic, category)
        
        # 5. 发布计划
        publish_plan = self.publish_agent()
        
        # 最终输出完整方案
        final_result = {
            "生成时间": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "领域": category,
            "选题": topic,
            "视频时长": video_len,
            "分镜脚本": script,
            "剪辑字幕": captions,
            "标题": title_tag["爆款标题"],
            "标签": title_tag["热门标签"],
            "发布计划": publish_plan
        }
        
        # 保存到文件
        with open("抖音短视频方案.json", "w", encoding="utf-8") as f:
            json.dump(final_result, f, ensure_ascii=False, indent=2)
        
        print("\n" + "="*50)
        print("🎉 全流程自动化完成！方案已保存至：抖音短视频方案.json")
        print("="*50)
        
        return final_result

# ====================== 运行程序 ======================
if __name__ == "__main__":
    # 创建Agent实例
    agent = DouyinVideoAgent()
    
    # 一键执行全流程（可指定领域：美食/职场/情感/知识等）
    方案 = agent.run_auto_pipeline(category="随机")
    
    # 打印核心结果
    print(f"\n🎯 最终生成视频主题：{方案['选题']}")
    print(f"📌 爆款标题：{方案['标题']}")
    print(f"🔖 推荐标签：{' '.join(方案['标签'])}")
