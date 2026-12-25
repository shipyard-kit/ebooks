#import "theme.typ": *
#import "figures.typ": *

#set document(
  title: "GitOps 与渐进发布解决方案",
  author: "Haitao Pan",
  description: "Doco-CD 主机容器路径、ansible-pull 非容器主机路径与 Flux CD + Flagger Kubernetes 路径的解决方案，三条路径互不串链。",
  keywords: ("GitOps", "Doco-CD", "ansible-pull", "Flux CD", "Flagger", "渐进发布"),
  date: datetime(year: 2026, month: 11, day: 22),
)

#set text(
  font: ("IBM Plex Sans", "Noto Sans CJK SC"),
  size: 10.5pt,
  fill: ink,
  lang: "zh",
  region: "CN",
  hyphenate: false,
)
#show raw: set text(font: ("IBM Plex Mono", "Noto Sans Mono CJK SC", "Noto Sans CJK SC"))
#set par(justify: true, leading: 0.98em, spacing: 1.0em)
#set list(indent: 0.6em, tight: true)
#set enum(indent: 0.6em, tight: true)
#set heading(numbering: "1.1")
#set table(stroke: 0.4pt + line, inset: 6.5pt)
#show table: set par(justify: false, leading: 0.68em)
#show figure: set par(justify: false)
#show figure.where(kind: table): set block(breakable: true)
#set figure(numbering: none)
#show figure.where(kind: table): set figure(supplement: none)
#show figure.where(kind: image): set figure(supplement: none)
#show figure.caption: it => {
  set text(size: 8.5pt, fill: muted)
  it
}
#show heading: it => {
  set text(font: ("IBM Plex Sans", "Noto Sans CJK SC"), fill: navy)
  v(0.4em, weak: true)
  it
  v(0.25em, weak: true)
  if it.level == 1 {
    block(width: 100%, height: 2pt, fill: teal)
    v(0.35em)
  }
}
#show heading.where(level: 1): set text(size: 17pt, weight: 700)
#show heading.where(level: 2): set text(size: 12.5pt, weight: 700)
#show heading.where(level: 3): set text(size: 11pt, weight: 700)
#show link: set text(fill: teal-deep)
#show raw.where(block: true): it => block(
  width: 100%,
  fill: rgb("#F3F6F8"),
  stroke: 0.4pt + line,
  inset: 8pt,
  radius: 3pt,
  breakable: true,
  text(size: 8pt, it),
)
#show raw.where(block: false): it => box(
  fill: rgb("#F3F6F8"),
  inset: (x: 3pt, y: 1pt),
  radius: 2pt,
  text(size: 8.2pt, it),
)

#let header-body = context {
  if counter(page).get().first() > 1 {
    set text(size: 8pt, fill: muted)
    grid(
      columns: (1fr, 1fr),
      [DevOps 解决方案系列 · 第 4 册],
      align(right)[GitOps 与渐进发布],
    )
    block(width: 100%, height: 0.6pt, fill: line)
  }
}
#let footer-body = context {
  if counter(page).get().first() > 1 {
    set text(size: 8pt, fill: muted)
    block(width: 100%, height: 0.6pt, fill: line)
    v(3pt)
    grid(
      columns: (1.4fr, 0.6fr, 1.4fr),
      [Haitao Pan],
      align(center, counter(page).display("1")),
      align(right)[XWork Technologies LLC 服务支持],
    )
  }
}

#set page(
  paper: "a4",
  margin: (top: 18mm, bottom: 18mm, left: 16.5mm, right: 16.5mm),
  fill: paper,
  header: header-body,
  footer: footer-body,
)

// ===================== Cover =====================
#page(
  margin: 0pt,
  header: none,
  footer: none,
  fill: paper,
  {
    block(width: 100%, height: 38mm, fill: navy, inset: (left: 18mm, right: 18mm, top: 12mm), {
      set text(fill: white)
      text(size: 10pt, tracking: 1.2pt, weight: 600)[DEVOPS 解决方案系列]
      v(3mm)
      text(size: 13pt, weight: 700)[第 4 册　CD 与渐进发布]
    })
    block(width: 100%, height: 3mm, fill: teal)
    pad(x: 18mm, y: 16mm, {
      text(size: 11pt, fill: teal, weight: 700, tracking: 0.6pt)[SOLUTION GUIDE　v1.1]
      v(8mm)
      text(size: 26pt, fill: navy, weight: 800, font: ("IBM Plex Sans", "Noto Sans CJK SC"))[GitOps 与渐进发布]
      v(3mm)
      text(size: 26pt, fill: navy, weight: 800)[解决方案]
      v(8mm)
      text(size: 12pt, fill: navy-2, weight: 600)[Doco-CD 容器主机　/　ansible-pull 非容器主机　/　Flux + Flagger Kubernetes]
      v(5mm)
      text(size: 10.5pt, fill: muted)[先按运行时选择路径：Compose/Swarm 用 Doco-CD，非容器 systemd 主机用 ansible-pull，Kubernetes 渐进发布用 Flux + Flagger。三条路径可以并存，但不能当成同一条链；也不要把 ansible-pull 写成持续协调或自动灰度。]
      v(12mm)
      grid(
        columns: (1fr, 1fr),
        column-gutter: 10mm,
        row-gutter: 3mm,
        text(size: 9.5pt, fill: muted)[作者], text(size: 9.5pt, fill: muted)[服务支持],
        text(size: 12pt, weight: 700, fill: navy)[Haitao Pan], text(size: 12pt, weight: 700, fill: navy)[XWork Technologies LLC],
        text(size: 9.5pt, fill: muted)[版本与日期], text(size: 9.5pt, fill: muted)[形态],
        text(size: 11pt, fill: ink)[v1.1　·　2026-11-22（Asia/Shanghai）], text(size: 11pt, fill: ink)[中文 A4 竖版 PDF],
      )
      v(1fr)
      block(width: 100%, fill: soft-navy, stroke: 0.6pt + navy, inset: 10pt, radius: 3pt, {
        set text(size: 8.4pt, fill: ink)
        text(weight: 700, fill: navy)[本册固定的材料版本]
        v(4pt)
        [知识库 `ai-workspace-services/knowledge` main　`4caf841d5e864c6f98f22750dd48a6e22003420c`\
        历史素材库 `haitaopanhq/documents` main　`b3bc0ae0afa3c64a5b6a244ca2144ab7679f0e1b`\
        官方 Doco-CD `kimdre/doco-cd` main　`8d8a3a5d4421016028d8feb8de33bef7779fd887`\（查阅日文档示例镜像 `0.136.0`）\
        官方 Flagger `fluxcd/flagger` main　`2a102257913e7267b229e3d8fd36c1a77dc96f6e`\
        官方 Ansible Community Documentation　查阅日 2026-11-22（Asia/Shanghai）\
        （`ansible-pull` CLI 与 Playbook 导论）]
      })
      v(8mm)
      text(size: 8pt, fill: muted)[示例配置均为模板，未在本环境执行。本文不是现网验收报告，也不上传外部仓库。]
    })
  },
)

// ===================== Front matter =====================
#heading(numbering: none, outlined: true)[版本说明与阅读约定]
#v(2mm)

本册只讲 *持续交付与渐进发布*。与第 1 册（IaC 云资源 / DNS / State / CMDB）、第 2 册（GitLab DevOps）、第 3 册（Gitea DevOps）的边界是：本册承认 CI 是上游契约，但*不重复*整套流水线教程。GitLab 与 Gitea 在此只作为 Doco-CD / Flux / ansible-pull 可拉取的 Git 提供者，以及“CI 构建、推制品、更新声明”的入口。

*核心结论先写在前面：*

- *Doco-CD 不是 Argo CD。* 官方全称是 Docker Compose Continuous Deployment，定位为 Docker 主机上的轻量 GitOps 对账工具，可部署 Compose 项目与 Swarm 栈。知识库里的实际用法也是主机端控制器，配置名为 `.doco-cd.*.yml`，与 Kubernetes 的 Argo CD Application 不是同一套对象。
- *Doco-CD 不能直接接 Flagger。* Flagger 是面向 Kubernetes 工作负载、并依赖受支持的 Mesh / Ingress / Gateway API（蓝绿可退到纯 Kubernetes 网络）的渐进发布控制器。官方 Doco-CD 文档未提供 Flagger 集成。二者不要凑成一条链。
- *ansible-pull 不是持续协调控制器，也不自带灰度或自动回滚。* 官方把它写成由 cron（本册用 systemd timer）调度的“检出仓库再执行 Playbook”，并要求外部锁定防并发。它解决的是非容器 / systemd 主机交付，不能替代 Doco-CD 或 Flagger。
- 因此本册给出 *三条可选择的路径*，并在第 4 章用判断表选择，而不是画一张“全能架构图”。

