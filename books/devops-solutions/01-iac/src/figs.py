# -*- coding: utf-8 -*-
"""Original vector figures for booklet 1. Colors: navy #0B3D5C, teal #0E8A7A."""
NAVY = "#0B3D5C"
TEAL = "#0E8A7A"
BG = "#F7FAFC"
PANEL = "#E8F4F2"
WHITE = "#FFFFFF"
INK = "#1A2B3C"
MUTED = "#4A6270"
LINE = "#9BB0B6"

def _font():
    return "Noto Sans CJK SC, Noto Sans CJK, sans-serif"

def _card(x, y, w, h, fill, stroke, title, lines, tw=11, lw=10, title_fill=None):
    tf = title_fill or NAVY
    tspan = []
    for i, line in enumerate(lines):
        tspan.append(f'<text x="{x+10}" y="{y+36+i*14}" font-size="{lw}" fill="{INK}" font-family="{_font()}">{line}</text>')
    return f'''
    <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{fill}" stroke="{stroke}" stroke-width="1.4"/>
    <text x="{x+10}" y="{y+18}" font-size="{tw}" font-weight="700" fill="{tf}" font-family="{_font()}">{title}</text>
    {''.join(tspan)}
    '''

def _arrow(x1, y1, x2, y2, color=TEAL):
    return f'''
    <line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="1.8" marker-end="url(#arr)"/>
    '''

DEFS = f'''
<defs>
  <marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
    <path d="M 0 0 L 10 5 L 0 10 z" fill="{TEAL}"/>
  </marker>
  <linearGradient id="ghead" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0%" stop-color="{NAVY}"/><stop offset="100%" stop-color="{TEAL}"/>
  </linearGradient>
</defs>
'''

def fig1():
    """Reference architecture."""
    return f'''<svg viewBox="0 0 920 520" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="IaC 交付参考架构">
{DEFS}
<rect width="920" height="520" rx="10" fill="{BG}" stroke="#C8DDD9"/>
<text x="24" y="28" font-size="14" font-weight="700" fill="{NAVY}" font-family="{_font()}">IaC 基础设施交付参考架构</text>
<text x="24" y="48" font-size="10" fill="{MUTED}" font-family="{_font()}">声明是唯一事实来源；编排器只做校验、授权、派发与回执；供给与配置不得对同一对象双写</text>

{_card(20, 64, 200, 70, WHITE, NAVY, "需求与对话", ["工单 / 变更说明", "字段齐才能进入声明"], 12, 10)}
{_card(250, 64, 420, 70, WHITE, TEAL, "Git 拓扑声明（非敏感）", ["resources/&lt;project&gt;/&lt;env&gt;/&lt;provider&gt;/*.yaml", "钉住提交 SHA · 显式 management_mode"], 12, 10, TEAL)}
{_card(700, 64, 200, 70, PANEL, TEAL, "密钥侧路", ["secret-ref://iac-state/&lt;env&gt;", "secret-ref://provider-cred/…"], 12, 10, TEAL)}

{_arrow(220, 99, 248, 99)}
{_arrow(670, 99, 698, 99)}
{_arrow(460, 134, 460, 158)}

{_card(200, 162, 520, 78, WHITE, NAVY, "编排器  ·  输入校验 / 授权 / DAG 派发 / 回执", ["读取同一份声明 SHA，按依赖顺序路由到适配器", "deploy 不隐式 destroy；existing 行不进入 Terraform"], 12, 10)}

{_arrow(340, 240, 200, 268)}
{_arrow(460, 240, 460, 268)}
{_arrow(580, 240, 720, 268)}

{_card(20, 270, 250, 108, WHITE, NAVY, "Terraform / OpenTofu", ["云资源 · DNS · 独立 State", "输出 CMDB", "禁止内嵌安装脚本"], 12, 10)}
{_card(335, 270, 250, 108, WHITE, TEAL, "Playbooks / Ansible", ["主机 · 服务 · 数据库执行", "只消费 CMDB 与密钥引用", "空清单必须失败"], 12, 10, TEAL)}
{_card(650, 270, 250, 108, PANEL, MUTED, "Existing 适配器", ["外部 inventory", "不创建 tfstate", "不得 apply / destroy"], 12, 10, MUTED)}

{_arrow(145, 378, 145, 406)}
{_arrow(460, 378, 460, 406)}
{_arrow(775, 378, 775, 406)}

{_card(20, 408, 280, 92, WHITE, NAVY, "S3 兼容 State 后端", ["环境前缀隔离 + 版本控制 + 锁", "terraform/&lt;env&gt;/…/terraform.tfstate"], 12, 10)}
{_card(320, 408, 280, 92, WHITE, TEAL, "CMDB / Inventory", ["主机名交接，不写实际 IP", "console.svc.example"], 12, 10, TEAL)}
{_card(620, 408, 280, 92, WHITE, MUTED, "运行回执", ["runs/…/&lt;run-id&gt;.json", "SHA · state key · 验收结果"], 12, 10, MUTED)}
</svg>'''

