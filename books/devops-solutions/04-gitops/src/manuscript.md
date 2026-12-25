# GitOps 与渐进发布解决方案

**DevOps 解决方案系列 · 第 4 册 · CD 与渐进发布**  
作者：Haitao Pan  
服务支持：XWork Technologies LLC  
版本：v1.1 · 2026-11-22（Asia/Shanghai）  
形态：中文 A4 竖版 PDF（本文件为并列 Markdown 文稿；正式排版以 Typst 源 `main.typ` 渲染的 PDF 为准）

副题：Doco-CD 容器主机路径 / ansible-pull 非容器主机路径 / Flux CD + Flagger Kubernetes 路径。

先核实 Doco-CD 的真实部署形态，再决定是否需要 Kubernetes 渐进发布。两条路径可以并存，但不能当成同一条链。

> 示例配置均为模板，未在本环境执行。本文不是现网验收报告，也不上传外部仓库。

**v1.1 修订说明（相对 v1.0，2026-11-21）：** 增补路径 C（`ansible-pull`）作为非容器 / systemd 主机交付。它由 systemd timer 调度、flock 防并发、钉选并校验提交、以幂等 Playbook 执行，并依赖健康检查与书面前版恢复；**不是**持续协调控制器，也**不自带**灰度或自动回滚。封面、图 1/图 5、表 2/表 4/表 4A/表 5、验收与清单已同步。v1.0 PDF 保留。参数以查阅日 Ansible 官方文档为准，模板未实测。未重读历史库全文。

## 本册固定的材料版本

| 来源 | 钉选 |
|---|---|
| 知识库 `ai-workspace-services/knowledge` main | `4caf841d5e864c6f98f22750dd48a6e22003420c` |
| 历史素材库 `haitaopanhq/documents` main | `b3bc0ae0afa3c64a5b6a244ca2144ab7679f0e1b` |
| 官方 Doco-CD `kimdre/doco-cd` main | `8d8a3a5d4421016028d8feb8de33bef7779fd887`（查阅日文档示例镜像 `0.136.0`） |
| 官方 Flagger `fluxcd/flagger` main | `2a102257913e7267b229e3d8fd36c1a77dc96f6e` |
| 官方 Ansible Community Documentation | 查阅日 2026-11-22（Asia/Shanghai）：`ansible-pull` CLI 与 Playbook 导论 |

知识库永久链接形式：`https://github.com/ai-workspace-services/knowledge/blob/4caf841d5e864c6f98f22750dd48a6e22003420c/<path>`。上游更新应出修订版并更换钉选 SHA，不按浮动 main 重写结论。

---

## 版本说明与阅读约定

本册只讲**持续交付与渐进发布**。与第 1 册（IaC：云资源 / DNS / State / CMDB）、第 2 册（GitLab DevOps）、第 3 册（Gitea DevOps）的边界是：这里承接 CI 出口契约（不可变镜像、声明仓更新），不展开 CI 教程，也不把云资源编排或主机 Playbooks 写成发布控制器。

**事实标记**：正文把“仓库材料（已读）”“官方能力（已核对）”“设计建议”“未执行模板”“材料不足”分开写。缺少现网数据处不编造错误率、耗时或容量数字。

**名称约定**：Doco-CD 一律指 `kimdre/doco-cd`（Docker Compose Continuous Deployment），不是 Argo CD，也不是其发行版。知识库与历史库中出现的 Argo CD 材料，只作为对照或舍弃项，不改写成 Doco-CD。

---

# 1 本册要解决的问题

本册面向已经（或即将）拥有一条 CI 流水线，需要把**运行时发布**从“登录主机执行”或“流水线末端直接部署”转为**声明式对账**的平台工程师、发布负责人与 SRE。读者不需要先成为 Kubernetes 专家，但需要能判断自己的工作负载落在哪一类运行时上。

读完应能完成四件事：

1. 核实 Doco-CD 的真实形态与边界，而不是把它误认为 Argo CD 或某种通用渐进发布平台。
2. 在“主机 Docker Compose / Swarm”与“Kubernetes + Flux + Flagger”两条路径中做出可辩护的选择，必要时让两条路径并存，但不要把它们焊成一条不存在的集成链。
3. 写出最小可落地的 GitOps 发布路径：单一期望状态、CI 只构建与更新声明、CD 只拉取并对账、失败时能停止并回退流量或工作负载，且不把控制器回滚误写成数据库回滚。
4. 用可检查的验收项与发布单字段，判断一次发布是否可进入生产，而不是只看控制器健康。

## 1.1 本册明确不覆盖的范围

- 云账号、DNS、State 后端、CMDB 的设计与落地（第 1 册）。
- GitLab 或 Gitea 的完整 CI 教程、Runners、权限模型细目（第 2、3 册）；本册只固定它们必须交给 GitOps 的出口契约。
- 把 Doco-CD 当作集群渐进发布工具，或假定它能挂接 Flagger。
- 现网压测数据、未在本环境执行的安装步骤、真实密钥/Token/Vault 路径、真实 IP。