#callout([v1.1 修订说明], [
相对 v1.0（2026-11-21）：增补路径 C（`ansible-pull`）及其架构图、决策表、验收与清单；封面、来源与失败剧本同步为三条路径。v1.0 PDF 保留不覆盖。本修订未重读历史库全文，也未重做第 1–3 册。ansible-pull 参数以查阅日官方文档为准，文中模板仍未实测。], fill: sand, stroke: navy)

#v(3mm)
#grid(
  columns: (1fr, 1fr),
  column-gutter: 8pt,
  row-gutter: 8pt,
  note-fact[凡标注“事实”的内容，均来自已固定 SHA 的知识库或已读过的历史材料，并避免把旧地址、密钥和内部主机写成可复制步骤。],
  note-official[凡标注“官方能力”的内容，来自查阅日的 Doco-CD、Flux、Flagger 公开文档或已钉 SHA 的上游源码行为，不代表本组织已经上线验收。],
  note-advice[凡标注“设计建议”的内容，是把仓库工程标准与官方能力对齐后的做法，属于方案建议，不是已执行回执。],
  note-pending[知识库 `content/02-iac-devops/fluxcd/` 在钉选 SHA 上只有雷达占位 README，没有可实施的 Flux + Flagger 正文。路径 B 以官方文档为准，本组织是否已在 K3s 上运行该组合，本文不作现网断言。],
)

#v(4mm)
#callout([不要从本文复制的内容], [
历史材料中出现过的主机登录串、内网 API 地址、Vault 实际路径、集群管理令牌获取脚本，一律不收录。hostname 只写逻辑名，不写实际 IP。密钥只保留抽象引用。], fill: soft-warn, stroke: warn)

#pagebreak()
#heading(numbering: none, outlined: true)[目录]
#v(1.5mm)
#block({
  set text(size: 9.3pt)
  set par(leading: 0.52em, justify: false)
  show outline.entry: set block(spacing: 0.28em)
  outline(title: none, indent: 1.1em, depth: 2)
})

// ===================== Ch 1 =====================
#pagebreak()
= 读者与目标

本册面向已经（或即将）拥有一条 CI 流水线，需要把 *运行时发布* 从“登录主机执行”或“流水线末端直接部署”转为 *声明式对账* 的平台工程师、发布负责人与 SRE。读者不需要先成为 Kubernetes 专家，但必须先分清运行时是 *Docker Compose / Swarm*、*非容器 systemd 主机*，还是 *Kubernetes*。

== 本册要解决的问题

- 把 Git 里的期望状态当成唯一发布事实，CI 只负责不可变构件和声明更新。
- 在单机或少量 Docker 主机的 *容器* 场景，用 Doco-CD 做持续对账，并守住与 Playbooks、数据库迁移的职责边界。
- 在非容器、以 systemd 管理的主机场景，用 *ansible-pull* 按计划拉取并执行幂等 Playbook，并自备锁定、钉选、健康检查与前版恢复，而不是指望它自动协调或自动回滚。
- 在 Kubernetes 场景，用 Flux 做拉取协调，用 Flagger 做基于指标的金丝雀或蓝绿；入口与策略必须以官方支持矩阵为准。
- 让“失败中止、自动回滚”只作用于应用版本与流量，不把数据库 migration 误看成可自动回滚。
- 给出可执行的验收、漂移、权限、密钥、审批与排障清单，而不是工具安利。

== 本册明确不覆盖的范围

- 不写 Terraform / 云账号落地的完整 IaC 教程（第 1 册）。
- 不写 GitLab Runner、Gitea Actions 的完整 CI 教程（第 2、3 册），只定义它们必须交给 CD 的契约。
- 不把历史库里的 Argo CD 注册脚本改写成 Doco-CD 或 Flux 步骤。
- 不把 ansible-pull 描述成持续对账、流量灰度或自动回滚能力。
- 不提供未经验证的现网测试数据、错误率基线或“已经全量成功”的指标。
- 文中 YAML、unit 与命令都是 *模板*，未在本环境对真实集群或主机执行。

== 成功标准（读完应能判断）

+ 能用一句话说清 Doco-CD 管理什么、不管理什么。
+ 能按运行时在路径 A / B / C 中作出选择，并写出放弃其他路径的理由。
+ 能列出 CI 允许做和禁止做的动作。
+ 能根据官方矩阵判断某种 Ingress 能不能做加权金丝雀，而不是凭印象。
+ 能在发布评审中区分：应用回退、流量切回、控制器暂停、数据库恢复，四件事情不是同一个按钮。

// ===================== Ch 2 =====================
= 约束与边界

== 工程对象的单一职责

用户工程标准把交付拆成不可互相代替的层。本册只深入 GitOps / CD / 渐进发布，但选择任何路径时都必须遵守同一组边界：

#figure(
  table(
    columns: (0.9fr, 1.6fr, 1.5fr),
    align: left,
    fill: (_, y) => if y == 0 { navy } else if calc.odd(y) { soft-navy } else { white },
    table.header(
      text(fill: white, weight: 700, size: 8.5pt)[层],
      text(fill: white, weight: 700, size: 8.5pt)[权威内容],
      text(fill: white, weight: 700, size: 8.5pt)[本册态度],
    ),
    [配置], [环境、拓扑、镜像引用、发布策略的单一定义], [禁止第二份运行时矩阵],
    [IaC], [云资源、DNS、State、CMDB], [只消费其产出的主机名与清单，不在此展开],
    [GitOps], [声明仓中的期望状态：Flux / Doco-CD 拉取对账，或 ansible-pull 按计划拉取执行], [本册核心],
    [Artifacts], [镜像、Chart、OCI 制品，以 digest 固定], [CI 契约入口],
    [Playbooks], [主机、服务、数据库、目录权限、控制器启停；#linebreak()路径 C 中亦即交付本体], [路径 A/B：前置与有状态变更；#linebreak()路径 C：定时执行对象],
    [Orchestrator], [输入、授权、DAG 派发、回执归集], [不替代 GitOps 对账，也不直连生产写库],
  ),
  caption: [表 1　交付对象分层与本册边界。判断依据来自工程规范与知识库对职责分离的既有表述。],
)

== 运行时约束

知识库 DevSecOps 基线把控制面演进写成从 *单机高配 Compose*（PROD V2）走向 *K3s*（V5 / V6）。组织里还会长期存在 *未容器化、由 systemd 管理* 的主机负载。不能用一套 Kubernetes 渐进发布工具覆盖全部主机，也不能用 Doco-CD 去对账非 Compose 的操作系统状态。

- *路径 A* 的天然约束是：计算与持久状态常在同一台主机上，PostgreSQL 数据目录直接挂在宿主机。对账控制器一旦进入失败重试，就可能和半完成的 schema 变更抢写。
- *路径 B* 的天然约束是：必须先有 Kubernetes，且加权金丝雀还要有官方支持的流量入口；没有 Mesh / Ingress 时，Flagger 只能走蓝绿，不能假装已经做了 5% 流量观察。
- *路径 C* 的天然约束是：没有常驻对账循环。两次 `ansible-pull` 之间的手工漂移不会被自动纠正，除非下一次调度到来（且未用 `--only-if-changed` 跳过）。并发运行需由外部锁定避免；失败恢复必须另写方案。
- hostname 一律使用逻辑名（例如 `web-saas-prod-v2`、`iam-shared-0`），*不写实际 IP*。DNS 与地址由 IaC / CMDB 给出。
- 密钥、DSN、Token 只写抽象引用，例如“环境专属 Vault 契约中的应用密钥”，不写真实路径与版本号。

== 材料约束（避免误认）

#note-fact[
知识库根目录 *没有* `AGENTS.md`（钉选 SHA 上根目录为 README、docs、content 等）。历史素材库 `haitaopanhq/documents` 同样没有 `AGENTS.md`，只有 `CONTRIBUTING.md`。本册不以不存在的 AGENTS 文件作为规范来源。
]

#note-fact[
在 `content/02-iac-devops/` 下，与本册直接相关的目录是 `fluxcd/`（仅占位 README）、`argo-cd/`（雷达占位 + 少量同步/Helm 短文）以及 `cloud-infrastructure-devsecops-baseline/` 中对 *Doco-CD* 主机发布闭环的案例与代际记录。*不存在名为 DocoCD 的独立专题目录。* 检索到的 Doco-CD 正文主要在基线案例与平台运维说明中。
]

历史素材库里有多份 *Argo CD*、GitOps 原则和 CI/CD 选型材料，*没有一份以 Doco-CD 为对象的历史方案或图解*。附录匹配表会逐项说明采用与舍弃，不会把 Argo CD 文案改头换面写成 Doco-CD。

// ===================== Ch 3 =====================
= 架构

本册的架构不是“所有方框连到同一个控制器”，而是 *共同的 CI / 声明上游*，再分出三条互不替代的交付平面。

== 总览：共同上游，三条交付路径

#figure(
  fig-two-paths(),
  caption: [图 1　共同的 GitOps 声明上游，以及不得串联的三条交付路径。],
  kind: image,
)

