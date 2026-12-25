#import "theme.typ": *

#let fig-caption(n, title) = text(size: 8.5pt, fill: muted)[图 #n　#title]

#let box-card(title, body, width: 100%, fill: soft-navy, stroke: navy, title-fill: navy) = block(
  width: width,
  fill: fill,
  stroke: 0.7pt + stroke,
  radius: 4pt,
  clip: true,
  {
    block(width: 100%, fill: title-fill, inset: (x: 7pt, y: 5pt),
      text(fill: white, weight: 700, size: 8.2pt, title))
    block(inset: (x: 7pt, y: 6pt), text(size: 7.8pt, fill: ink, body))
  },
)

#let arrow-right = text(fill: teal, weight: 700, size: 11pt)[→]
#let arrow-down = align(center, text(fill: teal, weight: 700, size: 11pt)[↓])

// Figure 1: two delivery paths
#let fig-two-paths() = block(width: 100%, {
  box-card(
    [共同上游：CI 只构建，不直接改运行时],
    [代码仓库提交 → CI 编译、测试、扫描 → 推送不可变制品（容器 digest，或路径 C 所需的已钉选包/文件校验和）→ 仅更新声明并经评审合并。CI 不在生产执行 compose up、kubectl apply 或未经门禁的 ansible-playbook 推送。],
    width: 100%,
    fill: sand,
    stroke: navy-2,
    title-fill: navy,
  )
  arrow-down
  box-card(
    [GitOps 声明仓（单一期望状态）],
    [应用清单、Compose、镜像 digest、环境覆盖、Flagger Canary、Doco-CD 配置，或路径 C 的主机 Playbook 与钉选提交。密钥与连接串不进仓库，只保留抽象引用。],
    width: 100%,
    fill: soft-teal,
    stroke: teal,
    title-fill: teal,
  )
  arrow-down
  grid(
    columns: (1fr, 8pt, 1fr),
    column-gutter: 0pt,
    box-card(
      [路径 A　主机 Docker Compose],
      [
        控制器：*Doco-CD*（kimdre/doco-cd，Docker Compose / Swarm GitOps）。\
        机制：轮询或 Webhook 拉取声明，按 `.doco-cd.yml` 对账 Compose 项目，效果接近 `docker compose up -d`。\
        入口：主机反向代理（如 Caddy），*不是* Flagger 提供者。\
        渐进发布：官方未提供与 Flagger 的集成。回退靠声明回退到上一 digest 并再对账。\
        数据库迁移：Playbooks 独立授权，禁止对账重试循环兼做 schema 变更。
      ],
      fill: soft-navy,
      stroke: navy,
      title-fill: navy,
    ),
    [],
    box-card(
      [路径 B　Kubernetes + Flux + Flagger],
      [
        控制器：Flux Source / Kustomize / Helm 拉取并协调集群对象。\
        渐进发布：*Flagger* 按官方策略与流量入口矩阵做金丝雀、A/B 或蓝绿，并用指标判定晋级或中止。\
        前提：目标是 Kubernetes；加权金丝雀需要受支持的 Service Mesh 或 Ingress / Gateway API。\
        纯 `kubernetes` 提供者只支持蓝绿，不做加权分流。\
        无指标或查询失败应中止推进，不得“跳过分析直接全量”。
      ],
      fill: soft-teal,
      stroke: teal,
      title-fill: teal-deep,
    ),
  )
  v(6pt)
  box-card(
    [路径 C　非容器 / systemd 主机（ansible-pull）],
    [
      机制：由 *systemd timer* 调度，经 *flock* 防并发后执行 `ansible-pull`：从 Git 检出 *已钉选* 的 tag/commit，再在本机跑幂等 Playbook。      官方定位：把推送架构反转为节点拉取；文档写明用 cron（本册用 systemd timer 等价调度），且 *CLI 本身不能并发*，必须外部调度和/或锁定。      *不是* 持续协调控制器，*不自带* 加权金丝雀、流量灰度或自动回滚。失败后按预先写明的前版恢复方案与门禁处理。      边界：面向 systemd 单元、主机软件包与文件等非容器负载；不要与 Doco-CD 或 Flux 共管同一运行时对象。
    ],
    fill: soft-warn,
    stroke: warn,
    title-fill: warn,
  )
  v(4pt)
  text(size: 7.6pt, fill: muted)[三条路径可以在同一组织按服务并存，但每个服务只能有一个交付权威。不要把同一应用同时交给 Doco-CD 与手工 Compose 双管，不要把 Flagger 接到 Doco-CD 或 ansible-pull 链路上，也不要把 ansible-pull 写成“主机上的 Flux”。]
})