## 1.2 成功标准（读完应能判断）

- 能用一句话说明：本应用走路径 A 还是路径 B，以及为什么不能用另一条路径的能力去承诺发布。
- 能指出金丝雀所依赖的流量入口是否在官方支持矩阵之内；若不在，只能承诺蓝绿或主机侧滚动，而不是加权金丝雀。
- 能区分四类回滚：流量回切、工作负载回到上一声明、控制器暂停、数据恢复。
- 能在无指标、查询失败或 Prometheus 不可用时，选择“停止升权 / 失败关闭”，而不是继续放量。

---

# 2 约束与对象分层

## 2.1 工程对象的单一职责

表 1 工程对象分层（单一职责，不可互相替代）。

| 层 | 职责 | 本册中的位置 |
|---|---|---|
| 配置定义 | 单一期望状态：应用清单、Compose、镜像 digest、环境覆盖 | GitOps 声明仓 |
| IaC | 云资源、DNS、State、CMDB | 本册只消费其产出（主机名、入口、集群），不重做 |
| GitOps | Flux 或 Doco-CD 的声明与对账 | 本册主体 |
| Artifacts | 不可变镜像、图表、签名与 digest | CI 出口；CD 只拉取指定 digest |
| Playbooks | 主机、服务、数据库上的授权执行 | 引导、一次性接管、数据变更；不代替持续对账 |
| Orchestrator | 授权的 DAG 调度与回执 | 可触发声明合并或变更单，不直接改运行时 |

## 2.2 运行时约束

知识库 DevSecOps 基线把控制面演进写成从**单机高配 Compose（PROD V2）走向 K3s（V5 / V6）**。这恰好说明组织里会同时存在两类运行时，不能用一套 Kubernetes 渐进发布工具覆盖全部主机。

- 路径 A 的天然约束是：计算与持久状态常在同一台主机上，PostgreSQL 数据目录直接挂在宿主机。对账控制器一旦进入失败重试，就可能和半完成的 schema 变更抢序。
- 路径 B 的天然约束是：必须先有 Kubernetes，且加权金丝雀还要有官方支持的流量入口；没有 Mesh / Ingress 时，Flagger 只能走蓝绿，不能假装已经做了 5% 流量观察。
- hostname 一律使用逻辑名（例如 `web-saas-prod-v2`、`iam-shared-0`），不写实际 IP。DNS 与地址由 IaC / CMDB 给出。
- 密钥、DSN、Token 只写抽象引用，例如“环境专属 Vault 契约中的应用密钥”，不写真实路径与版本号。

## 2.3 材料约束（避免误认）

**事实（仓库材料）**：知识库根目录**没有** `AGENTS.md`（钉选 SHA 上根目录为 README、docs、content 等）。历史素材库 `haitaopanhq/documents` 同样没有 `AGENTS.md`，只有 `CONTRIBUTING.md`。本册不以不存在的 AGENTS 文件作为规范来源。

**事实（仓库材料）**：在 `content/02-iac-devops/` 下，与本册直接相关的目录是 `fluxcd/`（仅占位 README）、`argo-cd/`（雷达占位 + 少量同步/Helm 短文）以及 `cloud-infrastructure-devsecops-baseline/` 中对 **Doco-CD 主机发布闭环**的案例与代际记录。**不存在名为 DocoCD 的独立专题目录。** 检索到的 Doco-CD 正文主要在基线案例与平台运维说明中。

历史素材库里有多份 Argo CD、GitOps 原则和 CI/CD 选型材料，**没有一份以 Doco-CD 为对象的历史方案或图解**。附录匹配表会逐项说明采用与舍弃，不会把 Argo CD 文案改头换面写成 Doco-CD。

---

# 3 架构

本册的架构不是“所有方框连到同一个控制器”，而是**共同的 CI / 声明上游，再分出两条互不替代的对账平面**。

## 3.1 总览：共同上游，两条对账路径

```mermaid
flowchart TD
  code[代码仓库提交] --> ci[CI 编译测试扫描]
  ci --> img[推送不可变镜像 digest]
  img --> git[仅更新 GitOps 声明并经评审合并]
  git --> decl[GitOps 声明仓 单一期望状态]
  decl --> A[路径 A 主机 Docker Compose<br/>控制器 Doco-CD]
  decl --> B[路径 B Kubernetes + Flux + Flagger]
```

共同上游：CI 只构建，不直接改运行时。代码仓库提交 → CI（GitHub Actions / GitLab / Gitea 适配器）编译、测试、扫描 → 推送不可变镜像（digest）→ 仅更新 GitOps 声明并经评审合并。CI 不在生产主机执行 `compose up`，也不对集群直接 `apply`。