def fig2():
    """Conversation to acceptance flow."""
    stages = [
        ("1 需求", "补齐项目/环境\n账号与模式"),
        ("2 代码", "声明 + 模块\n静态扫描"),
        ("3 计划", "隔离 state\n生成 plan"),
        ("4 批准", "人审变更面\n钉住 SHA"),
        ("5 执行", "apply 或\nAnsible 标签"),
        ("6 交接", "CMDB 与\n回执入库"),
        ("7 验收", "对照清单\n决定回滚"),
    ]
    boxes = []
    for i, (t, d) in enumerate(stages):
        x = 18 + i * 128
        lines = d.split("\n")
        boxes.append(f'''
        <rect x="{x}" y="70" width="114" height="92" rx="8" fill="{WHITE}" stroke="{NAVY if i%2==0 else TEAL}" stroke-width="1.6"/>
        <circle cx="{x+20}" cy="90" r="11" fill="url(#ghead)"/>
        <text x="{x+20}" y="94" text-anchor="middle" font-size="10" font-weight="700" fill="{WHITE}" font-family="{_font()}">{i+1}</text>
        <text x="{x+36}" y="95" font-size="12" font-weight="700" fill="{NAVY}" font-family="{_font()}">{t[2:]}</text>
        <text x="{x+12}" y="118" font-size="10" fill="{INK}" font-family="{_font()}">{lines[0]}</text>
        <text x="{x+12}" y="134" font-size="10" fill="{INK}" font-family="{_font()}">{lines[1]}</text>
        ''')
        if i < len(stages)-1:
            boxes.append(f'<line x1="{x+114}" y1="116" x2="{x+128}" y2="116" stroke="{TEAL}" stroke-width="1.8" marker-end="url(#arr)"/>')
    return f'''<svg viewBox="0 0 920 320" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="从需求到验收的最小路径">
{DEFS}
<rect width="920" height="320" rx="10" fill="{BG}" stroke="#C8DDD9"/>
<text x="24" y="28" font-size="14" font-weight="700" fill="{NAVY}" font-family="{_font()}">从对话 / 需求到计划、批准、执行与验收</text>
<text x="24" y="48" font-size="10" fill="{MUTED}" font-family="{_font()}">同一命名空间全程使用同一声明 SHA 与同一 state key；配置收敛发生在 CMDB 交接之后</text>
{''.join(boxes)}
<rect x="18" y="188" width="884" height="112" rx="8" fill="{PANEL}" stroke="#C8DDD9"/>
<text x="32" y="210" font-size="12" font-weight="700" fill="{TEAL}" font-family="{_font()}">全程并行的控制条件</text>
<text x="32" y="230" font-size="11" fill="{INK}" font-family="{_font()}">密钥只以抽象引用注入，用后即弃 · 扫描不能替代 plan · 人审的是计划而不是「先 apply 再说」</text>
<text x="32" y="250" font-size="11" fill="{INK}" font-family="{_font()}">existing 行在第 5 步只能刷新 inventory，不得 init/apply/destroy</text>
<text x="32" y="270" font-size="11" fill="{INK}" font-family="{_font()}">第 7 步对照验收表；失败时先判断回滚的是业务、配置还是基础设施，默认不 destroy</text>
<text x="32" y="290" font-size="11" fill="{INK}" font-family="{_font()}">审计登录如需发生，只使用 auditor@bastion.svc.example 这类受控身份，不使用实际 IP</text>
</svg>'''

