#import "theme.typ": *

// 最小路径 C：ansible-pull。由 main.typ include，勿单独编译。

= 最小路径 C：ansible-pull 非容器主机

== 它实际是什么

#note-official[
查阅日 2026-11-22（Asia/Shanghai）对照 Ansible Community Documentation：`ansible-pull`「从 VCS 仓库拉取 Playbook，并在目标主机上执行」。Playbook 导论把它写成一个小脚本：先从 Git 检出配置仓库，再对该内容运行 `ansible-playbook`。官方把默认推送架构反转为节点拉取，并写明各节点通常经 *cron* 运行、同时更新 Playbook 源。文档同时警告：*没有任何 CLI 工具被设计成与自身并发*，应使用外部调度器和/或锁定，以免操作冲突。参数页见 #link("https://docs.ansible.com/projects/ansible/latest/cli/ansible-pull.html")[ansible-pull CLI]；幂等与 check mode 见 Playbook 导论。查阅日维护页将 Ansible 社区包 14.x 列为当时的 Current-Latest（ansible-core 2.21），15.0.0 仍可能处于发布窗口；实施须以本机 `ansible-pull --version` 再核同一参数。
]

因此，路径 C 是 *按计划触发的拉取并执行*，不是 Doco-CD 或 Flux 那种常驻对账循环。它也不提供 Mesh/Ingress 加权金丝雀，更不会在失败时自动把流量切回 primary。本册把它留给 *非容器、以 systemd 管理的主机负载*（单元文件、主机软件包、配置文件与传统服务），而不是给 Compose 栈再加一条平行的 Ansible 发布链。

== 与路径 A、路径 B 的边界

- *运行时：* 路径 A 管理 Docker Compose / Swarm 容器；路径 B 管理 Kubernetes 对象；路径 C 管理主机上的非容器状态。同一服务只选一条。
- *知识库里的 Playbooks：* 在路径 A，Playbooks 负责选版授权、把抽象密钥注入主机目录、控制器启停与有状态变更，*不是* 用 `ansible-pull` 去取代 Doco-CD 对账 Compose。不要把「SSH → Playbooks → Doco-CD」误写成路径 C 已经覆盖容器发布。
- *调度：* 路径 A / B 的发现来自控制器轮询或 Webhook；路径 C 必须自备 systemd timer（官方示例是 cron）。没有 timer，就没有定期拉取。
- *渐进发布：* 只有路径 B 在官方矩阵内才谈得上加权金丝雀或指标自动中止。路径 C 若要降低风险，只能用分批主机、变更窗口、`--check` 演练和明确的前版恢复，不要借用 Flagger 术语。
- *禁止共管：* 不要让 ansible-pull 与 Doco-CD 修改同一组容器或同一份 Compose 项目；不要用 ansible-pull 对集群 `kubectl apply` 来绕过 Flux。

== 官方参数与必须写进发布设计的行为

#note-official[
以下选项摘自查阅日 `ansible-pull` CLI 页，不是本环境实测结果。

- `-U` / `--url`：Playbook 仓库 URL。`-d` / `--directory`：检出目录。`-m` 选择仓库模块，默认 `git`（另有 `subversion`、`hg`、`bzr`）。
- `-C` / `--checkout`：要检出的 *branch/tag/commit*，默认跟随仓库模块行为。生产应钉选已评审的 tag 或 commit SHA。注意：在 `ansible-pull` 上，`-C` *不是* check mode；演练只读变更请用 `--check`（可与 `--diff` 联用）。
- `--verify-commit`：校验已检出提交的 GPG 签名，失败则 *中止运行 Playbook*。需要对应 VCS 模块支持该操作。签名或密钥未就绪时，不得假装已经做了提交校验。
- `--clean`：丢弃工作副本中的已修改文件，避免本地脏文件污染本轮执行。
- `-o` / `--only-if-changed`：仅当仓库已更新时才运行 Playbook。适合降低空转，但会 *跳过* 对本地漂移的定期修复。若把路径 C 也当作周期性收敛手段，不要默认打开它。
- `-f` / `--force`：即使仓库 *未能更新* 也运行 Playbook。生产默认禁止：它可能在克隆失败、网络或权限异常时，对过期或不确定的副本继续执行。
- `-s` / `--sleep`：开始前在 0 到 n 秒之间随机等待，用于分散 git 请求。`--full` 做完整克隆而非浅克隆。`--purge` 在 Playbook 运行后清除检出，会增加排障难度，生产需权衡。
- 未指定 Playbook 时，Ansible 依次寻找主机 FQDN、短主机名，以及 `local.yml`。本册建议 *显式传入* Playbook 路径，避免改 hostname 后跑错文件。
]

#note-advice[
官方 Playbook 导论写明：多数模块会检查期望状态并在已达成时退出，因而可重复执行；*但并非所有 Playbook 或模块都幂等*。路径 C 的剧本必须按幂等编写，生产包版本与文件要用已钉选校验和或版本，而不是 `state: latest`。不确定时先在沙箱或 `--check` 下验证。
]