GitOps 声明仓是单一期望状态：应用清单或 Compose 文件、镜像 digest、环境覆盖、Flagger Canary 或 Doco-CD 部署配置。密钥与连接串不进仓库，只保留抽象引用。

- 路径 A：主机 Docker Compose / Swarm。控制器：Doco-CD（`kimdre/doco-cd`）。
- 路径 B：Kubernetes + Flux + Flagger。控制器：Flux Source / Kustomize / Helm 拉取并协调集群对象；Flagger 在受支持的入口上做渐进切流。

## 3.2 拉取协调，而不是流水线末端推送

GitOps 的控制循环是 **CD 拉取并对账**，不是 CI 推送运行时。CI 的最后一步是“更新声明并等待合并”，不是“登录生产执行”。通知与 Webhook 只用于加快发现，发现之后仍然由控制器拉取并对比期望与实际。

五层对象与这条循环对齐：配置定义在声明仓；IaC 提供主机与集群；Artifacts 由仓库拉取指定 digest；Playbooks 处理一次性或数据面动作；Orchestrator 只调度授权变更，不绕过声明源。

## 3.3 路径内部的控制循环

**路径 A（Doco-CD）**：Git 仓库中的 Compose + `.doco-cd.yml` → 轮询或 Webhook 发现变更 → 拉取并在 Docker 主机上更新栈。知识库实践常经 SSH / Playbooks 做首次引导与密钥注入，之后由 Doco-CD 持续对账。不要让旧 Compose 入口与 Doco-CD 并行管理同一应用。

**路径 B（Flux + Flagger）**：GitRepository / HelmRepository → Kustomize 或 Helm 协调 Deployment 等对象 → Flagger 监视目标并按 Canary 分析逐步切流。没有受支持的 Mesh / Ingress / Gateway API 时，不要承诺加权金丝雀。

（对应 PDF 图 1–4：双路径总览、CI/CD 拉取与五层、Doco-CD 循环、Flagger 循环。矢量图在 Typst `figures.typ`。）

---

# 4 路径选择

表 2 路径选择（真实判断依据，不是偏好）。

| 问题 | 选路径 A（Doco-CD） | 选路径 B（Flux + Flagger） | 不要这样做 |
|---|---|---|---|
| 运行时是什么？ | 主机 Docker Compose 或 Swarm，应用与数据常在同一台机器 | 已经（或明确要）运行 Kubernetes | 用 Doco-CD 管理集群工作负载，或用 Flagger 管主机 Compose |
| 要的渐进能力是什么？ | 声明对账、镜像不可变、失败停止重试；主机侧可用滚动/一次性切换，但不是 Mesh 加权金丝雀 | 官方支持的金丝雀 / A/B / 蓝绿，且指标失败则停止升权 | 在主机路径上承诺“5% 流量观察”，或在无入口支持时写 Canary |
| 流量入口是什么？ | 主机反向代理或 Swarm 发布端口 | Istio / Linkerd / Kuma 等受支持 Mesh，或官方矩阵中的 Ingress / Gateway API | 假定 Caddy 或普通 Service 已经具备 Flagger 金丝雀能力 |
| 有状态与迁移怎么处理？ | 迁移必须与控制器重试隔离，不能在对账循环里并行改 schema | 有状态变更不放进 Canary 自动路径；独立变更单与审批 | 把控制器自动回滚当成数据库回滚 |
| 组织是否已有其中一条？ | 知识库已有 PROD V2 主机闭环实践 | 知识库仅有 Flux 占位与 K3s 代际目标，**不能**把“集群将存在”写成“Flagger 已验证” | 为了标题里同时出现三个名字，把两条路径焊成一条链 |

选择规则：先看运行时，再看入口，再看渐进承诺。两条路径可以在同一组织并存（例如控制面仍在主机 Compose，无状态业务服务进入集群），但必须是两个声明目录、两套控制器、两套验收，而不是一次发布单里混写。

---

# 5 GitOps 原则与 CI 出口契约

## 5.1 单一声明源

一个环境的期望状态只来自一个 Git 引用（分支/目录/Kustomize overlay）。人工登录主机或集群做的变更，要么补回 Git，要么在下一轮对账中被纠正。不允许“Git 是参考、生产以上次手动为准”。

## 5.2 CI 只做这些（本册的契约，不是 CI 教程）

1. 编译、测试、必要的安全扫描。
2. 构建并推送**不可变**镜像，优先记录 digest，而不是只写会移动的 `latest` 或可变 tag。
3. 以评审后的提交更新 GitOps 声明（镜像字段、版本注解），不直接改运行时。
4. 把构建产物、扫描结果与声明 SHA 写进发布单，供验收引用。
5. **禁止**在 CI 任务里直接对生产执行 `docker compose up`、`kubectl apply` 或未授权的数据库迁移。