def fig3():
    """State isolation, lock and drift."""
    return f'''<svg viewBox="0 0 920 430" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="State 隔离、锁与漂移">
{DEFS}
<rect width="920" height="430" rx="10" fill="{BG}" stroke="#C8DDD9"/>
<text x="24" y="28" font-size="14" font-weight="700" fill="{NAVY}" font-family="{_font()}">State 隔离、原生锁与漂移认领</text>
<text x="24" y="48" font-size="10" fill="{MUTED}" font-family="{_font()}">推荐规范键：terraform/&lt;environment&gt;/&lt;project&gt;/&lt;cloud&gt;/&lt;account&gt;/&lt;workspace&gt;/terraform.tfstate</text>

{_card(20, 64, 430, 150, WHITE, NAVY, "五级隔离（一份 state 一条边界）", [
    "environment   决定前缀授权，UAT 读不了生产",
    "project       与 GitOps 项目一致",
    "cloud         固定 provider 标识",
    "account       真实云账号，不用会漂移的别名",
    "workspace     管理边界，禁止多栈混写"
], 12, 11)}

{_card(470, 64, 430, 150, WHITE, TEAL, "锁与版本（官方边界）", [
    "S3 兼容后端显式 use_lockfile = true",
    "Terraform 1.10 为实验；1.11 起一般可用",
    "DynamoDB 锁已废弃，迁移期可短暂并存",
    "IAM 须覆盖并列的 .tflock 对象",
    "桶版本控制用于误操作后的 state 恢复"
], 12, 11, TEAL)}

{_card(20, 230, 280, 176, WHITE, NAVY, "声明 ↔ State", [
    "合并前或定期 plan",
    "退出码 0：一致",
    "退出码 2：必须有人认领",
    "禁止无人认领时自动 apply"
], 12, 11)}
{_card(320, 230, 280, 176, WHITE, TEAL, "云事实 ↔ State", [
    "控制台热修会造成漂移",
    "回到声明或批准后 import",
    "资源名必须与 state 空间一致",
    "替换实例后先核验再改 state"
], 12, 11, TEAL)}
{_card(620, 230, 280, 176, PANEL, MUTED, "Existing 观察", [
    "不写入 tfstate",
    "用 inventory 与 check/diff",
    "不用 terraform refresh 猜测",
    "改管理模式必须显式迁移"
], 12, 11, MUTED)}
</svg>'''

FIGS = {
    "fig1": ("图 1  IaC 基础设施交付参考架构", fig1()),
    "fig2": ("图 2  从对话与需求到计划、批准、执行和验收", fig2()),
    "fig3": ("图 3  State 隔离、锁与漂移认领", fig3()),
}

TABLE1 = '''
<table>
<caption>表 1  管理方式与工具决策（判断依据，而非现网测评）</caption>
<thead>
<tr>
<th style="width:18%">情形</th>
<th style="width:22%">选择</th>
<th style="width:30%">判断依据</th>
<th style="width:30%">明确不要做</th>
</tr>
</thead>
<tbody>
<tr>
<td>云厂商有可用 provider，对象由本团队创建并持续变更</td>
<td>声明 <code>management_mode: terraform</code>，用 Terraform 或已选定的 OpenTofu</td>
<td>知识库编排契约：terraform 行必须有独立 state 与独立锁；较新 State 规范要求 Backend 不随云切换</td>
<td>与另一套供给器同时写同一资源地址；把安装脚本放进 <code>local-exec</code></td>
</tr>
<tr>
<td>存量主机或无计划接管的节点，只需登记事实</td>
<td>声明 <code>existing</code>（或同等外部生命周期），由 inventory + Ansible 观察与配置</td>
<td>网格系列与编排规划：existing 不得创建、接管或销毁 Terraform 资源</td>
<td>为「看起来统一」而对 existing 执行 apply；在未改声明前 import</td>
</tr>
<tr>
<td>要把存量对象改由 Terraform 管理</td>
<td>先改声明，再 import，再做「预期无重建」的 plan，审批后才 apply</td>
<td>较新 OIDC/状态契约：改管理模式是显式迁移，不是默认行为</td>
<td>靠一次 apply 顺手接管；迁移时直接覆盖未知 state 对象</td>
</tr>
<tr>
<td>需要在主机上安装服务、改配置、做库操作</td>
<td>Ansible / Playbooks，清单来自 CMDB</td>
<td>配置即代码规范：IaC 输出清单，Playbooks 不维护第二份拓扑</td>
<td>在 Ansible 里创建云资源；用静态 IP 清单作为常规路径</td>
</tr>
<tr>
<td>团队要在 Terraform 与 OpenTofu 之间选择</td>
<td>选定一种并钉住主版本；模块保持可移植 HCL</td>
<td>知识库该专题目录目前只有占位，缺少可引用的对照实测</td>
<td>编造功能或性能排名；两种实现操作同一份 state</td>
</tr>
<tr>
<td>历史模板仍写 DynamoDB 锁或公有读存储桶</td>
<td>按官方边界改到与版本匹配的原生锁；存储默认私有</td>
<td>Terraform 文档：1.11 起 DynamoDB 锁废弃，<code>use_lockfile</code> 需显式打开</td>
<td>把 1.10 实验能力写成已经普遍默认开启</td>
</tr>
</tbody>
</table>
<p class="tbl-note">依据来自已读知识库契约与官方 Backend 说明；未在本次制作中对任何云账户执行验证。</p>
'''