图 1 要表达的判断是：

- 变化从 Git 进入，不从生产主机“先改后补文档”。
- CI 把不可变制品放到制品库，并把 digest 写进声明；CD 控制器 *拉* 这份声明。
- 路径 A 结束于 Docker 主机上的 Compose / Swarm 对账。
- 路径 B 结束于 Kubernetes 对象协调，以及（如需渐进发布）Flagger 对流量和指标的闭环。
- 路径 C 结束于本机按钉选提交执行的幂等 Playbook；它由 timer 触发，不是常驻对账。
- 主机反向代理、Caddy、操作系统目录不属于 Flagger 的 provider。

== 拉取协调，而不是流水线末端推送

#figure(
  fig-gitops-pull(),
  caption: [图 2　交付分层与“CI 推制品、CD 拉声明”的方向约定。],
  kind: image,
)

#note-official[
Doco-CD 官方起步文档写明：把 Compose 与 `.doco-cd.yml` 放在 Git 仓库中，控制器通过 *轮询或 Webhook* 发现变更，拉取仓库并更新 Docker 主机上的应用，效果接近自己执行 `docker compose up -d`。Flux 则由 Source 控制器获取 Git / OCI / Helm / Bucket 等源，再由 Kustomize 或 Helm 控制器把声明协调到集群。二者都是拉取模型，只是对账目标不同。
]

== 路径内部的控制循环

#figure(
  fig-doco-loop(),
  caption: [图 3　路径 A：Playbooks、GitOps 声明与 Doco-CD 的职责分离。],
  kind: image,
)

#figure(
  fig-flagger-loop(),
  caption: [图 4　路径 B：Flagger 指标判定、中止与回滚边界（应用流量 ≠ 数据库可回滚）。],
  kind: image,
)

#figure(
  fig-ansible-pull(),
  caption: [图 5　路径 C：systemd timer 调度的 ansible-pull。这是计划执行，不是持续对账，也不自带自动回滚。],
  kind: image,
)


= 路径选择：先分叉，再实施

如果运行时是 Docker 主机上的 Compose 或 Swarm，选路径 A。如果运行时是 Kubernetes 并且需要指标驱动的流量渐进，选路径 B。如果运行时是非容器、由 systemd 管理的主机负载，选路径 C（ansible-pull）。*不要*为了“功能齐全”而给 Doco-CD 主机再装一个 Flagger，也不要把 ansible-pull 当成主机版 Flux 或自动灰度工具。

#figure(
  table(
    columns: (0.85fr, 1.15fr, 1.15fr, 1.2fr),
    align: left,
    fill: (_, y) => if y == 0 { navy } else if calc.odd(y) { soft-navy } else { white },
    table.header(
      text(fill: white, weight: 700, size: 7.6pt)[判断问题],
      text(fill: white, weight: 700, size: 7.6pt)[路径 A　Doco-CD],
      text(fill: white, weight: 700, size: 7.6pt)[路径 B　Flux + Flagger],
      text(fill: white, weight: 700, size: 7.6pt)[路径 C　ansible-pull],
    ),
    [运行时是什么？], [Docker Engine + Compose，或官方支持的 Swarm 栈。], [Kubernetes 集群（含 K3s）。Flux 以 CRD 控制器运行。], [非容器负载：systemd 单元、主机软件包与文件。],
    [交付机制？], [常驻控制器按 `.doco-cd.yml` 对账 Compose。], [Flux 拉取并协调集群对象；可选 Flagger。], [systemd timer 触发；flock 后 `ansible-pull` 检出钉选提交并执行。],
    [是否持续协调？], [是：轮询或 Webhook 发现后再次对账。], [是：控制器持续调和声明与集群。], [*否。* 官方定位为计划拉取执行。两次运行之间不会自动收敛。],
    [渐进发布？], [可对账整个项目或用同步窗口；*无* Flagger 加权金丝雀。], [加权金丝雀、A/B 或蓝绿，且必须落在官方矩阵（表 3）内。], [*不自带* 灰度或指标自动切流。降低风险靠分批、窗口与前版恢复。],
    [失败与恢复？], [暂停轮询，声明回到上一 digest 再对账。], [指标失败或无样本则停止升权并回到 primary（失败关闭）。], [须预先写明门禁：停 timer、保留现场、改回上一 pin 再执行。*不是*自动回滚。],
    [有状态与迁移？], [迁移由 Playbooks 独立审批；禁止对账循环兼跑 schema。], [同左。Flagger 回滚不能撤销已执行的 migration。], [同左。定时 Playbook 不得夹带 schema 变更。],
    [与其他路径？], [不与旧 Compose 入口或 ansible-pull 共管同一容器栈。], [不对同一工作负载再叠加手工 apply 或 ansible-pull。], [不管理 Compose 项目或集群对象；不与 A/B 共管同一服务。],
  ),
  caption: [表 2　三条路径选择决策表。判断依据：Doco-CD / Flagger / ansible-pull 官方能力边界，以及知识库主机发布中的职责分离。不要把 Doco-CD 当成集群控制器，不要在无 Mesh/Ingress 时要求 5% 金丝雀，不要把 ansible-pull 写成持续协调或自动回滚。],
)

#block(breakable: false, note-advice[
若一部分服务仍在单机 Compose、一部分是 systemd 主机服务、另一部分已进入 K3s，允许 *按服务* 选择路径，但每个服务只能有一个交付权威。迁移期应先做无损接管规划，而不是同时启动两套控制器或再叠加 ansible-pull。
])

历史面试材料常把“理想栈”写成 GitHub Actions + Argo CD + Argo Rollouts。该判断链里 *CI 与 CD 分离* 的部分可以保留，但本册在 Kubernetes 路径上采用 *Flux + Flagger*，并且 *绝不把其中的 Argo CD 改名为 Doco-CD*。Doco-CD 只覆盖 Docker 主机上的 Compose / Swarm；非容器主机走路径 C，也不要把历史 Ansible 推送手册直接改名为 ansible-pull 方案。

= 最小路径之前：GitOps 原则与 CI 契约

== 单一声明源

- 每个环境的镜像引用、副本或 Compose 服务集合、入口主机名、发布策略，只在 GitOps 声明中出现一次。
- 变更通过评审后的提交进入 `main` 或环境分支，CD 对账 *已合并且已钉住的 SHA / Tag*，而不是对浮动分支作静默快进。
- 密钥、证书、数据库口令不进声明仓。声明里只保留变量名或外部密钥提供者的抽象引用。
- 发现漂移时，先判断是未经授权的手工变更，还是声明尚未同步；再决定“按 Git 收敛”还是“先冻结、再审查”。

#note-fact[
知识库对 Doco-CD 的落地强调：镜像版本记在 GitOps 环境文件中，口令与证书由 Playbooks 从 Vault 注入主机目录；混在一起会出现“改镜像却动到 TLS”或“轮换证书却触发业务发布”。主机绑定挂载必须用绝对路径，因为 Doco-CD 在临时 clone 中使用相对路径会挂出空目录且不一定报错。
]

== CI 只做这些（本册的契约，不是 CI 教程）

不论 CI 跑在 GitHub Actions、GitLab 还是 Gitea，进入本册路径前必须满足：

+ 产出不可变镜像，记录 *manifest digest*，禁止把可变标签（如 `latest`）或 *config digest* 当成运行时镜像引用。
+ 将制品推到受控制品库，并在版本记录中同时保存构建提交、digest 与扫描结果。
+ 通过 PR 更新 GitOps 声明中的镜像引用；生产声明需要评审与环境审批。
+ 使用环境级短期身份（OIDC 等），不把长期生产令牌写进流水线。
+ *禁止* 在 CI 任务里直接对生产执行 `docker compose up`、`kubectl apply`、未授权的 `ansible-playbook` 推送，或未授权的数据库迁移。路径 C 的合法入口是评审后更新钉选提交，由主机上的 timer 拉取执行。

#note-fact[
知识库 PROD V2 恢复案例把“Config Digest 误用为 Manifest Digest”列为故障链的起点之一。应用必须只拉取已固定的 Manifest Digest。这条纪律对路径 A、路径 B 同样有效；路径 C 则应钉选软件包版本或文件校验和，同样禁止把浮动标签当已验收构件。
]

== 审批与晋级

知识库中的发布晋级状态机把 UAT 验证、备份恢复、业务门槛与生产晋级分成不可跳跃的步骤，并强调：数据单向流动，UAT 演练数据不得回灌生产；应用回退不能冒充一次成功的新版本发布。本册沿用该约束：*同一份已验收的不可变构件才能晋级*；任何修复都要生成新的候选版本并重新取证。

= 最小路径 A：Doco-CD 主机 GitOps

== 它实际是什么