**事实（仓库材料）**：知识库 PROD V2 恢复案例把“清单 digest 一致”和“配置 digest 一致”分开验收——镜像对了不等于 Compose 或环境覆盖也对了。

## 5.3 审批与晋级

开发、预发、生产使用不同的声明目录或 overlay。晋级是把**已经在上游环境对账成功的同一 digest**写入下一环境的声明，而不是在生产重新构建。生产声明的合并是独立授权点。数据库迁移、DNS 切流、首次接管旧栈，各自需要单独审批，不能被一次“部署成功”带过。

---

# 6 路径 A：Doco-CD 主机 GitOps

## 6.1 它实际是什么

**官方能力（已核对，钉选 `kimdre/doco-cd` SHA `8d8a3a5d4421016028d8feb8de33bef7779fd887`）**：Doco-CD 是面向 Docker Compose（及 Swarm）的持续部署工具，通过轮询或 Webhook 发现 Git 变更，拉取仓库并更新 Docker 主机上的栈。官方文档将其类比为“简单的 Portainer 或 ArgoCD 替代，用于 Docker”，这是**产品定位上的类比，不是实现等同，也不是 Argo CD 兼容层**。

它管理的是主机上的 Compose 项目，不是 Kubernetes 对象，也没有 Flagger 集成接口。本册不把它写成“主机上的 Argo CD”。

## 6.2 知识库中的真实部署形态

**事实（仓库材料）**：知识库实践把主机应用发布写成：

SSH → Playbooks（版本与鉴权、把主机密钥注入运行环境）→ GitOps（不可变镜像 tag/digest）→ Doco-CD（`.doco-cd*.yml`）对账 Compose 栈。

这是一条已经在基线案例里出现的主机闭环，不是本册发明的架构。它的边界同样清楚：控制器对账的是 Compose 声明与容器状态；数据目录、备份、迁移脚本仍走独立的 Playbooks / 变更单。

## 6.3 官方限制，必须写进发布设计

查阅官方 Known Limitations / Getting Started / Poll 与 Deploy Settings（与上述 SHA 及 https://doco.cd/latest/ 对照）：

- 相对绑定挂载可能静默挂上空目录；数据与配置必须使用**绝对路径** bind mount。
- 清单（镜像）digest 一致不等于配置 digest 一致，验收要分开做。
- 控制器重试不得与数据库 schema 迁移交错。
- 控制器健康不等于业务验收。

## 6.4 路径 A 上的“渐进”能做什么、不能做什么

能做：不可变镜像对账、声明变更的受控同步、失败时停止继续应用、按栈回退到上一 Git 引用、与备份/迁移变更单配合。

不能做：不能把 Doco-CD 写成 Mesh 加权金丝雀或 A/B；不能假设它会查询 Prometheus 并按 SLO 自动切 5% 流量。若主机侧需要“先切一部分实例”，那是 Compose / Swarm 更新策略或反向代理手工切流，必须在发布单里如实命名，不要借用 Flagger 术语。

## 6.5 示例配置（模板，未执行）

以下字段以官方文档为准，仅作结构示意，未在本环境执行。

```yaml
# 模板，未执行。不要把其中的路径或密钥写成现网值。
# .doco-cd.yml
name: app-stack
compose_files:
  - docker-compose.yml
# 轮询或 Webhook 由部署设置给出；密钥只写抽象引用
```

Compose 中的数据目录应类似：

```yaml
# 模板，未执行
volumes:
  - /var/lib/app-prefix/data:/data   # 绝对路径；禁止 ./data
```

## 6.6 轮询、Webhook 与同步窗口

**官方能力（已核对）**：控制器可通过轮询或 Webhook 发现变更。知识库曾为减少新密钥而采用轮询；若改用 Webhook，要把接收端限制在内网或受控入口，并轮换共享密钥。

同步窗口内不要并行发起 schema 迁移或手动 `compose up`。发现变更之后仍然是拉取并对账，而不是把 Webhook 当成“远程执行入口”。

## 6.7 知识库案例中必须保留的教训

- 旧 Compose 入口与 Doco-CD 不得并行管理同一应用。
- 首次接管旧栈是独立授权与验收，不是一次普通对账。
- 有状态服务的恢复遵循单向数据流：备份、隔离恢复、审批与重验，不能靠控制器重试“把数据跑回来”。
- 不在文档或仓库中写入真实 IP、内网主机名或 Vault 实路径。

---

# 7 路径 B：Flux + Flagger

## 7.1 Flux 在路径中的位置

Flux GitOps Toolkit 提供 Source、Kustomize、Helm、Notification，以及可选的镜像自动化。它负责把声明仓中的 Kubernetes 对象对账到集群。知识库 `fluxcd/` 目录在钉选 SHA 上**仅有占位 README**，因此路径 B 的控制器能力以官方文档为准，**不能写成组织内已验证的 Flux+Flagger 生产实践**。K3s V5/V6 作为演进目标，不等于 Flagger 已在生产运行。

