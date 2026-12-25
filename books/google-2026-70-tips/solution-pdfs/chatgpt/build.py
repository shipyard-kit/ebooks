from pathlib import Path
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build 2026年度 ChatGPT AI 实用技巧 图文并茂解决方案 PDF."""
import html, json, os, re, subprocess, sys
from pypdf import PdfReader

BASE = str(Path(__file__).resolve().parent)
PANO = str(Path(__file__).resolve().parent.parent.parent / "panoramas/2026年度-ChatGPT-AI实用技巧全景图.png")
OUT = str(Path(__file__).resolve().parent.parent / "2026年度-ChatGPT-AI实用技巧-图文解决方案.pdf")
HTML = os.path.join(BASE, "book.html")
E = html.escape

# ---------------------------------------------------------------- content
# 全部内容取自《GPT / Codex 与 DeepSeek / DSH 8 大场景实操补充手册》中的 GPT / Codex 部分，
# 以及 ChatGPT 全景图上的条目名称与高频组合工作流；步骤与边界只是对源稿原句的结构化整理。

SCENES = [
 dict(no="01", title="办公协作与文档效率", short="办公协作", ref="对应 Google 1–9",
  div="邮件、会议纪要和表格如果已经在 Gmail、Meet、Sheets 里，继续用 Google 最省事。要把笔记收成简历、方案或对外文档，用 GPT。要把一个文件夹里的多份材料批量改成统一格式，并留下可复查的文件，交给 DSH。",
  flow=[("n","项目归集材料","职位、旧简历、成果笔记"),("n","对话内直接成稿","纪要、文档、表格"),("n","Codex 本地合并","Markdown / CSV，不动原件"),("g","人工确认","核对数字与矛盾项"),("o","输出成品","要点、纪要、summary.md")],
  cards=[
   dict(name="ChatGPT 项目归档", tag="Projects",
    use="ChatGPT 的项目适合放求职、方案或周报这类会反复打开的材料。把目标职位、旧简历和几条成果笔记放进同一个项目，并写清语气和篇幅，后续修改就不用每次重贴背景。",
    steps=["新建或打开一个项目，放入目标职位描述、旧简历和成果笔记。","在项目说明里写清语气和篇幅。","让它根据项目里的材料写简历要点，并列出还缺、需要你补充的事实。","人工核对数字：笔记里没有的数字不应出现在要点里。"],
    prompt="请根据项目里的原始成果笔记和目标职位描述，写四条简历要点。每条以具体动作开头，能量化的结果写上数字；笔记里没有的数字不要补。语气清楚，方便招聘筛选系统阅读。最后列出你认为还缺、需要我补充的事实。",
    bound="笔记里没有的数字不要补。它列出的「还缺的事实」由你补充，不要让它自行推断经历或成果。"),
   dict(name="对话内直接成稿", tag="同一对话",
    use="2026 年 12 月起，ChatGPT 把原先分开的对话和办事能力合到同一段对话里。复杂任务可以把推理调高，并要求它产出幻灯片、文档或表格。适合把会议记录收成一页纪要，或把提纲扩成对外说明。较早的 Canvas 侧栏已不再是当前模型的默认写法，直接在对话里要求「给出可继续编辑的正文」即可。",
    steps=["在同一段对话里贴入会议记录或提纲。","复杂任务可以把推理调高，并说明要产出的是纪要、文档、幻灯片还是表格。","直接要求「给出可继续编辑的正文」，不必依赖较早的 Canvas 侧栏。","检查决定与待办：没有提到负责人或日期的，应标成「待确认」。","跟进邮件只作为草稿，发送前由你确认。"],
    prompt="把下面的会议记录整理成一页纪要：先写三个决定，再写待办（负责人、事项、截止时间）。没有提到负责人或日期的，标成「待确认」，不要猜测。最后用五句话写一封跟进邮件草稿。",
    bound="没有提到负责人或日期的不要猜测。跟进邮件是草稿，不由助手直接发送。"),
   dict(name="Codex 处理本地表格", tag="CLI 本地",
    use="如果材料已经是 Markdown、CSV 或导出的表格，Codex CLI 可以在你指定的目录里读取、合并和改写，并给出差异。适合周报汇总、字段对齐，而不是替代 Sheets 里的协作编辑。",
    steps=["在放有材料的目录中启动 Codex CLI。","要求读取当前目录中的多份周报，合并成一份 Markdown。","按「完成、进行中、风险」分组，保留原文里的数字和日期。","要求不改原始文件，把结果写到 summary.md，并说明哪些条目互相矛盾。","人工查看差异和矛盾说明后再采用。"],
    prompt="读取当前目录中的三份周报，合并成一份 Markdown。按「完成、进行中、风险」分组，保留原文里的数字和日期。不要改原始文件，把结果写到 summary.md，并说明哪些条目互相矛盾。",
    bound="不改原始文件。它不替代 Sheets 里的协作编辑；互相矛盾的条目由人决定采用哪一个。"),
  ]),
 dict(no="02", title="个人助手、语音与多步代办", short="助手代办", ref="对应 Google 10–19",
  div="一天的邮件和日程概要、手机上的语音整理，如果入口已经是 Gemini Live 或 Pixel，不必为了换工具而换。需要把一件事拆成多步、并在网页或电脑上推进时，用 ChatGPT 的办事能力或 Codex。需要按固定时间重复执行、并且结果落在本地文件里时，用 DSH 的定时提醒。Pixel 主屏幕小组件、陌生来电筛选这类设备功能，另外两家没有同款，不要硬套。",
  flow=[("n","说清目标与约束","目标、约束、停下节点"),("n","内置浏览器查询整理","只根据页面可见信息"),("n","语音与实时画面","边说边看，收成清单"),("g","人工确认闸口","付款发送删除前停下"),("o","Codex 稍后继续","延续上下文，首次人工看")],
  cards=[
   dict(name="多步任务先定节点", tag="确认前停下",
    use="ChatGPT 可以在对话里使用内置浏览器，处理网页上的查询和整理。涉及付款、发送、删除时，应明确要求它停下来等你确认。它适合代查、代拟，不适合在你看不见的情况下替你提交。",
    steps=["把多步任务说成目标、约束和必须停下来确认的节点。","让它用内置浏览器查询和整理公开页面，并整理成表格。","要求只根据页面上能看到的信息填写，信息冲突时两处都列出来。","明确写出：不要提交表单，不要登录，不要付款。","提交、登录或付款由你自己决定并完成。"],
    prompt="帮我比较三个公开的活动报名页，整理成表格：日期、地点、费用、是否还要额外材料。只根据页面上能看到的信息填写。不要提交表单，不要登录，不要付款。信息冲突时两处都列出来。",
    bound="付款、发送、删除前必须停下来等你确认。它适合代查、代拟，不适合在你看不见的情况下替你提交。",
    fixname="多步任务先定节点"),
   dict(name="语音与实时画面", tag="Voice / 画面",
    use="ChatGPT 的语音能力已支持边说边看实时画面，适合对着说明书、报错或桌面上的物品问下一步。问完后，再让它把口头结论收成文字清单，方便保存。",
    steps=["打开语音，把说明书、报错或桌面上的物品对准画面。","请它按步骤告诉你下一步该检查什么，每一步只做一件事。","看不清的文字让它直接说看不清，不要猜型号或错误代码。","问完后，让它把步骤写成可复制的清单保存。"],
    prompt="我把当前画面给你看。请按步骤告诉我下一步该检查什么。每一步只做一件事。看不清的文字直接说看不清，不要猜型号或错误代码。最后把步骤写成可复制的清单。",
    bound="看不清的文字不要猜型号或错误代码。口头结论以收成的文字清单为准，便于事后复查。"),
   dict(name="Codex 稍后继续", tag="定时延续",
    use="Codex 的自动化可以在之后醒来，继续一条已经有上下文的任务，适合「明天再核对一次差异」「每周整理一次待审事项」。第一次仍应人工看结果，确认它没有越权修改。",
    steps=["选定一条已有上下文的检查任务，例如核对 docs/ 里的待办是否都有负责人。","要求把它安排为之后再次执行，并写明只报告、不修改文件。","要求发现没有负责人的条目时列出来，等你决定。","第一次运行后人工看结果，确认它没有越权修改。"],
    prompt="请把这项检查安排为之后再次执行：核对 docs/ 里的待办是否都有负责人。只报告，不修改文件。如果发现没有负责人的条目，列出来等我决定。",
    bound="第一次仍应人工看结果，确认它没有越权修改。没有负责人的条目等你决定，不由它补写。"),
  ]),
 dict(no="03", title="学习、研究与语言练习", short="学习研究", ref="对应 Google 20–26",
  div="课堂录音、互动 3D 演示、搜索里的自测和翻译练习，Google 的 Notebook、Canvas 和 Translate 更贴这些入口。需要一份带出处、可以核对的长篇调研时，用 ChatGPT 的深度研究。需要把论文、讲义和笔记放在本地目录里反复对照、摘录和出题时，用 DSH。",
  flow=[("n","写清题目与范围","题目、读者、时间范围"),("n","深度研究","检索并给出带引用报告"),("g","人工核对引用","引用自己点开核对"),("n","讲义出题 / 语言练习","先做后看；固定纠错"),("o","可核对的学习材料","报告、练习题、对话练习")],
  cards=[
   dict(name="深度研究要出处", tag="Deep Research",
    use="在工具里选择深度研究，写清题目、读者、时间范围和报告要回答的问题。它可能会先追问，再花一段时间检索并给出带引用的报告。引用仍要自己点开核对，不能直接当结论。",
    steps=["在工具里选择深度研究。","写清题目、读者、时间范围和报告要回答的问题。","如果它先追问，补充必要信息后等待检索完成。","拿到带引用的报告后，自己点开引用核对，再决定是否采用其中的判断。"],
    prompt="我在为一次内部学习准备材料，主题是「小团队如何做代码评审」。请做一份深度研究：近两年公开资料里的常见做法、适用条件和局限。报告分成背景、做法对照、风险、可执行建议四部分。每条关键判断都附来源。不要把厂商宣传语写成效果数据。",
    bound="引用仍要自己点开核对，不能直接当结论。不要把厂商宣传语写成效果数据。"),
   dict(name="讲义变成能练的题", tag="先练后看",
    use="上传讲义或粘贴笔记，要求按难度出题，并单独给出答案和解析。先自己做，再看解析。",
    steps=["上传讲义或粘贴笔记。","要求按难度出题，并约定先只给题目。","自己作答后，再让它给答案、对应的讲义段落，以及错在哪里。","讲义之外的考点应单独标明「扩展」。"],
    prompt="根据这份讲义出 8 道题：3 道概念判断、3 道简答、2 道应用。先只给题目。我回答之后，再给答案、对应的讲义段落，以及我错在哪里。不要引入讲义之外的考点，除非单独标明「扩展」。",
    bound="不要引入讲义之外的考点，除非单独标明「扩展」。先自己做，再看解析。"),
   dict(name="语言练习固定纠错", tag="固定规则",
    use="让 GPT 当你的对话伙伴，并规定只纠正你指定的错误类型，避免每次反馈标准都不一样。",
    steps=["设定练习场景和它扮演的角色，例如用英语练习点餐、它扮演店员。","规定每次只问一个问题。","规定每句之后先用正确、自然的说法复述，再指出最多两处问题：一处语法，一处用词。","不要让它一次改完整段，也不要改你没说错的地方。"],
    prompt="我们用英语练习点餐。你扮演店员，每次只问一个问题。我每说完一句，你先用正确、自然的说法复述，再指出最多两处问题：一处语法，一处用词。不要一次改完整段，也不要改我没说错的地方。",
    bound="只纠正你指定的错误类型，避免每次反馈标准都不一样。"),
  ]),
 dict(no="04", title="编程、应用构建与本地开源模型", short="编程开发", ref="对应 Google 27–33",
  div="已经在用 Antigravity、AI Studio 或本机 Gemma 的，可以继续用 Google 这条开发路径。要在仓库里改代码、跑测试、看差异，或把评审意见收回来改，优先 Codex CLI、Codex 应用或云端任务。要把智能体运行时留在自己这边，按插件扩展，并在 DeepSeek 与其他兼容接口之间切换，用 DSH。这一部分是两边差异最大的地方，下面写得更具体。",
  flow=[("n","AGENTS.md 约定","测试命令、禁改目录"),("n","CLI 本地小步修改","看工作树差异，最小修改"),("n","云端任务异步推进","较大重构，回来审阅"),("g","人工审批闸口","按策略确认；合并前看差异"),("o","差异摘要与测试结果","不提交推送，交人定")],
  cards=[
   dict(name="用 AGENTS.md 固定约定", tag="仓库约定",
    use="Codex 开始工作前会读取 AGENTS.md。全局约定放在 Codex 主目录，项目约定放在仓库里，离当前目录更近的说明优先。把测试命令、禁止改动的目录和提交前要做的检查写清楚，比在每次对话里重复更稳。",
    steps=["把测试命令、禁止改动的目录和提交前要做的检查写进 AGENTS.md。","全局约定放在 Codex 主目录，项目约定放在仓库里；离当前目录更近的说明优先。","开工时先让它阅读 AGENTS.md，并总结它将遵守的约定。","限定只修改你指出的函数，补上对应测试，运行项目已有的测试命令，不新增依赖。","完成后查看差异摘要，以及测试是否通过。"],
    prompt="先阅读仓库中的 AGENTS.md，再总结你将遵守的约定。然后只修改我指出的函数，补上对应测试，并运行项目已有的测试命令。不要新增依赖。完成后给出差异摘要，以及测试是否通过。",
    bound="只修改你指出的函数，不要新增依赖。差异摘要和测试结果由人复核。"),
   dict(name="CLI 小步改，云端接着做", tag="CLI / 云端",
    use="本地用 Codex CLI 看当前工作树的差异；需要审批的命令按仓库策略确认。较大的重构可以交给云端任务，回来再审阅结果和拉取请求。Codex 应用还可以看多个文件和终端、处理评审评论。无论哪一种，合并前都由人看差异。",
    steps=["本地小步修改：在当前分支修复失败的测试，先让它说明失败原因，再做最小修改。","运行相关测试；要求不要提交、不要推送。","如果需要改测试本身才能通过，要求它先停下来说明原因。","较大的重构交给云端任务，回来再审阅结果和拉取请求。","无论哪一种，合并前都由人看差异。"],
    prompt="在当前分支修复这个失败的测试。先说明失败原因，再做最小修改。运行相关测试。不要提交，不要推送。如果需要改测试本身才能通过，先停下来说明原因。",
    bound="需要审批的命令按仓库策略确认。不要提交，不要推送；合并前都由人看差异。"),
   dict(name="MCP 与插件补上下文", tag="先分权限",
    use="Codex 可以连接 MCP 服务器和插件，用来读取文档、议题或设计稿。接入前先列出哪些操作只读取、哪些会写入，并避免把密钥写进提示词。",
    steps=["接入前先列出 MCP 服务器或插件的哪些操作只读取、哪些会写入。","确认提示词里没有密钥。","要求只使用只读方式查看相关文档和议题。","让它整理成实现清单：要改的文件、要补的测试、仍不确定的接口。","要求不要创建、关闭或评论任何议题。"],
    prompt="只使用只读方式查看相关文档和议题，整理成实现清单：要改的文件、要补的测试、仍不确定的接口。不要创建、关闭或评论任何议题。",
    bound="接入前先分清只读和会写入的操作；避免把密钥写进提示词。不要创建、关闭或评论任何议题。"),
  ]),
 dict(no="05", title="购物、理财、穿搭与居家生活", short="生活消费", ref="对应 Google 34–47",
  div="比价提醒、钱包和相册里的个人资料、数字衣橱和虚拟试穿，Google 的购物、Lens 和 Photos 更直接。按预算做取舍、把账单整理成表、比较几份商品说明，用 GPT 很合适。账单和导出的消费记录如果希望留在自己的文件夹里处理，用 DSH，并先去掉账号和卡号。不要把支付密码交给任何助手。",
  flow=[("n","给出预算与硬条件","预算上限、不能妥协的条件"),("n","候选方向","区分写明参数与推断"),("n","脱敏账单分类","去卡号账号后上传"),("g","人工确认","不下单；疑似重复人工核"),("o","可核对的表与方案","分类合计、搭配方案")],
  cards=[
   dict(name="先给预算和不能妥协的条件", tag="先定条件",
    use="适合礼物、家电和日用品。要求它区分「页面上写明的参数」和「它的推断」。",
    steps=["写明预算上限、送给谁，以及不能妥协的条件。","要求给方向，而不是具体下单链接。","每个方向要求写：为什么合适、可能不合适的原因、需要你再确认的一点。","要求区分「页面上写明的参数」和「它的推断」。","是否购买由你决定。"],
    prompt="预算不超过 300 元，送给一位喜欢喝茶、但不喝浓茶的同事。请给 5 个方向，而不是具体下单链接。每个方向写：为什么合适、可能不合适的原因、需要我再确认的一点。不要假设对方的品牌偏好。",
    bound="不要假设对方的品牌偏好。它给的是方向，不是下单；不要把支付密码交给任何助手。"),
   dict(name="消费记录整理成分类表", tag="可核对",
    use="上传已脱敏的账单导出，要求按类别汇总，并标出重复扣款和看不懂的商户名。",
    steps=["先把账单导出里的卡号和账号去掉，再上传。","要求按餐饮、交通、订阅、购物、其他分类，计算各类合计。","要求找出同一商户、相近金额、日期接近的疑似重复项。","要求不修改原始金额，无法判断的商户单独列出。","疑似重复项和无法判断的商户由人工核对。"],
    prompt="这是一份已去掉卡号和账号的消费记录。请按餐饮、交通、订阅、购物、其他分类，计算各类合计。找出同一商户、相近金额、日期接近的疑似重复项。不要修改原始金额。无法判断的商户单独列出。",
    bound="只上传已脱敏的记录。不要修改原始金额；疑似重复只是「疑似」，需要人工核对。"),
   dict(name="穿搭布置用文字方案", tag="示意方案",
    use="ChatGPT 可以生成和修改图片，也支持用草图或在图上标注来说明想改哪里。它可以给搭配建议和效果示意，但不能代替真实试穿，也不能保证尺码合适。",
    steps=["描述你已有的衣服或房间情况。","要求给出文字搭配方案，并说明颜色如何呼应、适合什么场合。","如果要配示意图，要求标明这是示意，不是试穿结果。","要求不要建议你必须新买某件商品。"],
    prompt="根据我描述的三件已有衣服，给出两套日常搭配。每套说明颜色如何呼应、适合什么场合。如果要配示意图，请标明这是示意，不是试穿结果。不要建议我必须新买某件商品。",
    bound="不能代替真实试穿，也不能保证尺码合适。示意图只是示意。"),
  ]),
 dict(no="06", title="旅行规划、导航与出行", short="旅行出行", ref="对应 Google 48–55",
  div="机票价格跟踪、地图上的地点列表、驾车或步行时的逐步导航，继续用 Google Flights、Maps 和 Ask Maps。把零散想法收成按天排列的行程，用 GPT。把确认单、预算表和行程草稿放在本地文件夹里反复改，用 DSH。智能眼镜上的耳边翻译和导航，另外两家没有对应的穿戴设备能力。",
  flow=[("n","固定天数、预算和节奏","人数、预算、节奏上限"),("n","按天排行程","区分已确认与待决定"),("n","比较出行方式","耗时、费用、换乘、行李"),("g","出发前核对","未核实项标出发前核对"),("o","出发前核对清单","证件、交通、住宿、物品")],
  cards=[
   dict(name="先固定条件再排行程", tag="按天输出",
    use="要求按天输出，并区分已确认的预订和仍待决定的项目。",
    steps=["先写明天数、同行人数、总预算和节奏要求。","要求按天列出上午、下午、晚上，并单列交通和餐饮的预算上限。","要求区分已确认的预订和仍待决定的项目。","没有核实的开放时间和票价，要求标成「出发前核对」。"],
    prompt="四天三晚，两名成人，总预算固定。节奏不要太满，每天最多两个主要安排。请按天列出上午、下午、晚上，并单列交通和餐饮的预算上限。没有核实的开放时间和票价，标成「出发前核对」。不要编造具体价格。",
    bound="不要编造具体价格。标成「出发前核对」的开放时间和票价，出发前由你核实。"),
   dict(name="比较维度事先写死", tag="维度写死",
    use="时间、费用、换乘次数和是否适合带行李，比一句「哪个更好」更有用。",
    steps=["列出要比较的出行方式。","把比较维度写死：大致耗时、费用区间、换乘、行李是否方便。","费用如果不是你提供的，要求写「需查询」，不要填写具体票价。","最后让它用一段话说明各自更适合什么情况。"],
    prompt="比较高铁、飞机和长途汽车这三种方式。只比较：大致耗时、费用区间、换乘、行李是否方便。费用如果不是我提供的，就写「需查询」，不要填写具体票价。最后用一段话说明各自更适合什么情况。",
    bound="费用如果不是你提供的，就写「需查询」。写「需查询」的项目由你另行查询。"),
   dict(name="出发前核对清单", tag="出发前",
    use="把证件、预订确认、天气相关的衣物和需要提前预约的项目列出来。",
    steps=["把已排好的行程交给它。","要求生成出发前核对清单，分成证件与预订、交通、住宿、随身物品。","已经在行程里确认的项目打勾，其余留空。","要求不要添加行程里没有的城市。","留空的项目由你逐项确认。"],
    prompt="根据这份行程，生成出发前核对清单，分成证件与预订、交通、住宿、随身物品。已经在行程里确认的项目打勾，其余留空。不要添加行程里没有的城市。",
    bound="不要添加行程里没有的城市。留空的项目需要你自己确认后再打勾。"),
  ]),
 dict(no="07", title="照片、视频与图像创作", short="影像创作", ref="对应 Google 56–61",
  div="相册里的视频重混、按节拍成片、年度回顾，以及只改画面局部，Google Photos 和 Nano Banana 是原文对应的入口。要生成或按说明修改一张图，ChatGPT Images 和 Codex 里的图像能力可以直接用。要把一批图片按文件名、尺寸和说明文字整理进项目目录，用 DSH；真正的剪辑和修图，仍交给专门的图像或视频工具，DSH 负责调度文件和记录步骤。",
  flow=[("n","写清主体、用途与禁忌","排除文字、标志、人物"),("n","生成图片","草图、模板、图上标注"),("g","一次只改一处","先说保留，再说要改"),("n","视频脚本与分镜写成表","画面、旁白、字幕、秒数"),("o","交给剪辑工具","图像与分镜表，剪辑另做")],
  cards=[
   dict(name="生成时写清边界", tag="Images 2.5",
    use="ChatGPT Images 2.5 可用于生成和多轮修改，并支持草图参考、模板，以及在图上直接标注修改位置。Codex 也可以在同一工作流里生成图像，用来做界面示意或概念图。",
    steps=["写清画面主体、用途和不能出现的内容。","说明画幅和风格，以及需要留白的位置。","可以用草图参考、模板，或在图上直接标注修改位置。","生成后检查是否出现了不该出现的文字、标志或人物。"],
    prompt="生成一张横版示意图，用于介绍「把笔记整理成清单」这个步骤。画面只要桌面、笔记本和三张卡片，不要出现文字、标志或真实人物。风格简洁，留出右侧空白。",
    bound="写清不能出现的内容。生成结果仍需人工检查是否符合用途。"),
   dict(name="修改时一次只改一处", tag="多轮修改",
    use="多轮编辑更容易保住原来的主体。先说明必须保留什么，再说明要改什么。",
    steps=["先说明必须保留什么，例如人物的姿势、衣服和背景。","再说明只改哪一处。","补充不要改变的细节，例如光线方向，以及不要添加文字。","每轮修改后对照原图，确认主体没有被改动，再进行下一处修改。"],
    prompt="保留人物的姿势、衣服和背景。只把画面左侧的杯子改成透明玻璃杯。不要改变光线方向，不要添加文字。",
    bound="一次只改一处。每轮都要确认要求保留的部分没有变化。"),
   dict(name="脚本分镜先写成表", tag="先写成表",
    use="GPT 适合写旁白、镜头顺序和字幕，不适合被说成已经完成了相册里的自动成片。",
    steps=["给出介绍内容、目标时长和镜头数量。","要求每个镜头写：画面、旁白、字幕、大约秒数。","要求旁白口语化。","把分镜表交给剪辑工具继续制作。"],
    prompt="把这段 30 秒的介绍写成 6 个镜头。每个镜头写：画面、旁白、字幕、大约秒数。旁白口语化。不要声称已经生成视频文件。",
    bound="不要声称已经生成视频文件。它产出的是脚本和分镜表，成片仍交给剪辑工具。"),
  ]),
 dict(no="08", title="家庭守护、反诈与账号安全", short="安全守护", ref="对应 Google 62–70",
  div="家长控制、通行密钥、广告来源说明、来电筛选和账户恢复联系人，应在对应的系统设置和账户页面里完成，不要让聊天助手代替你改安全设置。GPT 适合帮你读懂一条可疑短信、列出核对步骤，并提醒你不要点链接。DSH 适合在本地对日志和导出文件做脱敏、检查权限清单，并且默认只读。任何助手给出的「这是诈骗」或「这是安全的」，都只是辅助判断。",
  flow=[("n","先脱敏","去验证码、卡号、证件号"),("n","拆开可疑话术","催促、索码、转账、链接"),("n","授权清单分类","在用、未用、权限过大"),("g","人工确认","撤销与设置由你完成"),("o","官方渠道自行核实","用官方应用或官方电话")],
  cards=[
   dict(name="可疑短信先拆话术", tag="先脱敏",
    use="把短信内容贴进去之前，去掉验证码、卡号和身份证号。要求它指出催促、索要验证码、要求转账或下载不明应用等信号，并给出通过官方渠道自行核实的步骤。",
    steps=["贴出短信或来电内容前，去掉验证码、卡号和身份证号。","要求指出其中可疑的说法。","要求给出三条你可以自己完成的核实步骤，途径是你本来就在用的官方应用或官方电话，而不是短信里的链接。","要求不要让你回复验证码。","是否为诈骗由你结合官方渠道的核实结果判断。"],
    prompt="下面是一条已去掉验证码和个人号码的短信。请指出其中可疑的说法，例如催促、索要验证码、要求转账或点击链接。给出三条我可以自己完成的核实步骤，核实途径应是我本来就在用的官方应用或官方电话，而不是短信里的链接。不要让我回复验证码。",
    bound="先脱敏再贴出。不要点短信里的链接，不要回复验证码。助手的判断只是辅助判断。"),
   dict(name="权限检查做成清单", tag="不代操作",
    use="让它根据你导出的授权列表，标出长期不用、权限过大的第三方应用。撤销授权仍由你在账户页面完成。",
    steps=["导出第三方应用授权清单，并去掉邮箱地址。","要求按「仍在使用、长期未用、权限看起来过大」分类，每一项写一句为什么这样分。","要求不要建议关闭所有授权，也不要索要密码。","撤销授权由你在账户页面完成。"],
    prompt="这是一份第三方应用授权清单，已去掉邮箱地址。请按「仍在使用、长期未用、权限看起来过大」分类。对每一项写一句为什么这样分。不要建议我关闭所有授权，也不要索要密码。",
    bound="撤销授权仍由你在账户页面完成。不要向任何助手提供密码。"),
   dict(name="家庭规则写成约定", tag="设置里落实",
    use="屏幕时间、夜间停用和下载限制，最终仍在设备设置里由监护人设定。GPT 可以帮忙把规则写清楚。",
    steps=["列出想约定的内容：工作日时长、夜间停用时段、下载前要先询问。","要求语气平等，适合和孩子一起看，不要写成惩罚条款。","和家人一起看并确认约定。","在设备设置里由监护人落实屏幕时间、夜间停用和下载限制。"],
    prompt="帮我起草一份家庭屏幕使用约定，包括工作日时长、夜间停用时段、下载前要先询问。语气平等，适合和孩子一起看。不要写成惩罚条款。",
    bound="约定只是文字，最终仍在设备设置里由监护人设定。不要让聊天助手代替你改安全设置。"),
  ]),
]

COMBOS = [
 ("项目材料", "对话内成稿", "把目标职位、旧简历和成果笔记放进同一个项目，后续修改不用每次重贴背景；在同一段对话里直接成稿，不必每次重贴背景。"),
 ("AGENTS.md", "Codex CLI", "把测试命令、禁止改动的目录和提交前要做的检查写进仓库约定，再让 Codex CLI 做本地小步修改。"),
 ("语音画面", "文字清单", "对着说明书或报错边说边看，问完后把口头结论收成可复制的文字清单，方便保存。"),
 ("按天行程", "出发清单", "先固定天数、预算和节奏，按天排出行程，再据此生成出发前核对清单，已确认的项目打勾。"),
 ("深度研究", "核对引用", "带出处的报告拿到后，引用仍要自己点开核对，不能直接当结论。"),
 ("云端任务", "回来审阅", "较大的重构交给云端任务，回来再审阅结果和拉取请求；合并前都由人看差异。"),
 ("脱敏账单", "分类汇总", "上传已去掉卡号和账号的消费记录，按类别汇总并标出疑似重复项，不修改原始金额。"),
 ("可疑话术", "官方渠道核实", "先去掉验证码和个人号码，再拆开可疑说法，通过本来就在用的官方应用或官方电话自行核实。"),
]

# ---------------------------------------------------------------- svg helpers
FONT = "Noto Sans CJK SC, sans-serif"

def flow_svg(steps):
    n = len(steps)
    W, H = 1000, 156
    gap = 36
    nw = (W - 8 - gap * (n - 1)) / n
    nh = 112
    y = 20
    parts = [f'<svg class="flow" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img">',
             '<defs><marker id="ah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#c4473a"/></marker></defs>']
    for i, (kind, t, sub) in enumerate(steps):
        x = 4 + i * (nw + gap)
        cx = x + nw / 2
        if kind == "g":
            fill, stroke, tc, sc, sw = "#d9483b", "#d9483b", "#ffffff", "#fbe3df", 2
        elif kind == "o":
            fill, stroke, tc, sc, sw = "#1d1c1a", "#1d1c1a", "#ffffff", "#cfcac0", 2
        else:
            fill, stroke, tc, sc, sw = "#fffdf9", "#ddd6c8", "#1b1a18", "#7d776c", 1.6
        parts.append(f'<rect x="{x:.1f}" y="{y}" width="{nw:.1f}" height="{nh}" rx="14" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
        lab = {"g": "人工确认闸口", "o": "输出成品"}.get(kind, f"步骤 {i+1}")
        pill_fill = "#ffffff" if kind in ("g", "o") else "#f3e3df"
        pill_tc = "#c4473a"
        pw = 30 + len(lab) * 13
        parts.append(f'<rect x="{cx-pw/2:.1f}" y="{y+11}" width="{pw}" height="22" rx="11" fill="{pill_fill}"/>')
        parts.append(f'<text x="{cx:.1f}" y="{y+26.5}" text-anchor="middle" font-family="{FONT}" font-size="13" font-weight="800" fill="{pill_tc}">{lab}</text>')
        parts.append(f'<text x="{cx:.1f}" y="{y+66}" text-anchor="middle" font-family="{FONT}" font-size="20" font-weight="800" fill="{tc}">{E(t)}</text>')
        parts.append(f'<text x="{cx:.1f}" y="{y+93}" text-anchor="middle" font-family="{FONT}" font-size="13.5" fill="{sc}">{E(sub)}</text>')
        if i < n - 1:
            x1 = x + nw + 6
            x2 = x + nw + gap - 7
            parts.append(f'<line x1="{x1:.1f}" y1="{y+nh/2}" x2="{x2:.1f}" y2="{y+nh/2}" stroke="#c4473a" stroke-width="2.4" marker-end="url(#ah)"/>')
    parts.append("</svg>")
    return "".join(parts)

def arch_svg():
    W, H = 1000, 392
    p = [f'<svg class="arch" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img">',
         '<defs><marker id="aa" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#c4473a"/></marker></defs>']
    # columns
    cols = [
      (8, "#d9483b", "ChatGPT", "对话与成品：把材料收成可继续编辑的内容", [
        ("对话", "同一段对话里办事，直接给出可继续编辑的正文"),
        ("Projects", "同一件事的对话、文件和说明放在一起"),
        ("Canvas", "较早的侧栏写法；现在默认在对话里成稿"),
        ("Deep Research", "带引用的长篇调研，引用需自己点开核对"),
        ("Voice & Images", "边说边看实时画面；生成与多轮修改图片"),
      ]),
      (512, "#1d1c1a", "Codex", "仓库与延续：在目录和代码里小步推进", [
        ("Codex CLI", "本地小步修改，看当前工作树的差异"),
        ("Cloud 云端任务", "较大的重构离开电脑后继续，回来再审阅"),
        ("Automations", "之后醒来继续已有上下文的任务，首次人工看"),
        ("MCP 与插件", "补文档、议题、设计稿上下文，先分只读与写入"),
        ("Codex 应用", "看多文件与终端、处理评审评论"),
      ]),
    ]
    for x, color, title, sub, items in cols:
        w = 480
        p.append(f'<rect x="{x}" y="6" width="{w}" height="262" rx="16" fill="#fffdf9" stroke="#e3ddd0" stroke-width="1.6"/>')
        p.append(f'<rect x="{x}" y="6" width="{w}" height="44" rx="16" fill="{color}"/>')
        p.append(f'<rect x="{x}" y="32" width="{w}" height="18" fill="{color}"/>')
        p.append(f'<text x="{x+20}" y="35" font-family="{FONT}" font-size="24" font-weight="900" fill="#ffffff">{E(title)}</text>')
        p.append(f'<text x="{x+w-18}" y="34" text-anchor="end" font-family="{FONT}" font-size="14" fill="#f3e6e2" >{E(sub)}</text>')
        for j, (name, desc) in enumerate(items):
            yy = 58 + j * 41
            p.append(f'<rect x="{x+14}" y="{yy}" width="{w-28}" height="35" rx="8" fill="#f7f4ee" stroke="#ebe5d9"/>')
            p.append(f'<rect x="{x+24}" y="{yy+8}" width="6" height="19" rx="3" fill="{color}"/>')
            p.append(f'<text x="{x+40}" y="{yy+23.5}" font-family="{FONT}" font-size="17" font-weight="800" fill="#1b1a18">{E(name)}</text>')
            p.append(f'<text x="{x+w-26}" y="{yy+23}" text-anchor="end" font-family="{FONT}" font-size="13.5" fill="#6f6a60">{E(desc)}</text>')
    # arrows down to gate
    for cx in (248, 752):
        p.append(f'<line x1="{cx}" y1="270" x2="{cx}" y2="290" stroke="#c4473a" stroke-width="2.4" marker-end="url(#aa)"/>')
    p.append(f'<rect x="8" y="296" width="984" height="42" rx="12" fill="#d9483b"/>')
    p.append(f'<text x="500" y="323" text-anchor="middle" font-family="{FONT}" font-size="19" font-weight="800" fill="#ffffff">人工审批闸口 · 付款、发送、删除、提交、推送与合并之前停下来，由人确认</text>')
    p.append(f'<line x1="500" y1="340" x2="500" y2="354" stroke="#c4473a" stroke-width="2.4" marker-end="url(#aa)"/>')
    p.append(f'<rect x="8" y="360" width="984" height="30" rx="10" fill="#1d1c1a"/>')
    p.append(f'<text x="500" y="380.5" text-anchor="middle" font-family="{FONT}" font-size="16" font-weight="700" fill="#ffffff">可交付成品 · 文档、表格、幻灯片、图片、差异摘要与核对清单</text>')
    p.append("</svg>")
    return "".join(p)

# ---------------------------------------------------------------- html
CSS = r"""
* { box-sizing: border-box; margin: 0; padding: 0; }
html, body { font-family: "Noto Sans CJK SC", sans-serif; color: #1c1b19; }
@page { size: A4; margin: 16mm 13mm 15mm 13mm;
  @top-left { content: "2026年度 ChatGPT AI 实用技巧｜图文并茂解决方案"; font-family: "Noto Sans CJK SC"; font-size: 8pt; color: #9a9488; }
  @top-right { content: "覆盖 ChatGPT 与 Codex · 8 大场景 · 24 套方案"; font-family: "Noto Sans CJK SC"; font-size: 8pt; color: #9a9488; }
  @bottom-right { content: counter(page); font-family: "Noto Sans CJK SC"; font-size: 8.5pt; color: #8a8478; }
}
@page bleed { size: A4; margin: 0; @top-left { content: none; } @top-right { content: none; } @bottom-right { content: none; } }

.gridbg {
  background-color: #f6f4ef;
  background-image: linear-gradient(rgba(120,112,96,0.075) 1px, transparent 1px), linear-gradient(90deg, rgba(120,112,96,0.075) 1px, transparent 1px);
  background-size: 7mm 7mm;
}
.cover { page: bleed; position: relative; width: 210mm; height: 296.5mm; overflow: hidden; break-after: page; }
.cover .bar { height: 7mm; background: #d9483b; }
.cover .bar2 { height: 1.6mm; background: #1a1917; }
.cover .inner { padding: 22mm 18mm 0 18mm; }
.eyebrow { color: #c4473a; font-size: 12pt; font-weight: 700; letter-spacing: 0.5px; display: flex; align-items: center; gap: 8px; }
.eyebrow i { width: 9px; height: 9px; background: #c4473a; border-radius: 2px; display: inline-block; }
.cover h1 { margin-top: 7mm; font-size: 33pt; line-height: 1.22; font-weight: 900; letter-spacing: -0.5px; color: #161513; }
.cover h1 span { display: block; }
.cover .sub { margin-top: 7mm; padding-bottom: 6mm; border-bottom: 1.2px solid #d5cfc3; color: #6f6a60; font-size: 13.5pt; }
.pills { display: flex; gap: 10px; margin-top: 6mm; }
.pill { border: 1.4px solid #d9d3c6; background: rgba(255,255,255,0.6); border-radius: 999px; padding: 5px 16px; font-size: 11pt; font-weight: 700; color: #2a2824; }
.pill.red { background: #d9483b; border-color: #d9483b; color: #fff; }
.cover .scenes { margin-top: 10mm; display: grid; grid-template-columns: 1fr 1fr; gap: 3.5mm 5mm; }
.cover .sc { background: rgba(255,255,255,0.86); border: 1.2px solid #e6e2d8; border-radius: 12px; padding: 3mm 5mm; }
.cover .sc b { color: #d9483b; font-weight: 800; margin-right: 8px; font-size: 13pt; }
.cover .sc .t { font-size: 12.5pt; font-weight: 800; }
.cover .sc .d { margin-top: 1.5mm; font-size: 9.5pt; color: #7d776c; line-height: 1.55; }
.cover .sign { position: absolute; left: 18mm; bottom: 12mm; color: #5f5a52; font-size: 11pt; font-weight: 700; }
.cover .sign small { display: block; margin-top: 2mm; color: #9a9488; font-weight: 400; font-size: 8.6pt; max-width: 140mm; line-height: 1.5; }
.xwork { border: 1.4px solid #d5cfc3; border-radius: 7px; padding: 3px 12px; font-weight: 800; color: #3a3732; background: rgba(255,255,255,0.75); font-size: 11pt; }
.cover .xwork { position: absolute; right: 18mm; bottom: 13mm; }

.pano { page: bleed; position: relative; width: 210mm; height: 296.5mm; overflow: hidden; break-after: page; }
.pano .bar { height: 4mm; background: #d9483b; }
.pano .hd { padding: 7mm 14mm 0 14mm; display: flex; justify-content: space-between; align-items: baseline; }
.pano .hd .r { color: #8a8478; font-size: 9.5pt; }
.pano .frame { margin: 5mm auto 0 auto; width: 176mm; padding: 3mm; background: rgba(255,255,255,0.8); border: 1.2px solid #ddd6c8; border-radius: 10px; }
.pano img { display: block; width: 100%; height: auto; border-radius: 6px; }
.pano .cap { margin: 4mm 16mm 0 16mm; color: #7d776c; font-size: 9pt; line-height: 1.5; text-align: center; }
.pano .xwork { position: absolute; right: 14mm; bottom: 8mm; font-size: 9.5pt; }

.runhead { position: fixed; top: -10.5mm; left: 0; right: 0; display: none; justify-content: space-between; font-size: 8pt; color: #9a9488; border-bottom: 0.8px solid #ddd6c8; padding-bottom: 1.5mm; }
.runhead b { color: #c4473a; font-weight: 700; }

h2.sec { font-size: 19pt; font-weight: 900; color: #161513; margin-bottom: 2mm; }
.lead { font-size: 9.6pt; color: #4a463f; line-height: 1.65; margin-bottom: 3mm; }
.toc { margin-top: 2mm; display: grid; grid-template-columns: 1fr 1fr; gap: 0 8mm; align-items: start; }
.toc .row { display: flex; align-items: baseline; gap: 5px; padding: 0.8mm 0; border-bottom: 0.6px dotted #d5cfc3; font-size: 8.8pt; break-inside: avoid; }
.toc .row.ch { font-weight: 800; font-size: 9.8pt; padding-top: 1.8mm; }
.toc .row.ch .no { color: #d9483b; }
.toc .row.sub { padding-left: 5mm; color: #4a463f; font-size: 8.6pt; }
.toc .dots { flex: 1; }
.toc .pg { font-variant-numeric: tabular-nums; color: #1b1a18; font-weight: 700; min-width: 7mm; text-align: right; }
.toc .ref { color: #a39c90; font-weight: 400; font-size: 7.4pt; margin-left: 4px; white-space: nowrap; }
.archwrap { break-inside: avoid; }
h3.arch-title { margin-top: 4mm; font-size: 12.5pt; font-weight: 900; break-after: avoid; }
h3.arch-title b { color: #d9483b; margin-right: 6px; }
.arch-note { font-size: 8.8pt; color: #7d776c; margin: 1mm 0 2mm 0; }
svg.arch, svg.flow { display: block; width: 100%; height: auto; }

.chapter { break-before: auto; margin-top: 7mm; }
.chapter:first-of-type { margin-top: 0; }
.chhead { break-after: avoid; break-after: avoid; display: flex; align-items: flex-end; justify-content: space-between; border-bottom: 2px solid #1d1c1a; padding-bottom: 2mm; margin-bottom: 3mm; }
.chhead .l { display: flex; align-items: baseline; gap: 10px; }
.chhead .no { color: #d9483b; font-size: 26pt; font-weight: 900; line-height: 1; }
.chhead h2 { font-size: 19pt; font-weight: 900; }
.chhead .ref { color: #a39c90; font-size: 9.5pt; }
.divbox { break-after: avoid; break-after: avoid; background: #fbf8f2; border-left: 3px solid #d9483b; border-radius: 0 8px 8px 0; padding: 2.2mm 3.5mm; font-size: 9pt; line-height: 1.6; color: #3f3b35; margin-bottom: 3mm; }
.divbox b { color: #c4473a; }
.flowbox { break-after: avoid; break-inside: avoid; background: rgba(255,255,255,0.7); border: 1.2px solid #e6e2d8; border-radius: 12px; padding: 2.5mm 3mm 2mm 3mm; margin-bottom: 4mm; }
.flowbox .ft { display: flex; justify-content: space-between; font-size: 9pt; font-weight: 800; color: #3a3732; margin-bottom: 1mm; }
.flowbox .ft .lg { font-weight: 400; color: #8a8478; font-size: 8pt; }
.flowbox .ft .lg i { display: inline-block; width: 8px; height: 8px; border-radius: 2px; margin: 0 3px 0 8px; vertical-align: -1px; }

.card { break-inside: avoid; background: #ffffff; border: 1.2px solid #e6e2d8; border-radius: 12px; padding: 3.2mm 4mm 3.4mm 4mm; margin-bottom: 3.6mm; }
.card .hd { display: flex; align-items: center; justify-content: space-between; margin-bottom: 2mm; }
.card .hd .nm { display: flex; align-items: center; gap: 8px; font-size: 12.5pt; font-weight: 900; }
.card .hd .k { background: #1d1c1a; color: #fff; border-radius: 6px; font-size: 9pt; font-weight: 800; padding: 1px 7px; }
.card .hd .tag { color: #d9483b; font-size: 9.5pt; font-weight: 800; }
.fld { display: grid; grid-template-columns: 24mm 1fr; gap: 2.5mm; margin-top: 1.6mm; font-size: 9.2pt; line-height: 1.6; }
.fld .lb { font-weight: 800; color: #3a3732; font-size: 8.8pt; padding-top: 0.3mm; }
.fld .lb span { display: inline-block; border-bottom: 2px solid #e7c9c3; }
.fld ol { padding-left: 4.6mm; }
.fld li { margin: 0.2mm 0; }
.prompt { background: #f6f4ef; border: 1px solid #e3ddd0; border-radius: 8px; padding: 2mm 3mm; font-size: 8.9pt; line-height: 1.6; color: #2a2824; }
.prompt::before { content: "Prompt"; display: inline-block; font-size: 7.4pt; font-weight: 800; color: #fff; background: #c4473a; border-radius: 4px; padding: 0 5px; margin-right: 6px; vertical-align: 1px; letter-spacing: 0.3px; }
.bound { background: #fdf1ef; border: 1px solid #f1d2cc; border-radius: 8px; padding: 1.8mm 3mm; color: #5a2a24; }

.cmp { break-inside: avoid; margin: 1mm 0 4mm 0; }
.cmp h3 { font-size: 12pt; font-weight: 900; margin-bottom: 2mm; break-after: avoid; }
.cmp h3 b { color: #d9483b; margin-right: 6px; }
table { width: 100%; border-collapse: collapse; font-size: 8.6pt; line-height: 1.5; }
th { background: #1d1c1a; color: #fff; font-weight: 800; text-align: left; padding: 1.8mm 2.2mm; }
th.r { background: #d9483b; }
td { border: 0.8px solid #e3ddd0; padding: 1.6mm 2.2mm; vertical-align: top; background: #fff; }
td.k { font-weight: 800; background: #f7f4ee; white-space: nowrap; }

.combo { break-inside: avoid; }
#combo { break-before: page; }
.combo .item { display: grid; grid-template-columns: 8mm 1fr; gap: 2mm; background: #fff; border: 1.2px solid #e6e2d8; border-radius: 10px; padding: 2.4mm 3.5mm; margin-bottom: 2.4mm; break-inside: avoid; }
.combo .item .n { color: #d9483b; font-weight: 900; font-size: 11pt; }
.combo .item .f { font-size: 10.5pt; font-weight: 800; }
.combo .item .f .arr { color: #c4473a; margin: 0 6px; }
.combo .item .d { font-size: 9pt; color: #5f5a52; margin-top: 0.6mm; line-height: 1.55; }
.copy { margin-top: 5mm; border-top: 2px solid #1d1c1a; padding-top: 3mm; break-inside: avoid; }
.copy h3 { font-size: 12pt; font-weight: 900; margin-bottom: 2mm; }
.copy p { font-size: 8.9pt; line-height: 1.65; color: #4a463f; margin-bottom: 1.2mm; }
.copy .sig { margin-top: 3mm; display: flex; justify-content: space-between; align-items: center; font-weight: 700; color: #3a3732; font-size: 10pt; }
"""

def cover():
    sc = "".join(
        f'<div class="sc"><div><b>{s["no"]}</b><span class="t">{E(s["title"])}</span></div><div class="d">'
        + "<br>".join(E(c.get("fixname", c["name"])) for c in s["cards"]) + f'<br>{E(s["ref"])}</div></div>'
        for s in SCENES)
    return f'''<section class="cover gridbg">
<div class="bar"></div><div class="bar2"></div>
<div class="inner">
  <div class="eyebrow"><i></i>图解 ChatGPT · 2026 年度解决方案</div>
  <h1><span>2026年度 ChatGPT AI 实用技巧</span><span>｜图文并茂解决方案</span></h1>
  <div class="sub">覆盖 ChatGPT 与 Codex · 8 大高频场景实战方案与风控护栏</div>
  <div class="pills"><span class="pill red">8 大场景 · 24 套方案</span><span class="pill">GPT + Codex 实战版</span><span class="pill">2026 年度整理</span></div>
  <div class="scenes">{sc}</div>
</div>
<div class="sign">Haitao Pan · XWork Technologies LLC 解决方案支持<small>整理日期：2026 年 12 月 25 日 · 内容依据已核实的 GPT / Codex 公开做法整理，涉及发送、付款、删除和合并前均保留人工确认</small></div>
<div class="xwork">XWork</div>
</section>'''

def pano():
    return f'''<section class="pano gridbg">
<div class="bar"></div>
<div class="hd"><h2 class="eyebrow"><i></i>一图总览 · 全景速查</h2><div class="r">2026年度 ChatGPT AI 实用技巧全景图</div></div>
<div class="frame"><img src="file://{PANO}" alt="2026年度 ChatGPT AI 实用技巧全景图"></div>
<div class="cap">8 大场景、24 条实操，按办公协作、助手代办、学习研究、编程开发、生活消费、旅行出行、影像创作、安全守护排列；底部为 8 条高频组合工作流。后文各章按同一顺序展开。</div>
<div class="xwork">XWork</div>
</section>'''

def toc(pages):
    def pg(k):
        v = pages.get(k)
        return str(v) if v else "··"
    rows = [f'<div class="row ch"><span>一图总览 · 全景速查</span><span class="dots"></span><span class="pg">{pg("pano")}</span></div>',
            f'<div class="row ch"><span>目录与 GPT / Codex 能力分层</span><span class="dots"></span><span class="pg">{pg("toc")}</span></div>']
    for s in SCENES:
        rows.append(f'<div class="row ch"><span><span class="no">{s["no"]}</span>　{E(s["title"])}</span><span class="dots"></span><span class="pg">{pg("ch"+s["no"])}</span></div>')
        for j, c in enumerate(s["cards"], 1):
            rows.append(f'<div class="row sub"><span>{s["no"]}.{j}　{E(c.get("fixname", c["name"]))}</span><span class="dots"></span><span class="pg">{pg("c"+s["no"]+str(j))}</span></div>')
        if s["no"] == "04":
            rows.append(f'<div class="row sub"><span>04.4　对比：CLI 本地小步改 / Cloud 异步 / MCP 分级</span><span class="dots"></span><span class="pg">{pg("cmp")}</span></div>')
    rows.append(f'<div class="row ch"><span><span class="no">09</span>　跨场景组合工作流与使用说明</span><span class="dots"></span><span class="pg">{pg("combo")}</span></div>')
    return f'''<section class="tocpage">
<div class="eyebrow"><i></i>目录 · CONTENTS</div>
<h2 class="sec">目录与能力分层</h2>
<p class="lead">本方案沿用全景图的 8 大场景顺序。每个场景先给分工建议和一张工作流图，再展开 3 套 GPT / Codex 实操方案；每套方案包含适用场景、具体操作步骤、可直接复制的 Prompt，以及适用边界与人工确认点。图中红色节点是人工确认闸口，深色节点是输出成品。</p>
<div class="toc">{toc_columns(rows)}</div>
<div class="archwrap"><h3 class="arch-title"><b>◆</b>GPT / Codex 能力分层架构</h3>
<div class="arch-note">左侧 ChatGPT 负责对话、资料整理与成品内容；右侧 Codex 负责仓库、目录与延续任务。两侧的结果都先经过人工审批闸口，再成为可交付成品。</div>
{arch_svg()}</div>
</section>'''

CMP = '''<div class="cmp" id="cmp"><h3><b>◆</b>对比：Codex CLI 本地小步改 vs Cloud 异步任务 vs MCP 只读 / 写入分级</h3>
<table>
<tr><th style="width:22mm">维度</th><th>Codex CLI · 本地小步改</th><th>Cloud · 异步任务</th><th class="r">MCP 与插件 · 权限分级</th></tr>
<tr><td class="k">适合做什么</td><td>在当前分支修复失败的测试等本地小步修改，看当前工作树的差异</td><td>较大的重构，离开电脑后继续推进</td><td>连接 MCP 服务器和插件，读取文档、议题或设计稿，补足上下文</td></tr>
<tr><td class="k">怎么做</td><td>先说明失败原因，再做最小修改，运行相关测试；不要提交，不要推送</td><td>交给云端任务，回来再审阅结果和拉取请求</td><td>接入前先列出哪些操作只读取、哪些会写入；只读查看后整理成实现清单</td></tr>
<tr><td class="k">人工确认点</td><td>需要审批的命令按仓库策略确认；如需改测试本身才能通过，先停下来说明原因</td><td>回来审阅结果和拉取请求；合并前由人看差异</td><td>避免把密钥写进提示词；不要创建、关闭或评论任何议题</td></tr>
<tr><td class="k">共同点</td><td colspan="3">无论哪一种，合并前都由人看差异。Codex 应用还可以看多个文件和终端、处理评审评论。</td></tr>
</table></div>'''

def chapters():
    out = []
    for s in SCENES:
        cards = []
        for j, c in enumerate(s["cards"], 1):
            steps = "".join(f"<li>{E(x)}</li>" for x in c["steps"])
            cards.append(f'''<div class="card" id="c{s["no"]}{j}">
<div class="hd"><h3 class="nm"><span class="k">{s["no"]}.{j}</span>{E(c.get("fixname", c["name"]))}</h3><div class="tag">{E(c["tag"])}</div></div>
<div class="fld"><div class="lb"><span>适用场景</span></div><div>{E(c["use"])}</div></div>
<div class="fld"><div class="lb"><span>具体操作步骤</span></div><div><ol>{steps}</ol></div></div>
<div class="fld"><div class="lb"><span>Prompt 模板</span></div><div class="prompt">{E(c["prompt"])}</div></div>
<div class="fld"><div class="lb"><span>边界与确认点</span></div><div class="bound">{E(c["bound"])}</div></div>
</div>''')
        extra = CMP if s["no"] == "04" else ""
        out.append(f'''<section class="chapter" id="ch{s["no"]}">
<div class="chhead"><div class="l"><span class="no">{s["no"]}</span><h2>{E(s["title"])}</h2></div><div class="ref">{E(s["ref"])}</div></div>
<div class="divbox"><b>分工建议：</b>{E(s["div"])}</div>
<div class="flowbox"><div class="ft"><span>场景工作流 · {E(s["short"])}</span><span class="lg"><i style="background:#fffdf9;border:1px solid #cfc7b8"></i>步骤<i style="background:#d9483b"></i>人工确认闸口<i style="background:#1d1c1a"></i>输出成品</span></div>{flow_svg(s["flow"])}</div>
{extra}
{"".join(cards)}
</section>''')
    return "".join(out)

def combo():
    items = "".join(
        f'<div class="item"><div class="n">{i:02d}</div><div><div class="f">{E(a)}<span class="arr">→</span>{E(b)}</div><div class="d">{E(d)}</div></div></div>'
        for i, (a, b, d) in enumerate(COMBOS, 1))
    return f'''<section class="chapter" id="combo">
<div class="chhead"><div class="l"><span class="no">09</span><h2>跨场景组合工作流</h2></div><div class="ref">对应全景图底部「高频组合工作流」</div></div>
<p class="lead">单套方案解决一个环节，把前后两个环节串起来，才是一条能反复使用的闭环。下面 8 条串联沿用全景图底部的高频组合，每一条都在交接处保留人工确认。</p>
<div class="combo">{items}</div>
<div class="copy">
<h3>版权与使用说明</h3>
<p>1. 本方案是 Google《2026 年 70 条实用 AI 技巧与提示词》的举一反三补充，内容依据已核实的 GPT / Codex 公开做法整理；能力以 2026 年 12 月 25 日的公开文档和产品说明为准，产品入口和写法可能随版本变化。</p>
<p>2. 碰到绑在特定硬件或单一产品上的能力，本方案不假装功能完全一样。Pixel 主屏幕小组件、陌生来电筛选、地图逐步导航、相册自动成片等，GPT / Codex 没有一一对应的同款功能。</p>
<p>3. Prompt 可直接复制，再换成你自己的材料。上传前去掉卡号、账号、验证码、证件号和邮箱；不要把支付密码或密钥交给任何助手，也不要写进提示词。</p>
<p>4. 涉及付款、发送、删除、提交、推送和合并时，要求助手停在确认前，由你本人完成。任何助手给出的安全判断都只是辅助判断。</p>
<p>5. 本文档仅供学习与工作参考，不构成对任何产品效果的承诺。</p>
<div class="sig"><span>Haitao Pan · XWork Technologies LLC 解决方案支持</span><span class="xwork">XWork</span></div>
</div>
</section>'''

def toc_columns(rows):
    # 左栏放前半，右栏放后半；在章节行处切分，避免把章节标题和其子项拆到两栏
    half = len(rows) / 2
    best = None
    for i, r in enumerate(rows):
        if 'class="row ch"' in r and i > 0:
            if best is None or abs(i - half) < abs(best - half):
                best = i
    return '<div>' + "".join(rows[:best]) + '</div><div>' + "".join(rows[best:]) + '</div>'

def build_html(pages):
    return f'''<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><title>2026年度 ChatGPT AI 实用技巧｜图文并茂解决方案</title><style>{CSS}</style></head>
<body>
{cover()}
{pano()}
<div class="runhead"><span><b>2026年度 ChatGPT AI 实用技巧</b>｜图文并茂解决方案</span><span>覆盖 ChatGPT 与 Codex · 8 大场景 · 24 套方案</span></div>
{toc(pages)}
{chapters()}
{combo()}
</body></html>'''

def render(pages, pdf):
    open(HTML, "w", encoding="utf-8").write(build_html(pages))
    subprocess.run(["google-chrome", "--headless", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
                    "--generate-pdf-document-outline", "--run-all-compositor-stages-before-draw",
                    f"--print-to-pdf={pdf}", "file://" + HTML], check=True, capture_output=True)

def locate():
    r = PdfReader(OUT)
    flat = []
    def walk(o):
        for it in o:
            if isinstance(it, list):
                walk(it)
            else:
                flat.append((str(it.title).strip(), r.get_destination_page_number(it) + 1))
    walk(r.outline)
    found = {}
    for t, pg in flat:
        tt = t.replace(" ", "")
        if tt.startswith("一图总览"):
            found["pano"] = pg
        elif tt.startswith("目录与能力分层"):
            found["toc"] = pg
        elif "对比：CodexCLI" in tt:
            found["cmp"] = pg
        elif tt.startswith("跨场景组合工作流"):
            found["combo"] = pg
        for s_ in SCENES:
            if tt == s_["title"].replace(" ", ""):
                found["ch" + s_["no"]] = pg
            for j, c in enumerate(s_["cards"], 1):
                nm = c.get("fixname", c["name"]).replace(" ", "")
                if tt == f'{s_["no"]}.{j}' + nm:
                    found["c" + s_["no"] + str(j)] = pg
    return found, len(r.pages)

def main():
    pages = {}
    for it in range(4):
        render(pages, OUT)
        found, n = locate()
        print("pass", it + 1, "pages", n, json.dumps(found, ensure_ascii=False))
        if found == pages:
            print("converged")
            break
        pages = found

if __name__ == "__main__":
    main()