#note-official[
官方定义：Doco-CD 是面向 Docker Compose 的持续部署工具，通过 Webhook 或轮询，在 Git 仓库发生变化时自动部署或更新 Compose 项目与 Swarm 栈。官方把它比作“Docker 场景下简单的 Portainer 或 Argo CD 替代”，这里的“替代”仅指 *Docker 主机上的声明式对账*，并不表示它实现了 Argo CD 的 Application、多集群或 Flagger 式流量分割。
]

查阅日官方能力（以 `https://doco.cd/latest/` 为准，仓库钉选 `8d8a3a5d…`）包括：

- Git 提供者：GitHub、GitLab、Gitea、Forgejo、Gogs，以及无 Forge 的纯 Git；Azure DevOps 的 Service Hooks 不受支持，需改用轮询或接收钩子。
- 部署触发：轮询和 / 或 Webhook。
- 目标：Compose 项目；在 Swarm 模式下支持 Swarm 栈。也可用 Docker Contexts 面向多台独立 Docker 主机。
- 配置源：Git 仓库或 OCI 制品。
- 密钥：SOPS 加密，以及包括 OpenBao、云厂商密钥管理、Bitwarden 等在内的外部密钥提供者（完整名单以官方 External Secrets 页为准）。
- 运行控制：时区感知的同步窗口、cron 轮询、通知、Prometheus 指标、部署前后脚本（*不在 Doco-CD 容器内开壳执行*）、REST API 与可选 MCP。

== 知识库中的真实部署形态

#note-fact[
在基线案例与平台说明中，Doco-CD 是 *主机端轻量持续对账控制器*。发布闭环写成：受控维护通道 → Playbooks（选版 / 授权）→ GitOps 声明锁定不可变 Tag / Digest → Doco-CD 轮询对账并拉起容器。出现过的配置命名包括 `.doco-cd.prod-v2.yml`、`compose/web-saas/.doco-cd.yml`、`.doco-cd.zitadel.yaml`。Zitadel 部署入口被固定为 `zitadel_deployment_mode=doco-cd`，并指向官方轮询契约 `https://doco.cd/latest/Poll-Settings/`。验收标准明确：*Doco-CD 自身 healthy 不算验收通过*，必须核对目标 digest 且应用健康，再做业务或协议级验证。
]

建议的最小落地顺序（模板，未执行）：

+ 用 IaC / CMDB 确认目标主机逻辑名，不用 IP 直连作为配置源。
+ 用 Playbooks 准备主机目录、反向代理、抽象密钥文件权限，以及 *单独的* Doco-CD 运行时；不要让剧本直接管理应用容器版本。
+ 在 GitOps 仓加入 `.doco-cd.yml`、`docker-compose.yml` 和按环境拆分的 digest 文件。空值必须失败（例如 `${VAR:?...}`）。
+ 先选择 *轮询* 还是 Webhook。知识库曾为减少新密钥而采用轮询；若改用 Webhook，要把接收端限制在内网或受控入口，并轮换共享密钥。
+ 只对账已评审的 Git 引用。升级通过 GitOps PR 与显式重跑完成，而不是在主机上改运行中的容器。
+ 首次接管已有 Compose 栈前，先阅读官方“Migrating from Docker Compose”，做无损切换计划；禁止新旧两套同时写同一数据目录。

== 官方限制，必须写进发布设计

#note-official[
官方 Known Limitations：已部署项目不能直接改名，因为 Docker 无法更新所需标签，必须新建项目并手工迁移数据。Doco-CD 容器出于安全考虑 *不提供 shell*，部署前后逻辑应使用 init / sidecar 或 Compose lifecycle hooks（hooks 需要足够新的 Compose 版本，且在 Swarm 中不受支持）。官方起步文档还警告：持久数据不要放在仓库工作副本的相对绑定路径里，下一版发布会丢数据；应使用命名卷或宿主机绝对路径。
]

对账语义也与“永远把容器拉起来”不同：无重启策略或 `restart: on-failure` 且已成功退出的服务，不会被当成必须恢复的副本。设计后台任务时要按 Compose 语义区分“一次性任务”和“常驻服务”。

== 路径 A 上的“渐进”能做什么、不能做什么

#note-pending[
公开官方文档与知识库材料都 *没有* 给出 Doco-CD 对接 Flagger 的方法。本册不建议自行拼接。若业务需要加权金丝雀或基于请求指标的自动切流，应把该服务迁到路径 B，而不是给主机控制器增加一套无法编排 Kubernetes 路由对象的“伪金丝雀”。
]

在路径 A，仍然可以把发布风险降下来，但那是 *另一组机制*：

- 镜像不可变，回退 = 声明回到上一 digest，再让控制器对账。
- 用同步窗口限制变更发生在维护时段。
- 先在对等的 UAT 主机用同一构件验收，再晋级生产声明。
- 控制器连续失败时 *暂停轮询*（人工或编排层熔断），避免重试压过迁移或把半残容器反复拉起。
- 主机入口若要做蓝绿，只能作为 *另行设计的流量切换*（例如独立上游或主机名切换），必须单独取证；这不是 Flagger，也不是本册已验收能力。

== 示例配置（模板，未执行）

以下只说明结构，不指向真实仓库、主机或密钥。

```yaml
# .doco-cd.yml  — 模板，未执行
# 官方字段以 https://doco.cd/latest/Deploy-Settings/ 为准
- name: demo-app
  reference: refs/tags/r5
  compose_files:
    - compose/demo-app/docker-compose.yml
  env_files:
    - compose/demo-app/.env.uat
```

```yaml
# docker-compose.yml 片段 — 模板，未执行
services:
  app:
    image: ${APP_IMAGE_DIGEST:?APP_IMAGE_DIGEST must be a manifest digest}
    env_file:
      - /etc/app-prefix/secrets.env   # 由 Playbooks 渲染，不进 Git
    volumes:
      - /var/lib/app-prefix/data:/data   # 绝对路径；禁止 ./data
```



== 轮询、Webhook 与同步窗口

#note-official[
官方起步文档：轮询按间隔检查已配置仓库，*默认约 3 分钟*，优点是 Doco-CD 不必对公网开放入站；远程仓库需要出站访问，本地仓库也可以挂进容器。Webhook 由 Git 提供者在推送后通知，延迟更低，但要保护接收端。也可用 cron 轮询与时区感知的同步窗口，限制变更只能在维护时段发生。
]

#note-fact[
知识库中的 Web SaaS 装配曾选择轮询 GitOps 主分支、间隔 60 秒，并明确“不用 Webhook，少引入一个新密钥”。这是当时的架构选择，不是官方唯一正确值。若改用 Webhook，必须把共享密钥当作密钥轮换对象，接收端不得无鉴权暴露。
]

== 知识库案例中必须保留的教训

这些教训来自已发表的主机升级与恢复复盘，本册只抽取可复用纪律，不把该案例写成可复制的现网操作手册，也不引用其中的主机地址。

- 只使用镜像的 *manifest digest*，不要把 config digest 写进运行引用。
- 对账重试循环一旦与数据库 schema 变更缠在一起，就要 *暂停控制器*，而不是继续“再试一次”。
- 迁移、增量表授权、备份与恢复走 Playbooks，并且需要显式授权；CD 成功不自动等于数据变更成功。
- `/readyz` 一类探针只能证明进程与依赖连通，不能代替登录、权限或账本核对。
- 失败后的修复必须产出 *新的* 不可变候选，不得把“已回退的旧版本”标记成新版本发布成功。

#include "path-c.typ"

= 最小路径 B：Flux CD + Flagger


== Flux 在路径中的位置

#note-official[
Flux 由一组 GitOps Toolkit 控制器组成。与本册相关的是：*Source*（`GitRepository`、`OCIRepository`、`HelmRepository`、`HelmChart`、`Bucket` 等）、*Kustomize*（`Kustomization`）、*Helm*（`HelmRelease`）、*Notification*（Provider / Alert / Receiver），以及可选的镜像自动化（`ImageRepository`、`ImagePolicy`、`ImageUpdateAutomation`）。控制器从源拉取制品或清单，把集群状态向 Git 声明收敛。
]

最小路径建议（模板，未执行）：

+ 在目标集群安装 Flux，使 GitOps 声明仓成为应用与平台附加组件的唯一入口。
+ 用 Source 对象钉住仓库 URL 与 *固定 ref/SHA*，生产不要对浮动 `latest` 做无签收自动快进。
+ 用 Kustomize 或 Helm 控制器交付工作负载、配置与 RBAC；环境差异用叠加或 values，不复制两套互斥真相。
+ 需要渐进发布时，再用 Flux 安装或声明 Flagger 及其所需的 Mesh / Ingress / Gateway API。
+ CI 仍然只更新镜像 digest 或 Chart 版本，不在流水线里 `kubectl rollout`。

#note-pending[
知识库 `content/02-iac-devops/fluxcd/README.md` 在钉选 SHA 上只有一句雷达占位，没有安装手册、集群清单或验收记录。因此路径 B 的步骤来自官方文档与工程规范，*不是* 从该目录“整理出现网做法”。V5 / V6 的 K3s 代际材料证明组织已有 Kubernetes 运行时，但本文不把其默认为已经运行 Flux + Flagger。
]