## 7.2 Flagger 做什么

Flagger 是 CNCF 毕业项目，也是 Flux 家族的渐进发布工具。它监视目标 Deployment（以及被引用的 ConfigMap / Secret），在变更后逐步切流、查询 SLO，并在失败时回到 primary。分析可以由内置 HTTP 成功率 / 时延、自定义 MetricTemplate，以及 pre-rollout / rollout webhook 共同构成。

关键纪律：

- 金丝雀与 A/B **需要**七层流量管理（Mesh 或受支持的 Ingress / Gateway API）。
- 蓝绿可以在没有 Mesh 的情况下，用 Kubernetes L4 网络完成切换；但这不是加权观察。
- 镜像流量（mirroring）只应用在可幂等的请求上；写请求被复制到 canary 可能造成重复写入。
- `skipAnalysis: true` 会跳过分析并在健康时直接晋级，生产默认禁止。
- Gateway API 的内置成功率 / 时延检查在官方 README 矩阵中为不支持，需要自行提供 Prometheus MetricTemplate。NGINX 的内置 L7 检查同样为不支持。

## 7.3 官方策略与入口支持矩阵

下表依据 `fluxcd/flagger` 仓库 README.md（main `2a102257913e7267b229e3d8fd36c1a77dc96f6e`）整理。实施前仍应对照**将要安装的 Flagger 版本**与 https://docs.flagger.app/main/usage/deployment-strategies，因为文档页还单列了 App Mesh、会话亲和及部分镜像能力，可能与 README 表格存在表述差。

表 3 Flagger 策略与入口支持矩阵（摘自官方 README 钉选 SHA）。标 * 处：README 的 Ingress 表未给 APISIX A/B；文档页策略列表含 APISIX 金丝雀。Gateway API 镜像能力以将安装版本为准。实施不得扩大表中的“不支持”。

| 提供者 | 加权金丝雀 | A/B | 蓝绿切换 | 蓝绿镜像 | 内置 L7 指标 |
|---|---|---|---|---|---|
| Istio | 支持 | 支持 | 支持 | 支持 | 支持 |
| Linkerd | 支持 | 不支持 | 支持 | 不支持 | 支持 |
| Kuma | 支持 | 不支持 | 支持 | 不支持 | 支持 |
| Knative | 支持 | 不支持 | 不支持 | 不支持 | 不支持 |
| Kubernetes CNI | 不支持 | 不支持 | 支持 | 不支持 | 支持 |
| Contour | 支持 | 支持 | 支持 | — | 支持 |
| Gloo | 支持 | 支持 | 支持 | — | 支持 |
| NGINX | 支持 | 支持 | 支持 | — | 不支持 |
| Skipper | 支持 | 不支持 | 支持 | — | 支持 |
| Traefik | 支持 | 不支持 | 支持 | — | 支持 |
| Apache APISIX | 支持 | 不支持* | 支持 | — | 支持 |
| Gateway API | 支持（含会话亲和） | 支持 | 支持 | 不支持* | 不支持（需模板） |
| SMI | 支持 | 不支持 | 支持 | 不支持 | 不支持（需模板） |

选择规则（真实判断依据，而不是偏好）：

- 只有表中“加权金丝雀 = 支持”的入口，才能把“先切 5% 流量看错误率”写成发布计划。
- 若集群只有普通 Service / CNI，计划必须写成蓝绿，并接受“观察期没有真实比例切流”。
- 若入口是 NGINX 或 Gateway API，不能依赖内置 `request-success-rate` / `request-duration`，必须先准备可用的 MetricTemplate 与指标源。
- 本组织若以 Caddy、主机端口或未列入的反向代理为唯一入口，**不能宣称已具备 Flagger 金丝雀能力**。

## 7.4 指标判定与“无指标则安全失败”

**官方能力（已核对）**：官方文档：分析过程按设定的 `interval` 检查 SLO，性能跌破阈值将自动回滚。分析会持续到达到最大权重或失败次数阈值。webhook 返回非 2xx 或超时会停止推进。

对源码与文档的核对（钉选 SHA 上 `scheduler_metrics.go` 及相关文档）：指标查询失败、无样本、Prometheus 不可用时，推进应停止（失败关闭），而不是把“没有数据”当成“没有错误”。生产禁止 `skipAnalysis: true`。

分析窗口的时间是 `interval ×（成功次数 + 可容忍失败次数）` 量级的规划值，不是现网实测。本册不编造错误率或耗时数字。

## 7.5 示例配置（模板，未执行）

Canary 与 Flux `GitRepository` 示例均为未执行模板，字段以官方 API 为准，见 PDF 第 7 章代码块。不要把其中的命名空间、指标 URL 或密钥写成现网值。