== 调度、锁定、钉选与密钥

#note-advice[
把官方“cron + 外部锁定”落到 systemd 主机上的最小控制如下（设计建议，不是控制器自带能力）：

1. *systemd timer* 只负责触发 oneshot 服务；服务失败要有日志与告警，不能静默跳过。
2. *flock 防并发*：官方已声明 CLI 不得与自身并发。包装脚本用 `flock -n` 拿到锁再进入 `ansible-pull`，未获锁则本轮退出并记一笔，而不是再开一个交错运行。
3. *版本/提交固定与验证*：生产 pin 写在主机受控文件或声明仓的环境覆盖中，由评审后的变更更新；`ansible-pull -C` 检出该 pin，并在 VCS 支持时打开 `--verify-commit`。不要对浮动 `main` 做生产快进。
4. *只读仓库凭据、最小权限*：检出使用只读部署密钥或短期机器身份，仅能读取该 Playbook 仓，不能推送、不能访问无关仓库。密钥文件权限收紧，不进 Git。
5. *Vault 引用*：口令、证书、DSN 只保留环境专属 Vault 契约中的抽象引用，由本机受控助手在运行时注入。官方虽提供 `--vault-id` / `--vault-password-file`，但不要把长期口令文件世界可读地放在仓库或单元参数里；也勿把 Ansible Vault 与组织的环境 Vault 混为一谈。
6. *健康检查*：Playbook 退出码 0 不等于业务可用。本轮必须跑预先定义的探针（服务状态、关键只读路径、必要时配置 checksum）。
7. *明确的前版恢复与失败门禁*：失败时停止 timer、保留日志与当前检出、不得使用 `-f` 重试“碰巧成功”。恢复动作是把 pin 改回上一已验收提交，再走同一带锁包装脚本与健康检查；通过后才恢复 timer。这是书面方案，不是自动回滚。
]

== 示例配置（模板，未执行）

下列 unit、timer、包装脚本与命令均为 *未在本环境执行的模板*。字段以查阅日官方 CLI 为准，主机名、仓库与路径都是逻辑占位，不要当作现网值复制。

```systemd
# 模板，未执行。/etc/systemd/system/ansible-pull.service
[Unit]
Description=ansible-pull apply for pinned host state
After=network-online.target
Wants=network-online.target

[Service]
Type=oneshot
# 官方要求外部锁定；-n 表示未获锁则立即失败退出
ExecStart=/usr/bin/flock -n /run/ansible-pull.lock /usr/local/sbin/ansible-pull-apply
Nice=10
User=root
```

```systemd
# 模板，未执行。/etc/systemd/system/ansible-pull.timer
[Unit]
Description=Periodic ansible-pull trigger

[Timer]
OnCalendar=*:0/15
Persistent=true
RandomizedDelaySec=90

[Install]
WantedBy=timers.target
```

```bash
# 模板，未执行。/usr/local/sbin/ansible-pull-apply
#!/bin/bash
set -euo pipefail
PIN="$(cat /etc/ansible/pull-pin)"   # 已评审的 tag 或 commit SHA
# 不要加 -f/--force。-C 是 checkout，检查模式请用 --check。
# 凭据：只读部署密钥，最小权限；密钥路径不进仓库。
exec /usr/bin/ansible-pull \
  -U "git@git-provider.example:org/host-playbooks.git" \
  -d /var/lib/ansible/pull \
  -C "$PIN" \
  --verify-commit \
  --clean \
  local.yml
```

Playbook 本体应幂等，例如对 systemd 单元与已钉选软件包做期望状态收敛，并在末尾执行健康检查任务。数据库 schema 变更不得放进这条定时路径。

== 健康检查、失败门禁与前版恢复

路径 C *没有* 与 Flagger 等价的自动回滚。发布单必须预先写明：

- *本轮成功：* 钉选提交已检出（必要时签名校验通过）、Playbook 以幂等方式完成、健康检查通过、日志与 pin 可追溯。
- *检出或校验失败：* 不执行 Playbook；保持上一已运行状态；告警；禁止 `-f` 强行继续。
- *Playbook 或健康检查失败：* 停止 timer；保留 `/var/lib/ansible/pull` 与日志；把 `/etc/ansible/pull-pin` 改回上一已验收值；再次运行同一包装脚本；健康检查通过后才恢复 timer。若恢复脚本也失败，升级为事故，而不是循环快进新提交。
- *数据变更：* 仍走独立审批与备份状态机。定时 Playbook 失败或前版重跑，都不能撤销已经执行的 migration。

#note-pending[
本环境未安装或实测 `ansible-pull`、systemd unit 或 GPG `--verify-commit` 闭环，故不给出现网耗时、失败率或推荐间隔。间隔与 RandomizedDelay 需按仓库规模和主机数量另行评估。
]