// Figure 2: pull-based GitOps and layer contract
#let fig-gitops-pull() = block(width: 100%, {
  grid(
    columns: (1fr, 1fr, 1fr, 1fr, 1fr),
    column-gutter: 5pt,
    box-card([1 配置], [单一定义。拓扑、环境、镜像引用只在一处出现。], fill: sand, stroke: rgb("#8A6D2F"), title-fill: rgb("#8A6D2F")),
    box-card([2 IaC], [云资源、DNS、State、CMDB。不在本册展开实施。], fill: soft-navy, stroke: navy, title-fill: navy),
    box-card([3 GitOps], [Flux / Doco-CD 拉取对账；或 ansible-pull 按计划拉取执行（非持续协调）。], fill: soft-teal, stroke: teal, title-fill: teal),
    box-card([4 Artifacts], [CI 产出不可变镜像、Chart 或 OCI 制品，以 digest 固定。], fill: rgb("#EDE8F5"), stroke: rgb("#5B4B8A"), title-fill: rgb("#5B4B8A")),
    box-card([5 Playbooks], [主机、服务、数据库执行与授权。Orchestrator 只派发并回收据。], fill: soft-warn, stroke: warn, title-fill: warn),
  )
  v(8pt)
  block(width: 100%, stroke: 0.7pt + line, radius: 4pt, inset: 8pt, fill: card, {
    text(weight: 700, size: 8.5pt, fill: navy)[CI 与 CD 的方向]
    v(6pt)
    grid(
      columns: (1fr, auto, 1fr),
      column-gutter: 8pt,
      box-card(
        [CI（推制品，不推运行）],
        [
          • 构建、测试、安全扫描\
          • 推送镜像到制品库，记录 *manifest digest*\
          • 开 PR 更新声明中的镜像引用\
          • 不持有长期生产密钥；用环境级 OIDC / 短期凭证\
          • 不直接登录生产主机改容器
        ],
        width: 100%,
        title-fill: navy,
        stroke: navy,
        fill: soft-navy,
      ),
      align(horizon, arrow-right),
      box-card(
        [CD（拉声明，再协调）],
        [
          • Doco-CD 或 Flux *拉取* 已合并声明并对账\
          • 路径 C：timer 触发 `ansible-pull` 拉钉选提交并执行\
          • 以 Git（及 pinned SHA/Tag）为唯一期望\
          • 路径 B 再由 Flagger 做流量与指标判定\
          • 失败则中止或按该路径的恢复方案处理，不回滚数据库
        ],
        width: 100%,
        title-fill: teal,
        stroke: teal,
        fill: soft-teal,
      ),
    )
  })
})

// Figure 3: Flagger control loop
#let fig-flagger-loop() = block(width: 100%, {
  grid(
    columns: (1fr, 1fr, 1fr, 1fr),
    column-gutter: 6pt,
    row-gutter: 6pt,
    box-card([1 检测变化], [Deployment / ConfigMap / Secret 与 Git 声明变更，由 Flux 先协调出新版本对象。], title-fill: navy, stroke: navy, fill: soft-navy),
    box-card([2 拉起 Canary], [复制工作负载，按 stepWeight 引入少量流量；蓝绿则先隔离观察。], title-fill: navy-2, stroke: navy-2, fill: soft-navy),
    box-card([3 指标与钩子], [内置成功率 / 时延，或 MetricTemplate。可选 conformance / load webhook。], title-fill: teal, stroke: teal, fill: soft-teal),
    box-card([4 判定], [达标则升权重；达 maxWeight 后晋级 primary。失败计数达阈值则中止。], title-fill: teal-deep, stroke: teal-deep, fill: soft-teal),
  )
  v(6pt)
  grid(
    columns: (1.2fr, 1fr, 1.2fr),
    column-gutter: 6pt,
    box-card(
      [安全失败（应中止推进）],
      [Prometheus 不可用、查询失败、无流量导致 no values、工作负载不健康、webhook 非 2xx：官方实现会停止升权重；失败次数达阈值则切回 primary 并标记失败。生产禁用 skipAnalysis。],
      fill: soft-warn,
      stroke: warn,
      title-fill: warn,
    ),
    box-card(
      [人工门禁],
      [官方支持 confirm-rollout / confirm-promotion 与手动暂停。生产变更窗口可与此结合，但门禁不能代替指标。],
      fill: sand,
      stroke: rgb("#8A6D2F"),
      title-fill: rgb("#8A6D2F"),
    ),
    box-card(
      [回滚边界],
      [Flagger 回滚的是应用流量与工作负载规格。它不能撤销已经执行的数据库 migration，也不能把写入过的账本“倒回去”。有状态变更走独立状态机。],
      fill: rgb("#F6F0E8"),
      stroke: navy,
      title-fill: navy,
    ),
  )
})