## 7.6 Flux 声明要点（模板，未执行）

Source 指向声明仓的固定引用；Kustomize/Helm 协调目标命名空间；Notification 用于告警而不是远程执行。镜像自动化若启用，仍然只更新声明，不直接改集群外的主机 Compose。路径 A 与路径 B 不要共用同一个“两控制器可写”的清单目录。

---

# 8 安全与运营

## 8.1 权限

控制器只应拥有其对账对象所需的最小权限。不要把集群管理员或主机 root 作为默认运行身份。路径 A 的主机访问与 Playbooks 鉴权、路径 B 的 RBAC 与多租户隔离，都要写进发布设计，而不是“先跑起来再收权”。

## 8.2 密钥

密钥、DSN、Token 不进 Git。使用 Vault / OIDC / SOPS / 外部密钥提供者时，声明里只保留抽象引用，不写真实路径、版本号或令牌。CI 与 CD 各自领取短期凭证，不共用长期静态密钥。

## 8.3 漂移、审批与回退

- 发现漂移：先冻结继续发布，查清来源，再决定收敛或把变更补回 Git。
- 审批：生产声明合并、首次接管旧栈、数据库迁移、DNS 切流，都是独立授权点，不能被一次“部署成功”带过。
- 回退演练：路径 A 演练“恢复上一 Git 引用并对账成功”；路径 B 演练“指标失败或无样本时停止升权并回到 primary”。演练记录进发布单，不拿一次成功的健康检查代替。

## 8.4 观测

观测要能回答：当前期望 SHA / digest 是什么、对账是否成功、切流权重、SLO 样本是否存在、失败原因是指标、入口还是工作负载。生产仪表盘只读。密钥与连接串不出现在面板与仓库中。无指标时按失败关闭处理，而不是“看起来没报错就继续”。

---

# 9 验收、回滚与排障

表 4 验收项（真实标准，不是“部署成功”）。

| 验收项 | 通过标准 | 不通过时 |
|---|---|---|
| 声明一致性 | 运行中的清单 SHA / 镜像 digest 与声明仓一致；配置 digest 单独核对 | 禁止进入生产切流或宣布完成 |
| 控制器健康 ≠ 业务验收 | 业务探针、关键路径与数据完整性检查通过 | 只把控制器 Ready 当作中间态 |
| 指标与失败关闭 | 分析窗口内有有效样本；查询失败或无样本则停止升权 | 禁止在无数据时继续放量 |
| 有状态隔离 | 本窗口未并行执行 schema 迁移或不可回放的数据变更 | 先停对账重试，走数据变更单 |
| 入口匹配 | 所用策略在表 3（或 Doco-CD 主机能力）范围内 | 降级承诺或改入口，不改表扩大“支持” |

## 9.1 排障顺序（先分类，再动手）

先判断是：声明未合并、源未拉取、对账失败、入口/指标失败、还是业务验收失败。不要一上来回滚数据库或扩大控制器权限。无样本与查询失败按“指标平面故障”处理，而不是“服务看起来还行”。

## 9.2 回滚不是一件事

四类回滚可以组合，但不能互相替代：

- 流量回切：把权重收回 primary / 上一入口后端。
- 工作负载回退：声明回到上一 Git 引用并对账。
- 控制器暂停：停止继续发布或重试。
- 数据恢复：独立备份、隔离恢复、审批与重验，遵循单向数据流。

失败的中止与自动回滚 **不等于** 数据库迁移回滚。

## 9.3 两条路径的失败剧本（用于演练，不是现网记录）

路径 A：镜像 digest 正确但配置 digest 不一致 → 停止宣布完成，回到声明核对；对账重试与迁移抢序 → 暂停控制器重试，走数据变更单；旧入口与 Doco-CD 双管 → 立即下线其中一侧。

路径 B：无指标或 Prometheus 不可用 → 停止升权并回到 primary；入口不在矩阵内却写了加权金丝雀 → 中止计划，改为蓝绿或先改入口；`skipAnalysis` 出现在生产 Canary → 视为发布设计缺陷，禁止继续。

这些是演练剧本，不是本环境的故障统计。

## 9.4 声明如何跨环境晋级

晋级搬运的是**同一不可变 digest** 与已评审声明，而不是在生产重建。环境目录分离。生产合并独立授权。有状态步骤不随晋级自动执行。

## 9.5 常见反模式

- 两套控制器同时管同一栈。知识库明确禁止旧 Compose 入口与 Doco-CD 并行管理同一应用。
- 无指标或 `skipAnalysis` 的生产金丝雀。这只是换了一种全量发布。
- 把 Argo CD 操作手册改写成 Doco-CD。
- 在 CI 里直接部署生产。
- 用控制器回滚代替数据恢复。
- 文档或仓库泄露真实 IP、Token、Vault 实路径。