== Flagger 做什么

#note-official[
Flagger 是 CNCF 毕业项目，也是 Flux 家族的渐进发布工具。它监视目标 Deployment（以及被引用的 ConfigMap / Secret），在变更后逐步切流、查询 SLO，并在失败时回到 primary。分析可以由内置 HTTP 成功率 / 时延、自定义 `MetricTemplate`，以及 pre-rollout / rollout webhook 共同构成。
]

关键纪律：

- 金丝雀与 A/B *需要* 七层流量管理（Mesh 或受支持的 Ingress / Gateway API）。
- 蓝绿可以在没有 Mesh 的情况下，用 Kubernetes L4 网络完成切换；但这不是加权观察。
- 镜像流量（mirroring）只应作用在可幂等的请求上；写请求被复制到 canary 可能造成重复写入。
- `skipAnalysis: true` 会跳过分析并在健康时直接晋级，生产默认禁止。
- Gateway API 的内置成功率 / 时延检查在官方 README 矩阵中为不支持，需要自行提供 Prometheus MetricTemplate。NGINX 的内置 L7 检查同样为不支持。

== 官方策略与入口支持矩阵

下表依据 `fluxcd/flagger` 仓库 `README.md`（main `2a102257913e7267b229e3d8fd36c1a77dc96f6e`）整理。实施前仍应对照 *将要安装的 Flagger 版本* 与 `https://docs.flagger.app/main/usage/deployment-strategies`，因为文档页还单列了 App Mesh、会话亲和及部分镜像能力，可能与 README 表格存在表述差。

#figure(
  table(
    columns: (1.35fr, 0.7fr, 0.55fr, 0.7fr, 0.85fr, 0.7fr),
    align: left,
    fill: (_, y) => if y == 0 { navy } else if calc.odd(y) { soft-navy } else { white },
    table.header(
      text(fill: white, weight: 700, size: 7.6pt)[提供者],
      text(fill: white, weight: 700, size: 7.6pt)[加权金丝雀],
      text(fill: white, weight: 700, size: 7.6pt)[A/B],
      text(fill: white, weight: 700, size: 7.6pt)[蓝绿切换],
      text(fill: white, weight: 700, size: 7.6pt)[蓝绿镜像],
      text(fill: white, weight: 700, size: 7.6pt)[内置 L7 指标],
    ),
    [Istio], [支持], [支持], [支持], [支持], [支持],
    [Linkerd], [支持], [不支持], [支持], [不支持], [支持],
    [Kuma], [支持], [不支持], [支持], [不支持], [支持],
    [Knative], [支持], [不支持], [不支持], [不支持], [不支持],
    [Kubernetes CNI], [不支持], [不支持], [支持], [不支持], [支持],
    [Contour], [支持], [支持], [支持], [—], [支持],
    [Gloo], [支持], [支持], [支持], [—], [支持],
    [NGINX], [支持], [支持], [支持], [—], [不支持],
    [Skipper], [支持], [不支持], [支持], [—], [支持],
    [Traefik], [支持], [不支持], [支持], [—], [支持],
    [Apache APISIX], [支持], [不支持\*], [支持], [—], [支持],
    [Gateway API], [支持（含会话亲和）], [支持], [支持], [不支持\*], [不支持（需模板）],
    [SMI], [支持], [不支持], [支持], [不支持], [不支持（需模板）],
  ),
  caption: [表 3　Flagger 策略与入口支持矩阵（摘自官方 README 钉选 SHA）。标 \* 处：README 的 Ingress 表未给 APISIX A/B；文档页策略列表含 APISIX 金丝雀。Gateway API 镜像能力以将安装版本为准。实施不得扩大表中的“不支持”。],
)

选择规则（真实判断依据，而不是偏好）：

- 只有表中“加权金丝雀 = 支持”的入口，才能把“先切 5% 流量看错误率”写成发布计划。
- 若集群只有普通 Service / CNI，计划必须写成蓝绿，并接受“观察期没有真实比例切流”。
- 若入口是 NGINX 或 Gateway API，不能依赖内置 request-success-rate / request-duration，必须先准备可用的 MetricTemplate 与指标源。
- 本组织若以 Caddy、主机端口或未列入的反向代理作为唯一入口，*不能*宣称已经具备 Flagger 金丝雀能力。

== 指标判定与“无指标则安全失败”

#note-official[
官方文档：分析过程按设定的 interval 检查 SLO，性能跌破阈值将自动回滚。分析会持续到达到最大权重或失败次数阈值。webhook 返回非 2xx 或超时会停止升权重并累加失败计数。若分析期间目标收不到流量，内置检查会以 “no values found for metric …” 失败。
]

上游实现（同一 Flagger SHA 的 `pkg/controller/scheduler_metrics.go`）还表明：初始化时若 Prometheus 或指标模板提供者不可达，会直接报错；运行中查询失败或无样本则 *返回失败、停止推进*，而不是当作“没有数据就算通过”。这与本册要求的“无指标安全失败”一致。

#note-advice[
生产 Canary 必须声明明确的 `threshold`、指标窗口和阈值区间；禁止空分析。人为紧急放行应走变更单，而不是把 `skipAnalysis` 留在默认清单里。指标源本身也要有可用性告警，否则发布会“正确地停住”，但团队会误判为 Flagger 故障。
]

== 示例配置（模板，未执行）

```yaml
# 片段仅示意结构，未执行；字段以官方 Canary CRD 为准
apiVersion: flagger.app/v1beta1
kind: Canary
metadata:
  name: demo-app
  namespace: app-uat
spec:
  provider: gatewayapi:v1
  targetRef:
    apiVersion: apps/v1
    kind: Deployment
    name: demo-app
  progressDeadlineSeconds: 60
  skipAnalysis: false
  service:
    port: 8080
  analysis:
    interval: 1m
    threshold: 5
    maxWeight: 50
    stepWeight: 10
    metrics:
      - name: request-success-rate
        thresholdRange: { min: 99 }
        interval: 1m
      - name: request-duration
        thresholdRange: { max: 500 }
        interval: 1m
```

若 `provider` 选 `gatewayapi:v1`，上面的内置指标名应按官方说明改为 MetricTemplate 引用，否则分析不具备文档所承诺的 L7 检查。具体模板查询必须指向真实可用的指标源，不能把示例 PromQL 直接当生产查询。


官方文档给出金丝雀时间的计算方式（模板理解，未实测）：成功晋级的最小时间，与 `interval`、`maxWeight`、`stepWeight` 相关；失败回滚的时间，则还要加上失败计数达到 `threshold` 所需的迭代。发布单里应写出“最长可承受的分析时间”和“最坏情况下切回 primary 的时间”，并以此反推这三个参数，而不是先写 5%、10% 再去猜要等多久。

== Flux 声明要点（模板，未执行）

```yaml
# 模板，未执行。字段以官方 Flux API 为准。
apiVersion: source.toolkit.fluxcd.io/v1
kind: GitRepository
metadata:
  name: app-declarations
  namespace: flux-system
spec:
  interval: 1m
  url: https://git.example.invalid/org/gitops-declarations.git
  ref:
    commit: "REPLACE_WITH_PINNED_SHA"
---
apiVersion: kustomize.toolkit.fluxcd.io/v1
kind: Kustomization
metadata:
  name: app-uat
  namespace: flux-system
spec:
  interval: 5m
  prune: true
  wait: true
  timeout: 5m
  sourceRef:
    kind: GitRepository
    name: app-declarations
  path: ./apps/demo/uat
```

#note-advice[
`prune: true` 意味着从声明中删除的对象会在集群里被回收，必须先确认路径不会误扫到其他环境。`wait: true` 让依赖链在就绪后再继续，适合先装 Flagger / 入口，再装应用 Canary。镜像自动化控制器可以把仓库里的标签改成新版本，但生产仍建议由 CI 写入 *digest* 并经 PR 晋级，而不是让自动化直接改生产声明。
]

= 安全运维


== 权限

- GitOps 声明仓：生产分支保护、必要评审、禁止未授权强推。
- 路径 A：Doco-CD 只应拥有其管理的 Docker 范围；不要把主机超级权限与业务发布绑成同一长期口令。API、指标端点默认不暴露到公网。
- 路径 B：Flux 与 Flagger 使用最小命名空间权限，避免“一个控制器 cluster-admin 管所有环境”。环境隔离优先分集群或至少分命名空间与 RBAC。
- 路径 C：检出凭据只读、仅能访问该 Playbook 仓；timer 单元以最小必需特权运行包装脚本。不要把可写部署密钥或长期 Vault 口令放进 unit 参数。
- 运维进入主机或集群必须走受控通道与可审计会话，不把生产 SSH 当作日常发布手段。

== 密钥

