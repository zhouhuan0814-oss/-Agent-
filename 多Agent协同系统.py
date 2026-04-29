import os
from crewai import Agent, Task, Crew, Process
from langchain_openai import ChatOpenAI

# 1. 环境配置：配置你的大模型API Key
# 这里以OpenAI格式为例，你也可以替换为其他兼容OpenAI接口的模型（如Gemini、Claude等）
os.environ["OPENAI_API_KEY"] = "your-api-key-here"

# 可选：如果使用自定义的大模型端点（如本地部署或特定的云端API）
# os.environ["OPENAI_API_BASE"] = "https://your-custom-endpoint.com/v1"

# 2. 定义 Agents (智能体角色)

# 角色A：市场与数据分析师
researcher = Agent(
    role='资深市场运营分析师',
    goal='分析当前行业的最新趋势，提取高价值、高转化潜力的运营线索',
    backstory='你是一位在互联网领域拥有10年经验的数据分析专家，擅长从海量信息中精准捕捉用户的痛点和当下的热门话题。',
    verbose=True,
    allow_delegation=False, # 分析师不需要将任务委派给别人
)

# 角色B：内容运营专家
content_creator = Agent(
    role='高级内容运营专家',
    goal='基于分析师提供的核心线索，撰写引人入胜的社交媒体运营文案',
    backstory='你是一位懂用户心理的“爆款制造机”，擅长将枯燥的数据和趋势转化为用户喜欢阅读的通俗故事，深谙传播学。',
    verbose=True,
    allow_delegation=False,
)

# 角色C：主编与合规审核员
chief_editor = Agent(
    role='运营主编兼合规审核员',
    goal='全面审核内容运营专家的文案，确保内容准确、无违规风险，并优化排版以最大化阅读率',
    backstory='你以严谨和高标准著称，拥有极强的品牌保护意识。任何运营文案在发布前都必须经过你的苛刻审查。',
    verbose=True,
    allow_delegation=True, # 主编如果觉得内容不合格，可以打回重写（委派回内容专家）
)

# 3. 定义 Tasks (具体任务)
# 设定本次系统需要执行的具体运营任务主题
operation_topic = "2026年AI技术在智能家居领域的最新应用"

task1 = Task(
    description=f'深入调查关于“{operation_topic}”的最新市场趋势。你需要找出目前最受消费者关注的3个痛点，以及对应的技术解决方案。',
    expected_output='一份包含3个核心市场痛点及其解决方案的简明分析报告，重点突出可以用于营销的“卖点”。',
    agent=researcher
)

task2 = Task(
    description=f'根据分析师提供的分析报告，撰写一篇针对微信公众号或知乎平台的运营软文。要求标题具有吸引力（Click-worthy但不是标题党），正文要有共鸣，并在结尾包含引导互动的Call-to-Action (CTA)。',
    expected_output='一篇不少于800字的完整社交媒体推文，包含引人入胜的标题、结构清晰的正文和互动结尾。',
    agent=content_creator
)

task3 = Task(
    description='审阅内容专家提交的草稿。检查是否有逻辑漏洞、错别字或可能引起公关危机的言论。如果没有问题，请进行最终的排版优化（添加适合的emoji和段落分隔）；如果有大问题，请指出并要求重写。',
    expected_output='最终可直接复制发布的Markdown格式排版文案，附带一段简短的审核评语。',
    agent=chief_editor
)

# 4. 组建 Crew (协同团队) 并执行
# 将Agents和Tasks组合在一起，形成一条流水线
operation_crew = Crew(
    agents=[researcher, content_creator, chief_editor],
    tasks=[task1, task2, task3],
    process=Process.sequential, # 顺序执行：Task 1 -> Task 2 -> Task 3
    verbose=True
)

# 5. 启动自动化系统
if __name__ == "__main__":
    print("🚀 正在启动多Agent协同运营自动化系统...")
    print("----------------------------------------")
    
    # 开始执行任务，并获取最终结果
    final_result = operation_crew.kickoff()
    
    print("\n========================================")
    print("🎉 自动化运营任务完成！最终输出结果如下：")
    print("========================================")
    print(final_result)