## 9.6 发布单最小字段

表 4A 发布单最小字段。

| 字段 | 要求 |
|---|---|
| 路径 | 明确 A 或 B，不混写 |
| 声明 SHA 与镜像 digest | 两者都记，且配置 digest 可单独核对 |
| 入口与策略 | 引用表 3 或写明主机侧实际策略 |
| 分析窗口 | interval、成功/失败阈值；无指标则失败关闭 |
| 回滚类型 | 流量 / 工作负载 / 暂停 / 数据，分别勾选 |
| 有状态步骤 | 有或无；有则独立变更单 |
| 演练引用 | 最近一次失败关闭或回退演练 |

---

# 10 落地检查清单

**共同准备**

- [ ] 已确认运行时是主机 Compose/Swarm 还是 Kubernetes，并据此选择路径 A 或 B。
- [ ] GitOps 声明仓是该环境唯一期望状态源；密钥只以抽象引用出现。
- [ ] CI 只构建、推送不可变 digest、更新声明；生产不在 CI 里直接部署。
- [ ] hostname 为逻辑名；无真实 IP、Token、Vault 实路径写入仓库或本册派生文档。
- [ ] 发布单包含表 4A 字段；生产合并、迁移、DNS、首次接管可独立审批。

**路径 A（Doco-CD）**

- [ ] 已对照官方限制：绝对路径 bind mount；清单 digest 与配置 digest 分验。
- [ ] 已选择轮询或受控 Webhook，并避免与 schema 迁移争用同步窗口。
- [ ] 旧 Compose 入口不会与 Doco-CD 并行管理同一应用。
- [ ] 已演练恢复上一 Git 引用并对账。

**路径 B（Flux + Flagger）**

- [ ] 入口与策略落在表 3 的支持范围内；否则只承诺蓝绿或先改造入口。
- [ ] 生产 Canary 未启用 `skipAnalysis`。
- [ ] 指标源可用；NGINX / Gateway API 等已准备 MetricTemplate（如矩阵要求）。
- [ ] 已在非生产演练：指标失败或无样本时停止升权重并回到 primary。
- [ ] 有状态变更不放进 Canary 的自动路径。

**共同收尾**

- [ ] 控制器健康只作为中间态；业务探针与数据完整性通过后才宣布完成。
- [ ] 观测能看到期望 SHA、digest、切流权重与样本是否存在。
- [ ] 本册结论不随浮动 `main` 自动失效：上游变更须出修订版并更换钉选 SHA。

---

# 11 来源、匹配表与限制

## 11.1 本册使用的主要来源（均固定版本）

表 5 主要来源。

| 来源 | 钉选 / 查阅方式 | 本册用法 |
|---|---|---|
| 知识库 `ai-workspace-services/knowledge` | main `4caf841d5e864c6f98f22750dd48a6e22003420c` | Doco-CD 主机闭环、分层、禁令与边界 |
| 历史库 `haitaopanhq/documents` | main `b3bc0ae0afa3c64a5b6a244ca2144ab7679f0e1b` | 仅作补充；见表 6，不整库搬运 |
| 官方 Doco-CD `kimdre/doco-cd` 与 https://doco.cd/latest/ | main `8d8a3a5d4421016028d8feb8de33bef7779fd887`（示例镜像 0.136.0） | 能力、限制、轮询/Webhook |
| 官方 Flux 组件文档 fluxcd.io | 查阅日官方站点 | Source / Kustomize / Helm 职责 |
| 官方 Flagger `fluxcd/flagger` 与 docs.flagger.app | main `2a102257913e7267b229e3d8fd36c1a77dc96f6e` | 策略矩阵、失败关闭、Canary 字段 |

## 11.2 历史库匹配表（只列入已读且与本册主题相关的文件）

**明确结论：历史素材库中没有以 Doco-CD 为对象的历史方案或图解。** 下表只列入已阅读、且与 Doco-CD / Flux / GitOps / Flagger / 渐进发布相关的文件；未读文件不列入“已采用”。不把 Argo CD 写成 Doco-CD。

表 6 历史素材匹配表。链接钉在历史库 SHA `b3bc0ae0afa3c64a5b6a244ca2144ab7679f0e1b`。