- 密钥只存在环境专属的秘密管理者中，经短期身份读取，渲染到受控文件或 Kubernetes Secret / 外部密钥对象。
- Git 中即使使用 SOPS，也只提交密文；解密发生在受控运行时，作业结束不留明文。
- 历史材料里出现过环境共用一个密钥树、以及仓库历史中的私钥泄漏。本册的要求是：按环境拆分，泄漏后先轮换再清理历史，不能把“文件已从 main 删除”当成结束。

== 漂移、审批与回退

- 漂移检测：比较声明 HEAD 与运行中对象 / 容器 digest。不一致超过约定时间必须告警。
- 未经授权的手工变更：先停止让控制器静默覆盖（必要时暂停），查清来源，再决定收敛或把变更补回 Git。
- 审批：生产声明合并、首次接管旧栈、数据库迁移、DNS 切流，都是独立授权点，不能被一次“部署成功”带过。
- 回退演练：路径 A 演练“恢复上一 digest 并成功对账”；路径 B 演练“指标失败后门禁阈值触发、流量回到 primary”；路径 C 演练“停 timer、改回上一 pin、带锁重跑并通过健康检查”。三者都要留下回执，但都不等于数据库恢复演练。

== 观测

- 应用 SLO（成功率、时延、饱和度）与发布控制器自身指标要分开。
- 路径 A：采集 Doco-CD 官方 Prometheus 指标，并单独拨测应用就绪与关键只读路径。
- 路径 B：Flagger 分析记录、Ingress / Mesh 指标、应用 RED 指标必须能在同一发布窗口对上。
- 路径 C：记录本轮 pin、检出 SHA、flock 结果、Playbook 退出码与健康检查；timer 漏跑或锁持续占有要告警。
- 缺少业务探针时，`/readyz` 只能证明进程与依赖连通，不能代替登录、权限或账本核对。知识库已明确这一差距。

= 验收、回滚与排障

#figure(
  table(
    columns: (0.7fr, 1.35fr, 1.2fr, 1.15fr),
    align: left,
    fill: (_, y) => if y == 0 { navy } else if calc.odd(y) { soft-navy } else { white },
    table.header(
      text(fill: white, weight: 700, size: 8pt)[关口],
      text(fill: white, weight: 700, size: 8pt)[必须看到的证据],
      text(fill: white, weight: 700, size: 8pt)[失败时怎么做],
      text(fill: white, weight: 700, size: 8pt)[不能当成证据的东西],
    ),
    [构件], [路径 A/B：镜像 manifest digest、构建 SHA、扫描结果，声明已钉住同一 digest。路径 C：已评审的 tag/commit pin、必要的包版本或文件校验和。], [停止晋级；修复后生成 *新的* 候选版本或新的 pin。], [可变标签、Config Digest、浮动 main、只在 CI 日志里出现的临时 ID。],
    [对账或执行], [路径 A/B：控制器已拉取目标 Git SHA，运行中对象或容器匹配声明。路径 C：本轮按 pin 检出（必要时签名校验通过），幂等 Playbook 完成，flock 无交错。], [路径 A/B 暂停控制器。路径 C 停止 timer、保留检出与日志，禁止 `-f/--force`。], [“控制器进程在跑”、timer 仍 enabled，或“上次是绿的”。],
    [流量、健康与 SLO], [路径 B：分析窗口内指标在阈值内，或蓝绿观察完成。路径 A：应用健康且拨测通过。路径 C：预先定义的健康检查通过。], [路径 B 达失败阈值则切回 primary。路径 A 回退上一 digest 并必要时暂停轮询。路径 C 按书面方案改回上一 pin 再执行并复检。], [没有指标样本却判定成功；跳过分析的全量；把 Playbook 退出码 0 当成业务可用。],
    [业务验收], [环境内真实用户路径、权限保留、只读或沙箱业务核对。], [保活旧版本；新版本不得标记为已发布成功。], [仅 `/readyz`、`/api/ping` 或绿色流水线。],
    [有状态], [迁移前备份 / 快照标识；迁移由独立授权执行；目标 schema 与构件绑定。], [按数据状态机恢复或保留源库；*不要*让 CD 回滚去“撤销 SQL”。], [“应用回滚成功”被写成“数据已恢复”。],
    [观察窗口], [发布记录含开始/结束时间、digest、指标链接、审批人。], [窗口内恶化则执行预定回退，再重开观察。], [未记录窗口的口头确认。],
  ),
  caption: [表 4　验收与回滚清单。判断依据：知识库不可变构件与晋级状态机，以及 Flagger / Doco-CD / ansible-pull 官方行为。各项默认未完成，需在实际发布中取证。路径 C 的恢复是书面门禁，不是自动回滚。],
)

== 排障顺序（先分类，再动手）

+ *假绿*：流水线或控制器显示成功，但运行 digest / pin 与声明不一致，或健康检查未覆盖业务。回到表 4 的“不能当成证据”。
+ *对账或执行失败*：先看 Git 可达、引用是否存在、权限、Compose / 清单 / Playbook 语法，再看主机磁盘与制品拉取。路径 A 还要怀疑相对路径绑定造成的空目录。路径 C 还要看 flock、`--verify-commit` 与 pin 文件。
+ *循环重试*：若与迁移或数据盘有关，立即暂停控制器或 timer，隔离写入，不要加 `--force` 清状态或强行执行过期副本。
+ *渐进中止*：查指标源是否在线、是否无流量、webhook 是否非 2xx、工作负载是否不健康。中止本身可能是正确的安全失败。
+ *入口不支持*：若计划是金丝雀但 provider 不在表 3 的支持格，应改计划，而不是调大超时指望它“最终会切流”。
+ *路径 C 调度异常*：timer 漏跑、锁长时间占有或对浮动分支快进，都按发布设计失败处理，而不是再开一个并行 `ansible-pull`。

== 回滚不是一件事

把回滚拆开写进发布单：

- 应用构件回退：声明回到旧 digest 或旧 pin，再对账或再执行。
- 流量回退：Flagger 将权重收回 primary，或入口切回旧上游。路径 C 无此项自动能力。
- 控制器或调度暂停：停止继续发布、重试或 timer。
- 数据恢复：独立备份、隔离恢复、审批与重验，遵循单向数据流。

四者可以组合，但不能互相替代。


== 三条路径的失败剧本（用于演练，不是现网记录）

下列剧本用于桌面推演或非生产演练。数字阈值只是占位，必须换成服务自己的 SLO。

*路径 A：对账失败且疑似碰上迁移。* 现象是新 digest 的容器反复退出，数据库处于脏状态。动作：立即暂停 Doco-CD 轮询；停止业务写入；保留数据目录与备份标识；用 Playbooks 或受控会话诊断，*禁止* 用强制清理抹掉 dirty 状态；应用若需恢复服务，声明回到上一已验收 digest 再对账；数据修复按独立状态机走。退出标准：控制器仍暂停或已恢复轮询但不再指向失败候选，数据状态有书面结论。

*路径 A：控制器显示成功但业务不通。* 先核对运行中镜像是不是声明里的 manifest digest，再看绝对路径挂载是否指到空目录，再看密钥文件是否由 Playbooks 写到预期位置且权限正确。Doco-CD healthy 不能结束这次排障。

*路径 B：分析中 Prometheus 不可用。* 期望看到升权重停止，失败计数增加，达到阈值后切回 primary。若仍然继续晋级，视为发布设计失败（例如误开 `skipAnalysis`，或根本没有配置指标）。

*路径 B：Canary 收不到流量。* 官方行为是内置指标以 no values 失败。应检查路由、provider 是否支持当前策略、以及测试流量是否打到 canary 服务。不要为了“让它变绿”而删掉指标。

*共同：发现声明与运行不一致。* 先冻结自动收敛，查清是手工变更、错误的 Git 引用，还是对账权限不足，再决定按 Git 收回或把合法变更补回声明。


*路径 C：仓库未能更新却继续执行。* 若生产打开了 `-f/--force`，可能在克隆失败后对不确定副本跑 Playbook。动作：禁止该参数；停止 timer；核对网络、只读凭据与 pin；在未确认检出前不重跑。退出标准：本轮被门禁拦住，现场日志保留。

*路径 C：Playbook 成功但健康检查失败。* 不要把退出码 0 写成发布成功。停止 timer，保留检出，将 pin 改回上一已验收提交，带 flock 再执行并复检。若前版恢复也失败，升级为事故，不循环快进新提交。退出标准：服务回到已验收 pin，或事故单已接管。

*路径 C：两次运行交错。* 官方已声明 CLI 不得与自身并发。若未使用 flock 或锁失效，立即停止 timer，检查是否有残留进程，补上 `-n` 锁后再恢复调度。

== 声明如何跨环境晋级

环境晋级改的是 *同一构件在不同声明路径中的引用*，不是重新构建，也不是把 UAT 数据拷进生产。

建议的声明布局（模板，未执行）：