TABLE2 = '''
<table>
<caption>表 2  IaC 交付验收与回滚门槛（全部为待证项）</caption>
<thead>
<tr>
<th style="width:22%">验收项</th>
<th style="width:38%">通过标准</th>
<th style="width:20%">证据</th>
<th style="width:20%">不通过时的处置</th>
</tr>
</thead>
<tbody>
<tr>
<td>声明唯一性</td>
<td>当次运行只读取钉住的声明 SHA；工作流中没有第二份运行时环境矩阵</td>
<td>运行回执中的 SHA 与仓库树</td>
<td>停止 apply，先删除或隔离旁路矩阵</td>
</tr>
<tr>
<td>State 隔离</td>
<td>每个命名空间一份规范键；UAT 角色不能读写生产前缀</td>
<td>拒绝访问的审计或权限测试记录</td>
<td>视为上线阻塞，先修授权再试点</td>
</tr>
<tr>
<td>并发锁</td>
<td>对同一 state 并发发起两次变更，后者无法取得锁（Backend 已按版本启用锁）</td>
<td>失败信息中的持有者与锁对象</td>
<td>未开锁则先升级 Backend，禁止靠口头协调</td>
</tr>
<tr>
<td>existing 隔离</td>
<td>针对 existing 声明的调度请求不会执行 terraform apply/destroy</td>
<td>流水线日志与路由测试</td>
<td>修复路由，并检查是否已误写入 state</td>
</tr>
<tr>
<td>凭据脱敏</td>
<td>日志、计划附件、Git 与镜像中看不到令牌或私钥；只出现抽象引用名</td>
<td>日志抽检与仓库扫描</td>
<td>先吊销轮换，再清理历史</td>
</tr>
<tr>
<td>计划与执行一致</td>
<td>apply 使用已审批的计划文件，声明 SHA 与 state key 未改变</td>
<td>计划哈希与回执</td>
<td>作废本次执行，重新走批准</td>
</tr>
<tr>
<td>CMDB 交接</td>
<td>apply 后清单可解析目标主机名；空清单或字段缺失会失败；Ansible 未改用静态 IP</td>
<td>inventory 图形与 ping/预检记录</td>
<td>禁止凭记忆补 IP 继续部署</td>
</tr>
<tr>
<td>无意外重建</td>
<td>非替换变更的 plan 不出现「销毁后再创建同名主机」；资源名与 state 空间一致</td>
<td>计划摘要</td>
<td>拒绝批准，先修正变量与 key</td>
</tr>
<tr>
<td>回滚可执行</td>
<td>已记录 state 版本或恢复点、业务回退构件，以及「默认不 destroy」的范围</td>
<td>回滚说明与桶版本列表</td>
<td>不得把该命名空间投入生产流量</td>
</tr>
<tr>
<td>漂移认领</td>
<td>存在定期 plan 的责任人；退出码 2 必须在约定时间内关闭或转入变更</td>
<td>巡检记录</td>
<td>扩大的无主漂移视为控制失效</td>
</tr>
</tbody>
</table>
<p class="tbl-note">本表改写自知识库验证清单与编排门禁，刻意去掉历史文稿中的「已完成」勾选，避免把当时记录当成读者环境的现状。</p>
'''