| 历史文件与主题 | 进入章节 | 采用的内容 | 需更新或舍弃 |
|---|---|---|---|
| `Observability/CN/chapters/Grafana-12-GitOps.md` Grafana 作为代码 | 第 5、8 章 | 唯一事实源、生产只读、密钥不进仓库、漂移与同步失败要观测、用 Git 回退 | 对象是仪表盘 Provisioning，不是应用 CD；systemd 定时 `git pull` 不是 Doco-CD 或 Flux；文中内网示例地址不采用 |
| `interview-qa/EN/chapters/4-1-cicd-and-gitops.md` GitOps 与渐进发布要点 | 第 4、5、7 章 | Git 存期望状态、由 agent 对账；蓝绿 / 金丝雀的概念区分；CI/CD 过程要可观测 | 例题大量使用 Argo CD、Argo Rollouts、Istio，不得改写成 Doco-CD 或未经验证的 Flagger 实例；Jenkins 条目不进入本册步骤 |
| `interview-qa/CN/devops/DevOps-Interview-Guide-From-Jenkins-to-ArgoCD.md` 工具选型 | 第 4、5 章 | 按规模与治理选型，不按 logo；CI 构建推镜像，CD 负责 Git 对账与回滚 | 文中“理想栈”是 Argo CD + Rollouts。本册 Kubernetes 路径改为 Flux + Flagger，并明确 Argo CD ≠ Doco-CD |
| `Linux-K8S-OPS/CN/chapters/12-From-IAC-to-DevOPS.md` DevOps 分层与灰度 | 第 1、8 章 | 可重复、可验证、可回滚；CI/CD、IaC、观测、安全分层；灰度要有 SLO 兜底 | Flux / Argo 仅被点名，无实施细节、无 Flagger 矩阵，无 Doco-CD。原 Mermaid 总图已按双路径重绘，不原样搬入 |
| `Linux-K8S-OPS/CN/chapters/06-CICD.md` 把 K3s 注册到 Argo CD | 附录（仅记录） | 无步骤或脚本被采用 | **整篇舍弃**：对象是 Argo CD；含历史 API/主机信息与过于宽泛的集群权限；旧版 ServiceAccount token 取法已过时 |
| `Cloud-Neutral/CN/chapters/02-Practice/2.2-Deploying-with-K8s-and-Terraform.md` K8s + Terraform | 第 2 章边界 | Helm / Kustomize 可作为 Kubernetes 声明格式——仅作提示 | 仍是草稿，主体属于第 1 册，无 CD / Flagger 内容 |
| `LandingZone/chapters/07-automation-cicd.md` Terraform 流水线与密钥 | 第 8 章 | 密钥不进仓库、OIDC / 临时凭证、生产需审批 | 正文大量 TODO，主体是 IaC 流水线，不是 Doco-CD / Flux / Flagger |
| `cloud-neutral-reference/08-iac-ansible-gitops/README.md`、`09-ci-cd-release-upgrade/README.md`、`14-full-lifecycle/14.1-deploy-patterns/README.md` | 附录 | 无正文可采 | 只有标题与空模板，不作为方案来源 |

永久链接形式：`https://github.com/haitaopanhq/documents/blob/b3bc0ae0afa3c64a5b6a244ca2144ab7679f0e1b/<path>`。

## 11.3 明确限制

- 本册是解决方案与实施框架，不是某一生产环境的验收报告，也未执行文中模板。
- 未在本环境对 Doco-CD、Flux 或 Flagger 做安装测试，故不给出现网耗时、错误率或容量数字。
- 官方能力以查阅日文档与钉选 SHA 为准；升级版本后必须重核表 3 与 Doco-CD 限制项。
- 知识库仍有 Argo CD 短文，本册不把它们列为推荐路径，更不会写成 Doco-CD。
- 未向 GitHub、Drive 或其他外部位置发布本 PDF。

知识库材料的永久链接同样钉在本册封面与表 5 的 SHA 上。若上游文档或仓库更新，应新出修订版并更换钉选 SHA，而不是默认按浮动 `main` 重写结论。

— 第 4 册结束 —

Haitao Pan · XWork Technologies LLC 服务支持 · 2026-11-21


---

# 7（v1.1）最小路径 C：ansible-pull 非容器主机

完整条文、官方参数表、systemd timer / flock 模板、失败门禁与前版恢复步骤以 Typst 源 `src/path-c.typ` 及 v1.1 PDF 第 7 章为准。此处只保留与 PDF 一致的结论，避免文稿与排版源分叉。

- 官方：`ansible-pull` 从 VCS 检出 Playbook 并在本机执行；通常经 cron 运行；CLI 不得与自身并发，须外部调度和/或锁定。本册在 systemd 主机上用 timer + `flock -n`。
- 不是常驻对账循环，不自带加权金丝雀或自动回滚。`--force` 生产默认禁止；`-C` 是 checkout，`--check` 才是检查模式。
- 与路径 A/B 互不共管同一运行时对象。知识库路径 A 中的 Playbooks 仍是 Doco-CD 的前置与有状态变更，不因此改写成 ansible-pull 已覆盖容器发布。
- 必备控制：systemd timer、flock、幂等 Playbook、钉选并验证提交、只读最小权限凭据、Vault 抽象引用、健康检查、明确的前版恢复与失败门禁。
- 所有 unit、timer、包装脚本均为未执行模板。