```text
gitops-declarations/
  apps/demo/
    base/                 # 非敏感默认
    sit/.image.yaml       # 仅 sit digest
    uat/.image.yaml
    prod/.image.yaml
```

规则：

- SIT、UAT、PROD 使用不同的声明路径或叠加层，互不共用同一份可写环境文件。
- 只有在上一环境完成表 4 所列证据后，才把 *同一个 manifest digest* 写入下一环境的声明并走该环境的评审。
- 生产声明的合并是独立授权，不能因为 UAT 自动化已绿就自动快进。
- 回退时只改对应环境的 digest 引用，不把其他环境“连带回退”。
- 主机名从 IaC / CMDB 来，声明里写逻辑主机名或已发布的服务名，不写 IP。

路径 A 的晋级，通常是更新 `.env.<env>` 中的 digest 并合并到 Doco-CD 所跟踪的引用。路径 B 的晋级，通常是更新对应 overlay 中的镜像字段，由 Flux 协调，再由 Flagger 决定是否渐进切流。路径 C 的晋级，是把下一环境的 pin 改为 *同一份已验收提交*（或该环境目录中已评审的等效 pin），由目标主机 timer 拉取执行，而不是在生产重建或由 CI 直接推送。

== 常见反模式

- *把 Doco-CD 叫成 Argo CD，或把 Argo CD 教程改名后当本册步骤。* 二者运行时、对象模型和流量能力都不同。
- *给 Compose 主机“顺便装上 Flagger”。* Flagger 没有这条官方集成。
- *CI 直接在生产执行 compose / kubectl / ansible-playbook 推送。* 这会破坏单一声明源，并使回退失去 Git 记录。
- *把 ansible-pull 写成持续协调、灰度或自动回滚。* 官方能力是计划拉取并执行；并发要靠外部锁定，恢复要靠书面门禁。
- *生产默认打开 `--force`，或对浮动 main 做 ansible-pull。* 前者可能在仓库未更新时仍执行，后者使回退失去确定提交。
- *ansible-pull 与 Doco-CD / Flux 共管同一运行时对象。*
- *使用 latest 或可变标签当生产引用。* 回退将无法指向确定构件。
- *相对路径绑定持久数据。* 下一次 Doco-CD 对账可能挂到空目录。
- *两套控制器同时管同一栈。* 知识库明确禁止旧 Compose 入口与 Doco-CD 并行管理同一应用。
- *无指标或 skipAnalysis 的生产金丝雀。* 这只是换了一种全量发布。
- *把入口不在表 3 中的代理当成已支持加权切流。*
- *用应用回滚代替数据库恢复，或在对账循环里做 schema 变更。*
- *以控制器健康检查结束验收。*


== 发布单最小字段

每一次生产发布或回退，至少记录下列字段。没有这些字段的“已完成”不能进入下一次晋级。

#figure(
  table(
    columns: (0.85fr, 2.15fr),
    align: left,
    fill: (_, y) => if y == 0 { navy } else if calc.odd(y) { soft-navy } else { white },
    table.header(
      text(fill: white, weight: 700, size: 8.5pt)[字段],
      text(fill: white, weight: 700, size: 8.5pt)[要求],
    ),
    [服务与环境], [逻辑服务名、目标环境（sit / uat / prod），以及路径 A、B 或 C。],
    [声明引用], [GitOps 或 Playbook 仓库、已合并 SHA 或 Tag、声明路径；路径 C 还要写主机 pin。],
    [构件], [路径 A/B：镜像或 Chart 的 manifest digest。路径 C：钉选提交与包/文件校验和。禁止只写可变标签。],
    [入口与策略], [路径 B 必须写明 Flagger provider、策略，以及是否需要 MetricTemplate。路径 C 写明 timer 间隔、锁定方式，并写“无自动灰度”。],
    [指标与门槛], [SLO 指标名、窗口、阈值、失败次数；或写明路径 A/C 不使用 Flagger，以及路径 C 的健康检查项。],
    [审批], [声明合并、迁移、DNS / 入口切换、路径 C 的 pin 变更等各自的授权记录。],
    [回退预设], [应用 digest/pin 回退、流量切回、控制器或 timer 暂停、数据恢复的预定动作。路径 C 必须附前版恢复步骤。],
    [证据链接], [流水线、对账或执行日志、指标查询、拨测与观察窗口的起止时间。禁止写入密钥或真实 Vault 路径。],
  ),
  caption: [表 4A　发布单最小字段。这是设计建议，用于补足表 4 的取证要求。],
)

= 落地清单




按顺序执行，缺回执不进入下一步。本清单是实施建议，不是已经完成的状态。

*共同前置*

- [ ] 确认每个目标服务的运行时（Compose 主机、非容器 systemd 主机，或 Kubernetes），并填写表 2 的选择理由。
- [ ] CI 已能产出并保存不可变构件标识（manifest digest 或路径 C 的钉选提交 / 校验和），声明更新走 PR，生产有评审。
- [ ] 密钥已迁出 Git，按环境拆分，仅通过抽象引用注入。
- [ ] hostname、DNS、CMDB 来自 IaC 产出，配置中不写实际 IP。
- [ ] 发布单区分应用回退、流量回退、控制器暂停、数据恢复。

*路径 A（Doco-CD）*

- [ ] 阅读官方 Getting Started、Known Limitations、Poll Settings、Deploy Settings。
- [ ] 声明仓包含 `.doco-cd.yml`、Compose、digest 文件；相对路径持久盘已排除。
- [ ] Playbooks 只负责主机秘密、目录、入口和控制器生命周期。
- [ ] 明确轮询或 Webhook，以及失败时如何暂停。
- [ ] 验收不以 Doco-CD healthy 为通过条件。
- [ ] 旧 Compose 栈的接管计划已单独评审，不会双管同一数据目录。
- [ ] 已演练：将声明回退到上一 digest 后，运行中容器回到该 digest。

*路径 C（ansible-pull）*

- [ ] 已阅读查阅日官方 `ansible-pull` CLI 与 Playbook 导论中的并发、参数与幂等说明。
- [ ] 已用 systemd timer 调度 oneshot 服务，并用 `flock -n`（或等效锁）防止并发。
- [ ] 生产 pin 为已评审 tag 或 commit；已理解 `-C` 是 checkout 而 `--check` 才是检查模式。
- [ ] 已决定是否使用 `--verify-commit`、`--clean`；生产默认关闭 `-f/--force` 与盲目的 `--only-if-changed`。
- [ ] 仓库凭据只读、最小权限；密钥与 Vault 引用为抽象路径，不进 Git。
- [ ] Playbook 按幂等编写，不在定时路径中做 schema 迁移。
- [ ] 已定义健康检查，以及失败时停 timer、改回上一 pin、带锁重跑的书面恢复步骤，并已演练。
- [ ] 未与 Doco-CD 或 Flux 共管同一运行时对象。

*路径 B（Flux + Flagger）*

- [ ] 阅读官方 Flux 组件说明与 Flagger 策略 / 指标 / 安装文档。
- [ ] Source 钉住 SHA 或发布 Tag；Kustomize / Helm 为唯一集群入口。
- [ ] 对照表 3 选定 provider 与策略，并记录不支持的能力。
- [ ] 指标源可用；Gateway API / NGINX 等已准备 MetricTemplate（如需要）。
- [ ] `skipAnalysis` 在生产为 false；失败阈值与窗口已写入声明。
- [ ] 已在非生产演练：指标失败或无样本时停止升权重并回到 primary。
- [ ] 有状态变更不放进 Canary 的自动路径。

*共同收尾*

- [ ] 观测同时覆盖控制器与应用 SLO，缺指标即告警。
- [ ] 漂移告警已接通。
- [ ] 本册示例配置如需落地，必须换成环境真实值并重新评审，不能直接执行。

= 来源、限制与历史素材匹配表

== 本册使用的主要来源（均固定版本）