// Figure 4: Doco-CD host control loop
#let fig-doco-loop() = block(width: 100%, {
  grid(
    columns: (1fr, 1fr, 1fr, 1fr),
    column-gutter: 6pt,
    box-card([Playbooks], [主机目录、Caddy、抽象密钥注入、控制器启停与授权。不把镜像版本写进剧本。], title-fill: warn, stroke: warn, fill: soft-warn),
    box-card([GitOps 声明], [`.doco-cd.yml` + Compose + 环境文件中的 *digest*。禁止相对路径绑定持久盘。], title-fill: navy, stroke: navy, fill: soft-navy),
    box-card([Doco-CD], [轮询或 Webhook 拉取，对账 Compose/Swarm。自身 healthy 不等于业务验收通过。], title-fill: teal, stroke: teal, fill: soft-teal),
    box-card([运行时], [应用容器按 digest 启动。迁移、增量表授权、熔断暂停由独立步骤执行。], title-fill: teal-deep, stroke: teal-deep, fill: soft-teal),
  )
  v(6pt)
  text(size: 7.8pt, fill: ink)[知识库实践把发布写成「SSH → Playbooks → GitOps → Doco-CD」。Ansible 负责选版授权与主机秘密，Doco-CD 只对账已声明的不可变构件。控制器失败重试不得与半完成的 schema 迁移交织。]
})


// Figure 5: ansible-pull scheduled pull (not a continuous reconciler)
#let fig-ansible-pull() = block(width: 100%, {
  grid(
    columns: (1fr, 1fr, 1fr, 1fr),
    column-gutter: 6pt,
    box-card([1 声明与钉选], [Playbook 仓只保存已评审提交。生产运行引用 /etc 中的 pin 文件（tag 或 commit SHA），禁止对浮动 main 静默快进。], title-fill: navy, stroke: navy, fill: soft-navy),
    box-card([2 systemd timer], [周期或日历触发 oneshot 服务。官方文档以 cron 为例；本册在 systemd 主机上用 timer，并可用 RandomizedDelay 或官方 `-s/--sleep` 分散克隆压力。], title-fill: navy-2, stroke: navy-2, fill: soft-navy),
    box-card([3 flock + ansible-pull], [官方：CLI 不得与自身并发，须外部调度和/或锁定。`flock -n` 未获锁则本轮退出。再按 `-U/-C/--verify-commit` 检出并执行幂等 Playbook。], title-fill: teal, stroke: teal, fill: soft-teal),
    box-card([4 健康检查与门禁], [Playbook 成功只是中间态。业务探针通过才算本轮完成；失败则停 timer、保留现场，按预先写明的前版 pin 再执行一次恢复，而不是“控制器自动回滚”。], title-fill: warn, stroke: warn, fill: soft-warn),
  )
  v(6pt)
  text(size: 7.8pt, fill: ink)[不要把这张图理解成 Doco-CD / Flux 那样的持续对账循环。两次运行之间若有手工漂移，只有下一次 timer 触发（且未使用 `--only-if-changed` 跳过）才会再次收敛。`--force` 会在仓库未能更新时仍执行 Playbook，生产默认禁止。]
})