TABLEA = '''
<table>
<caption>附录表 A  documents 历史库与本册的资料匹配（仅已读文件）</caption>
<thead>
<tr>
<th style="width:24%">历史文件（永久链接钉到提交）</th>
<th style="width:14%">原主题</th>
<th style="width:12%">本册章节</th>
<th style="width:25%">复用内容</th>
<th style="width:25%">需更新或舍弃</th>
</tr>
</thead>
<tbody>
<tr>
<td><a href="https://github.com/haitaopanhq/documents/blob/b3bc0ae0afa3c64a5b6a244ca2144ab7679f0e1b/Linux-K8S-OPS/CN/chapters/12-From-IAC-to-DecOPS.md">Linux-K8S-OPS/…/12-From-IAC-to-DecOPS.md</a></td>
<td>DevOps 与基础设施自动化的区别、工具分层</td>
<td>第 1、3、8 章</td>
<td>观点：IaC 是交付体系的地基，但不能把 IaC 等同于 DevOps；变更应可重复、可验证、可回滚</td>
<td>舍弃对话体与「是否再画一张图」的提示语；工具清单不作现行强制栈；CI/CD 平台与渐进发布细节留给第 2–4 册</td>
</tr>
<tr>
<td><a href="https://github.com/haitaopanhq/documents/blob/b3bc0ae0afa3c64a5b6a244ca2144ab7679f0e1b/LandingZone/resources/H-Level-Design.md">LandingZone/resources/H-Level-Design.md</a></td>
<td>Landing Zone 层级：环境 / 账户 / 项目 / 资源</td>
<td>第 2、3 章</td>
<td>观点：用分层缩小可写错的范围；SIT/UAT/PROD 隔离</td>
<td>「LDP/SSO」用语不清，改为统一身份/SSO；原文示意图结构混乱，本册重绘，不沿用；不把该图当作现网架构</td>
</tr>
<tr>
<td><a href="https://github.com/haitaopanhq/documents/blob/b3bc0ae0afa3c64a5b6a244ca2144ab7679f0e1b/LandingZone/resources/H-Level-IAC-modules-Design.md">LandingZone/resources/H-Level-IAC-modules-Design.md</a> 与 <a href="https://github.com/haitaopanhq/documents/blob/b3bc0ae0afa3c64a5b6a244ca2144ab7679f0e1b/LandingZone/IAC-design.mf">IAC-design.mf</a></td>
<td>IaC 模块分类与流水线阶段模板</td>
<td>第 3、4 章</td>
<td>观点：按账户、网络、安全、资源等分类组织模块；账户初始化与基础资源应分阶段</td>
<td>分类目录不是必须一次建齐的产品清单；Pulumi 仅作范围外选项；两份文件大量重复，只作一处引用</td>
</tr>
<tr>
<td><a href="https://github.com/haitaopanhq/documents/blob/b3bc0ae0afa3c64a5b6a244ca2144ab7679f0e1b/LandingZone/chapters/02-design-goals.md">LandingZone/chapters/02-design-goals.md</a></td>
<td>AWS 国际 / 中国与阿里云 Landing Zone 能力对照</td>
<td>第 2 章（约束背景）</td>
<td>观点：不同区域与云的托管 Landing Zone 能力并不等价，自动化程度差要用 IaC 自己补齐</td>
<td>多节仍为 TODO，不能当完整设计；个人学习清单与免费额度建议不升格为本册企业方案；对照表未在 2026-11 重新实测，只作历史判断框架</td>
</tr>
<tr>
<td><a href="https://github.com/haitaopanhq/documents/blob/b3bc0ae0afa3c64a5b6a244ca2144ab7679f0e1b/LandingZone/resources/multicloud.md">LandingZone/resources/multicloud.md</a></td>
<td>多云组织与最小权限、环境账户分离</td>
<td>第 2、6 章</td>
<td>观点：环境隔离、最小权限、审计角色只读</td>
<td>账户命名示例仅为模板；不把文中结构当作已落地的组织；跨云角色映射需结合现行 OIDC 契约，不照搬旧图</td>
</tr>
<tr>
<td><a href="https://github.com/haitaopanhq/documents/blob/b3bc0ae0afa3c64a5b6a244ca2144ab7679f0e1b/LandingZone/resources/start.md">LandingZone/resources/start.md</a></td>
<td>Landing Zone 概念说明</td>
<td>第 2 章开头</td>
<td>观点：先有可重复的安全与治理框架，再在其上部署业务</td>
<td>厂商产品名与「AWS Landing Zone」历史产品状态可能过时，只保留概念，不引用产品可用性</td>
</tr>
<tr>
<td><a href="https://github.com/haitaopanhq/documents/blob/b3bc0ae0afa3c64a5b6a244ca2144ab7679f0e1b/LandingZone/chapters/07-automation-cicd.md">LandingZone/chapters/07-automation-cicd.md</a></td>
<td>Terraform 目录分层、Backend、模块钉版本、密钥优先级</td>
<td>第 4、5、6 章</td>
<td>步骤：模块与环境目录分离；backend 只放非机密项；模块 source 钉 tag；OIDC 优先于长期密钥</td>
<td>须更新：<code>dynamodb_table</code> 示例；环境名 <code>dit</code> 与现行 <code>sit</code> 不一致；CI Secret 不得再当首选；后半章节为 TODO，无正文可引用。GitHub/GitLab 产品细节分给第 2、3 册</td>
</tr>
<tr>
<td><a href="https://github.com/haitaopanhq/documents/blob/b3bc0ae0afa3c64a5b6a244ca2144ab7679f0e1b/CloudNativeWeb/iac-playbook.md">CloudNativeWeb/iac-playbook.md</a></td>
<td>先 Terraform 后 Ansible 的示例思路</td>
<td>第 4、5 章</td>
<td>观点与步骤顺序：先供给基础设施，再做配置收敛</td>
<td>舍弃公有读存储桶示例、静态 <code>hosts: web</code> 清单，以及把某云资源写法当默认模板</td>
</tr>
<tr>
<td><a href="https://github.com/haitaopanhq/documents/blob/b3bc0ae0afa3c64a5b6a244ca2144ab7679f0e1b/Cloud-Neutral/CN/chapters/02-Practice/2.2-Deploying-with-K8s-and-Terraform.md">Cloud-Neutral/…/2.2-Deploying-with-K8s-and-Terraform.md</a></td>
<td>用 K8s + Terraform 部署的草稿提纲</td>
<td>不作为方案依据（第 10 章缺口）</td>
<td>无足够可复用正文。仅相邻：模块应按云与区域变量化</td>
<td>文件标注 draft；成本覆盖率与写死网段未核实；样例 HCL 不完整。明确为相邻提纲，不是精确匹配的实施方案</td>
</tr>
<tr>
<td><a href="https://github.com/haitaopanhq/documents/blob/b3bc0ae0afa3c64a5b6a244ca2144ab7679f0e1b/cloud-neutral-reference/08-iac-ansible-gitops/README.md">cloud-neutral-reference/08-iac-ansible-gitops/README.md</a></td>
<td>IaC + Ansible + GitOps 章节提纲</td>
<td>第 10 章缺口</td>
<td>无。结构提纲与本册目录相近，但没有观点、步骤或图解可引用</td>
<td>空大纲，不冒充已有方案正文</td>
</tr>
<tr>
<td>LandingZone/assets/diagram1.png、diagram2.jpg</td>
<td>原计划架构图</td>
<td>第 3、5、6 章配图</td>
<td>无（文件大小为 0，无法读取图面）</td>
<td>舍弃空文件；本册图 1–3 按现行系列风格重绘</td>
</tr>
<tr>
<td><a href="https://github.com/haitaopanhq/documents/blob/b3bc0ae0afa3c64a5b6a244ca2144ab7679f0e1b/LandingZone/chapters/05-cross-cloud-architecture.md">LandingZone/chapters/05-cross-cloud-architecture.md</a></td>
<td>跨云账户与网络集成</td>
<td>第 10 章缺口</td>
<td>无。整章为 TODO 标题</td>
<td>相邻材料（有目录无正文），不声称存在跨云落地步骤</td>
</tr>
<tr>
<td><a href="https://github.com/haitaopanhq/documents/blob/b3bc0ae0afa3c64a5b6a244ca2144ab7679f0e1b/LandingZone/chapters/07-automation-cicd-gitlab-pipeline.md">LandingZone/chapters/07-automation-cicd-gitlab-pipeline.md</a></td>
<td>从文件名判断为 GitLab CI 流水线专稿</td>
<td>第 8 章边界（留给第 2 册）</td>
<td>本次只核对路径与体积，<b>未阅读正文</b>，因此不引用其中任何步骤、配置或结论</td>
<td>不纳入本册正文，以免与第 2 册重复，也不把未读内容写成已匹配的实施方案</td>
</tr>
</tbody>
</table>
<p class="tbl-note">相邻但未当作本册依据的目录还包括 Solutions（数据平台与 AI 平台评估）、Observability、interview-qa 等，不在本表展开。GitLab 流水线长稿已见到文件名与主题匹配第 2 册，故不把未展开的正文细节写进本册。</p>
'''