#figure(
  table(
    columns: (1.15fr, 1.35fr, 1.5fr),
    align: left,
    fill: (_, y) => if y == 0 { navy } else if calc.odd(y) { soft-navy } else { white },
    table.header(
      text(fill: white, weight: 700, size: 8pt)[来源],
      text(fill: white, weight: 700, size: 8pt)[固定版本],
      text(fill: white, weight: 700, size: 8pt)[本册如何使用],
    ),
    text(size: 8pt)[知识库 ai-workspace-services/knowledge],
    text(size: 7.4pt)[main SHA#linebreak()4caf841d5e864c6f98#linebreak()f22750dd48a6e22003420c#linebreak()2026-11-21 08:19（Asia/Shanghai）],
    text(size: 8pt)[02-iac-devops 基线案例、Doco-CD 主机闭环、不可变构件、晋级状态机、fluxcd 占位事实。该库无 AGENTS.md。],
    text(size: 8pt)[历史素材库 haitaopanhq/documents],
    text(size: 7.4pt)[main SHA#linebreak()b3bc0ae0afa3c64a5b#linebreak()6a244ca2144ab7679f0e1b#linebreak()2026-08-20 19:59（Asia/Shanghai）],
    text(size: 8pt)[只匹配本册主题并已实际阅读的文件，见下表。无 AGENTS.md，无 Doco-CD 专题。],
    text(size: 8pt)[官方 Doco-CD kimdre/doco-cd 与 doco.cd/latest],
    text(size: 7.4pt)[main SHA#linebreak()8d8a3a5d4421016028#linebreak()d8feb8de33bef7779fd887#linebreak()文档查阅日 2026-11-21],
    text(size: 8pt)[名称、能力、限制、轮询或 Webhook、密钥与持久盘约束。文档示例镜像写作 0.136.0。],
    text(size: 8pt)[官方 Flux 组件文档],
    text(size: 7.4pt)[fluxcd.io/flux/components/#linebreak()查阅日 2026-11-21],
    text(size: 8pt)[Source、Kustomize、Helm、Notification、镜像自动化的职责划分。],
    text(size: 8pt)[官方 Flagger fluxcd/flagger 与 docs.flagger.app],
    text(size: 7.4pt)[main SHA#linebreak()2a102257913e7267b2#linebreak()29e3d8fd36c1a77dc96f6e#linebreak()文档查阅日 2026-11-21],
    text(size: 8pt)[策略矩阵、分析循环、指标与失败行为、CRD 示例结构。],
    text(size: 8pt)[官方 Ansible Community Documentation],
    text(size: 7.4pt)[查阅日 2026-11-22（Asia/Shanghai）#linebreak()docs.ansible.com/projects/ansible/latest/cli/ansible-pull.html#linebreak()及 Playbook 导论],
    text(size: 8pt)[ansible-pull 参数与并发限制、默认 Playbook 查找、幂等与 check mode。查阅日维护页列 14.x 为 Current-Latest（core 2.21）；实施以本机版本再核。],
  ),
  caption: [表 5　本册引用的仓库与官方文档版本。所有仓库链接在引用时应使用上述 SHA，而不是浮动的 main 页面。],
)

知识库中实际用到的路径包括（均相对该仓钉选 SHA）：

- `content/02-iac-devops/fluxcd/README.md`（占位）
- `content/02-iac-devops/argo-cd/README.md`（占位；仅用于说明 Argo CD 与 Doco-CD 并列存在、不可互换）
- `content/02-iac-devops/cloud-infrastructure-devsecops-baseline/README.md` 及 `09`、`12`、`13` 等代际与状态机文档
- `docs/reference/platform-ops-toolkit/10-tasks-archive/2026-07-24-web-saas-uat-session-summary.md`
- `docs/reference/platform-ops-toolkit/04-security-vault-and-iam/howto/zitadel-server.md`

上述平台说明中的真实地址、Vault 实路径与登录方式已被刻意省略。

== 历史库匹配表（只列入已读且与本册主题相关的文件）

#block(breakable: false, {
  set par(justify: false)
  [历史文件的永久链接按下列形式构造，把 `<path>` 换成表中路径：]
  v(2pt)
  text(size: 7.6pt, raw("https://github.com/haitaopanhq/documents/blob/b3bc0ae0afa3c64a5b6a244ca2144ab7679f0e1b/<path>"))
})

#figure(
  table(
    columns: (1.2fr, 0.52fr, 1.14fr, 1.14fr),
    align: left,
    fill: (_, y) => if y == 0 { navy } else if calc.odd(y) { soft-navy } else { white },
    table.header(
      text(fill: white, weight: 700, size: 7.6pt)[历史文件与主题],
      text(fill: white, weight: 700, size: 7.6pt)[进入章节],
      text(fill: white, weight: 700, size: 7.6pt)[采用的内容],
      text(fill: white, weight: 700, size: 7.6pt)[需更新或舍弃],
    ),
    [（整库检索）无 Doco-CD / doco-cd 专题或图解], [第 2 章、附录], [结论本身：历史库 *没有* Doco-CD 直接材料，本册改以知识库实践 + 官方文档为准。], [不得用 Argo CD 章节填补这个空缺。],
    [`Observability/CN/chapters/Grafana-12-GitOps.md`　Grafana 作为代码], [第 5、9 章], [唯一事实源、生产只读、密钥不进仓库、漂移与同步失败要观测、用 Git 回退。], [对象是仪表盘 Provisioning，不是应用 CD；systemd 定时 `git pull` 不是 Doco-CD、Flux，也不是完整的 ansible-pull 方案（缺 flock、钉选校验与恢复门禁）；文中内网示例地址不采用。],
    [`interview-qa/EN/chapters/4-1-cicd-and-gitops.md`　GitOps 与渐进发布要点], [第 4、5、8 章], [Git 存期望状态、由 agent 对账；蓝绿 / 金丝雀的概念区分；CI/CD 过程要可观测。], [例题大量使用 Argo CD、Argo Rollouts、Istio，不得改写成 Doco-CD 或未经验证的 Flagger 实例；Jenkins 条目不进入本册步骤。],
    [`interview-qa/CN/devops/DevOps-Interview-Guide-From-Jenkins-to-ArgoCD.md`　工具选型], [第 4、5 章], [按规模与治理选型，不按 logo；CI 构建推镜像，CD 负责 Git 对账与回滚。], [文中“理想栈”是 Argo CD + Rollouts。本册 Kubernetes 路径改为 Flux + Flagger，并明确 Argo CD ≠ Doco-CD。],
    [`Linux-K8S-OPS/CN/chapters/12-From-IAC-to-DecOPS.md`　DevOps 分层与灰度], [第 1、9 章], [可重复、可验证、可回滚；CI/CD、IaC、观测、安全分层；灰度要有 SLO 兜底。], [Flux / Argo 仅被点名，无实施细节，无 Flagger 矩阵，无 Doco-CD。原 Mermaid 总图已按双路径重绘，不原样搬入。],
    [`Linux-K8S-OPS/CN/chapters/06-CICD.md`#linebreak()把 K3s 注册到 Argo CD], [附录（仅记录）], [无步骤或脚本被采用。], [整篇舍弃：对象是 Argo CD；含历史 API/主机信息与过于宽泛的集群权限；旧版 ServiceAccount token 取法已过时。],
    [`Cloud-Neutral/CN/chapters/02-Practice/2.2-Deploying-with-K8s-and-Terraform.md`　K8s + Terraform], [第 2 章边界], [Helm / Kustomize 可作为 Kubernetes 声明格式——仅作提示。], [仍是草稿，主体属于第 1 册，无 CD / Flagger 内容。],
    [`LandingZone/chapters/07-automation-cicd.md`　Terraform 流水线与密钥], [第 9 章], [密钥不进仓库、OIDC / 临时凭证、生产需审批。], [正文大量 TODO，主体是 IaC 流水线，不是 Doco-CD / Flux / Flagger。],
    [`cloud-neutral-reference/08-iac-ansible-gitops/README.md`、`09-ci-cd-release-upgrade/README.md`、`14-full-lifecycle/14.1-deploy-patterns/README.md`], [附录], [无正文可采。], [只有标题与空模板，不作为方案来源。],
  ),
  caption: [表 6　历史素材匹配表。只列出已阅读且与 Doco-CD / Flux / GitOps / Flagger / 渐进发布相关的文件；未读文件不列入“已采用”。v1.1 未重读历史库全文，仅因插入路径 C 调整了章节号，并注明定时 git pull 不等于 ansible-pull 完整方案。],
)

== 明确限制

- 本册是解决方案与实施框架，不是某一生产环境的验收报告，也未执行文中模板。
- 未在本环境对 Doco-CD、Flux、Flagger 或 ansible-pull 做安装测试，故不给出现网耗时、错误率或容量数字。文中 systemd unit 与包装脚本均为未执行模板。
- 官方能力以查阅日文档与钉选 SHA 为准；升级版本后必须重核表 3、Doco-CD 限制页与 ansible-pull CLI 参数。
- 知识库仍有 Argo CD 短文，本册不把它列为推荐路径，更不会写成 Doco-CD。
- v1.1 只增补本册路径 C，未重读历史库全文，也未改动第 1–3 册。
- 未向 GitHub、Drive 或其他外部位置发布本 PDF。

知识库材料的永久链接同样钉在本册封面与表 5 的 SHA 上，形式为：

#block({
  set par(justify: false)
  text(size: 7.6pt, raw("https://github.com/ai-workspace-services/knowledge/blob/4caf841d5e864c6f98f22750dd48a6e22003420c/<path>"))
})

若上游文档或仓库更新，应新出修订版并更换钉选 SHA，而不是默默按浮动 main 重写结论。

#v(8mm)
#align(center, block(width: 90%, {
  set text(fill: muted, size: 9pt)
  [— 第 4 册结束 —\
  Haitao Pan　·　XWork Technologies LLC 服务支持　·　2026-11-22]
}))
