# IaC DevOps 解决方案

> 版本 v1.0 · 2026-11-21 · 系列第 1 册：基础设施交付
> 署名 Haitao Pan · XWork Technologies LLC 服务支持

## 1 读者与目标

本册面向需要把「云资源从对话里的需求，变成可计划、可批准、可执行、可验收的代码」的基础设施工程师、平台工程师和变更审批人。它不是工具说明书的摘抄，也不是把既有长文首尾相接。目标是给出一套可以在多云与自建主机并存时落地的 **IaC 基础设施交付方案**：用 Terraform 或 OpenTofu 管理云资源、DNS、State 与 CMDB，用 Ansible 在 CMDB 之后做主机、服务与数据库的执行，用编排器做输入校验、授权、DAG 派发与回执。

读完本册，读者应能回答七个问题：

1. 一次变更的权威输入在哪里，谁不得再维护第二份环境矩阵。
2. 哪些对象必须进 Terraform/OpenTofu，哪些必须保持 `existing`，二者为何不能对同一对象双写。
3. State 如何按环境、项目、云、账号与工作空间隔离，锁与版本如何保护回滚。
4. 凭据如何做到短期、按环境隔离，正文里为何只出现抽象密钥引用。
5. 从需求澄清到 plan、批准、apply、CMDB 交接、配置收敛与验收，最小路径是什么。
6. 漂移、锁冲突、误 apply、身份失败时如何判断和回退。
7. 本册与后续《GitLab DevOps》《Gitea DevOps》《DocoCD / Flux + GitOps + Flagger》三册如何分界，避免重复定义。

本册依据两类材料重新编写：主来源是 `ai-workspace-services/knowledge` 仓库 `content/02-iac-devops` 及相关规范文档；补充来源是 `haitaopanhq/documents` 中与 Landing Zone、IaC 分层和 DevOps/IaC 关系匹配的历史稿。历史稿的日期不晚于 2026-08-20，知识库主分支提交则在 2026-11-21。凡涉及版本能力、State 键格式或「某云是否允许 Terraform」，以较新契约和官方文档边界为准，并在正文标明差异。附录给出资料匹配表，只列入实际读过、且与本册主题匹配的文件。

本册中的命令、HCL 与 YAML 均为**未在本次制作中执行的模板**，用来说明结构与顺序，不构成已验证的现网变更，也不代表任何环境已经完成验收。配置示例只使用主机名与 `auditor@host` 形式，不写实际 IP；敏感值只写抽象引用，不出现真实令牌、私钥或可直接使用的 Vault 路径。

## 2 场景与约束

### 2.1 真正要解决的问题

团队同时握有多家云与部分「只有控制台或简陋 API、官方 Terraform Provider 不完整」的主机时，常见失败不是「不会写几行 HCL」，而是下面几件事同时发生：

- 每个云自己一套 Backend，状态无法按同一契约编排，也无法做跨环境依赖门禁。
- 拓扑、账号、规格在 GitOps、工作流、模块仓库和手工表格里各写一份，渲染时用默认值补齐，看起来能跑，实际把 UAT 发到了生产域名或把两台主机写进同一份 state。
- 对没有纳入 Terraform 的存量主机执行 `apply` 或 `destroy`，用 state 去「接管」本不该接管的对象。
- 长期云密钥写进仓库或 CI 变量；日志、制品和计划输出里留下可复制的秘密。
- 把 Ansible 当第二套云资源供给器，或把 Terraform 的 `local-exec` 写成安装脚本，同一主机的网络与软件被两套工具同时改写。

这些问题在知识库的多云 IaC 网格系列、多云编排规划与 State 存储规范里被反复写成契约；历史 Landing Zone 稿则更早提出：先用环境隔离和账户分层把「能写错的范围」缩小。本册把这两条线索收成同一套交付方案，而不是再讲一遍「多云很重要」。

### 2.2 必须遵守的约束

**单一事实来源。** 环境、项目、云厂商、真实账号、管理模式和 State 命名空间，以版本化的声明为准（典型目录形态为 `resources/<project>/<env>/<provider>/*.yaml`）。工作流仓库可以有适配器、渲染器和编排代码，但不得再保留一份运行时权威环境矩阵。

**职责不得互相侵占。**

| 层 | 负责 | 不负责 |
|---|---|---|
| IaC（Terraform / OpenTofu） | 云资源、DNS 基础记录、独立 State、输出 CMDB | 操作系统配置、服务安装、把 existing 主机改造成 TF 资源 |
| GitOps 声明 | 非敏感期望状态：项目、环境、厂商、规格、管理模式 | Secret、State 本体、运行时临时令牌 |
| Artifacts | 构建并钉住镜像、Chart 或其他不可变构件 | 直接改云账号或改主机 |
| Playbooks（Ansible） | 主机、服务、数据库上的幂等执行，只消费 CMDB 与密钥引用 | 创建或销毁云资源，维护第二份拓扑 |
| 编排器 | 输入校验、授权、DAG 派发、等待与回执 | 自己实现 provider 或在业务失败时隐式 `destroy` |

**管理模式显式化。** 声明里的每一行都要写出 `management_mode`。`terraform` 行必须有独立 state 与独立锁；`existing` 行只产生 inventory/CMDB 事实，流水线不得对其调用 `terraform apply` 或 `destroy`。已有资源改由 Terraform 管理时，必须先改声明，再做 import 与无漂移 plan，而不是靠一次 apply「顺手接管」。

**身份与 State 分离。** Provider 运行时身份和 State 后端连接信息分开加载；Bootstrap 凭据只用于建立初始信任，不能替代日常 plan/apply 身份。UAT 的角色不得读写生产前缀。

**资源名与 State 空间一致。** 同一份 state 在所有触发路径上必须对应同一组资源名。若主机名随分支或手工参数变化，却共用同一个 workspace，Terraform 会把「旧名字」当成销毁、「新名字」当成新建。环境差异用环境后缀和独立 state key 表达，不用生产域名去区分非生产。

**禁止静默默认值。** 缺失的拓扑变量必须让渲染失败。不得用「看起来合法」的域名、网段或账号去填空。

**密钥与地址。** 正文和模板只出现 `secret-ref://<scope>/<name>` 这类抽象引用，以及 `console.svc.example`、`auditor@bastion.svc.example` 这类主机名。不写实际 IP，不把历史文稿中的内网地址、真实项目编号或可定位的 Vault 路径搬进本册。

### 2.3 本册明确不展开的内容

GitLab 或 Gitea 上的流水线产品能力、合并请求与 Runner 布局，见第 2、3 册。Flux、DocoCD、Flagger 与渐进发布，见第 4 册。本册只在边界页说明交接点：IaC 交出钉住的声明 SHA、state 标识和 CMDB；GitOps 控制器消费的是工作负载声明，而不是再写一套云账号矩阵。

## 3 参考架构

### 3.1 交付总图

图 1 是本册的参考架构。它不是某套现网的测绘，而是把知识库中的「声明 → 编排 → 适配器 → 回执」与历史 Landing Zone 的「环境 / 账户 / 项目 / 资源」分层合并后的设计图。

[[fig1]]

读这张图时抓住四条线：

1. **人只改声明和模块，不直接改云控制台作为常规路径。** 对话或工单里的需求先被改写成声明与模块变更，再进入计划。
2. **编排器是审计入口，不是第二套事实源。** 它读取钉住的声明 SHA，校验管理模式与 state key，按依赖顺序派发，并把回执写回运行记录。`all` 表示「读这一份矩阵」，不是「工作流里硬编码全部逻辑」。
3. **供给与配置是接力，不是并联双写。** Terraform/OpenTofu 先完成云资源并输出 CMDB；Ansible 只对 CMDB 里出现的主机执行。现有主机走 existing 适配器，写 inventory，不创建 tfstate。
4. **密钥始终在侧路。** 流水线用 OIDC 或同等联邦身份换取短期凭证，按抽象引用读取，用后即弃。

### 3.2 分层：把隔离做进路径里

历史 Landing Zone 稿把结构分成环境层、云账户层、项目层和资源层，并强调 SIT / UAT / PROD 不得混权。这一点仍然成立，但本册把它落实到 **State 键与权限前缀**，而不是只画组织树。

较新的状态存储规范使用如下规范键（模板，不含真实账号）：

```text
terraform/<environment>/<project>/<cloud>/<account>/<workspace>/terraform.tfstate
```

对应锁文件在同一前缀下，扩展名为 `.tflock`。非 Terraform 事实与运行回执使用并列前缀：

```text
inventory/<environment>/<project>/<cloud>/<account>/<workspace>.json
runs/<environment>/<project>/<cloud>/<account>/<workspace>/<run-id>.json
```

其中 `environment` 取 `sit` / `uat` / `prod` 等已声明值；`account` 必须是稳定的云账号或项目标识，不用会漂移的别名；`workspace` 是管理边界，不得把多个无关栈塞进同一份 state。

需要同时指出：2026-10 的多云 IaC 网格文章曾把键写成 `terraform/<provider>/<project>/<env>/<account>/<resource_group>.tfstate`，段序与较新规范不完全相同。这不是可以并存的「两种都对」。单一事实来源要求团队选定一种规范键，迁移时先登记旧键与新键，禁止直接覆盖未知对象。本册推荐采用较新的「环境在前、workspace 在后、文件名固定为 `terraform.tfstate`」形式，因为它与按环境做前缀授权更容易对齐。

历史稿里的模块分类（账户与组织、网络、监控、安全、计算存储、账单）适合作为 **模块目录的分类参考**，不要求第一次交付就建齐所有云产品的封装。最小可用集合通常是：身份与权限基线、网络与 DNS、计算或目标运行时、State 后端契约、CMDB 输出。监控与成本模块可以后补，但审计日志与加密不得缺省关闭。

### 3.3 身份与凭证的位置

知识库把运行时身份分成三类通道，本册只保留机制，不复制具体挂载路径：

- 一线公有云尽量走 OIDC 联邦（例如 AWS STS、GCP Workload Identity Federation、Azure Federated Identity）。Azure 在较新契约里仍被标明为「槽位预留、登录参数须先替换占位再允许 apply」，本册不把它写成已经完成的能力。
- 需要 API 令牌的厂商，由联邦身份登录密钥管理系统后，按环境读取短期令牌。
- State 后端使用独立的连接信息引用，例如 `secret-ref://iac-state/<env>`。这组信息只用于 Backend，不得拿去当云 provider 的访问密钥；反过来，云 provider 的短期令牌也不得用于 State 后端。

历史 Landing Zone 自动化章节已经提出「`backend` 配置只放非机密项、凭证用 OIDC 或临时注入」，方向正确。需要更新的是：不要把长期 CI Secret 当作首选；也不要把 DynamoDB 锁表写成现行默认（见第 6 章）。

## 4 方案与决策表

### 4.1 管理方式与工具选择

表 1 是本册的核心决策表。判断依据来自知识库的 Provider 登记契约、编排规划与 Ansible/IaC 边界规范，而不是对未测量环境的性能对比。

[[table1]]

说明：

- **Terraform 与 OpenTofu。** 知识库 `terraform-opentofu/` 目录在本次读取的主分支上只有雷达占位说明，没有可引用的版本对比或迁移白皮书。本册因此不编造二者的功能差、性能或许可证结论。实践建议是：选定一种实现并在流水线中钉住主版本；模块保持可移植的 HCL；Backend 与 provider 约束以该实现的官方文档为准。若团队已有一种实现的 State 与模块版本，不要为了「名字更新」而并行引入另一种去操作同一份 state。
- **Ansible 不是 Terraform 的替代写法。** 历史《IAC 与 Ansible Playbook 设计》正确强调「先基础设施、后配置」。需要舍弃或改写的是：静态 `hosts: web`、把公有读权限当作对象存储默认、以及在同一目录里暗示 Terraform 与 Ansible 可以各自维护一份主机清单。现行做法是 Ansible 动态清单来自 Terraform 输出的 CMDB，清单为空或缺字段时必须失败。
- **Pulumi、Crossplane、云厂商自有编排器。** 历史模块稿把 Pulumi 与 Terraform 并列。它们可以出现在组织的长期工具策略里，但不在本册最小路径中展开；知识库 `pulumi/` 同样只是占位。若引入第二套供给器，必须另开 state/决策记录，禁止对同一资源地址双写。
- **「某云有没有 Terraform」。** 较早的网格文章把部分轻量云一律标成 existing。较新契约写得更细：是否走 Terraform 由该行声明的 `management_mode` 决定；不能因为某厂商「曾经只能纳管」就永远禁止 import。改模式是一次显式迁移，不是默认行为。

### 4.2 模块、栈与环境目录

推荐把「可复用模块」和「环境数据」分开。模块仓库只保留模块、模板、渲染器与 Backend 代码；环境差异放在声明目录。业务栈通过钉住的模块版本组合网络、计算和 DNS，而不是在栈里复制一份模块。

历史流水线文稿给出的目录（`modules/`、`envs/<env>/backend.hcl`、`stacks/`）可以作为起步结构。需要改写的细节包括：环境名与现行声明保持一致（该稿出现过 `dit`，应视为笔误或旧称，不与 `sit` 混用）；`backend.hcl` 不写锁表产品的过时必选字段；模块 `source` 钉到 tag 或 commit，不允许默认跟踪浮动分支。

渲染若使用模板生成配置，拓扑输入必须是必填参数。不要在模块里写死声明路径，也不要为了兼容旧路径再复制一份拓扑。

### 4.3 从对话到代码的输入契约

一次合格的需求进入工程前，至少要能写成下列字段。缺任何一项，编排器应拒绝而不是猜测：

- 项目、环境、云厂商、真实账号（或明确的账号引用）
- 区域或抽象档位、资源身份、生命周期
- `management_mode` 与执行顺序
- 对应的 state 命名空间，或 existing 的 inventory 目标
- 是否涉及 DNS、是否允许破坏性变更
- 验收人、回滚边界（只回滚业务，还是允许基础设施回退）

这些字段既是 plan 的输入，也是回执里必须回写的身份。后面的 GitOps 发布控制器可以引用同一组项目/环境标识，但不在本册重新定义。

## 5 最小实施路径

图 2 把闭环画成可执行的阶段。它适用于「新建一条可审计的 IaC 交付通路」，也适用于把旧 state 迁到统一后端。每一步都是设计建议与契约要求的综合，不是对某一生产日的操作记录。

[[fig2]]

### 5.1 阶段 0：说清楚范围

用第 4.3 节的字段把第一个目标写死。建议先选一个有官方 provider、变更面小的命名空间做试点，而不是一开始就编排全部云账号。明确哪些主机是 existing，写进声明，避免试点流水线扫到它们。

### 5.2 阶段 1：控制面就绪

准备一个组织级的 **S3 兼容** State 服务（不一定等于「必须把 Backend 开在某一家公有云的对象存储产品上」——较新规范强调 Backend 不随资源所在云切换）。开启版本控制与服务端加密，按环境前缀授权。连接信息只存在密钥系统中，以 `secret-ref://iac-state/<env>` 注入流水线。

锁的能力必须打开，但实现要符合官方边界，见第 6.2 节。不要在未核对该 Terraform/OpenTofu 版本的情况下，把「已经彻底取消某一种锁」写成既成事实。

### 5.3 阶段 2：身份与权限基线

为运行身份与 Bootstrap 身份分别建信任，按环境、仓库、工作流和引用约束角色。UAT 角色不能读写生产 State 前缀，也不能读取生产密钥引用。生产 apply 必须经过受保护环境的审批。

模板（未执行）：

```text
# 概念步骤，不指向任何真实角色名或密钥路径
1) 在声明中登记 project / env / cloud / account / workspace
2) 为该环境创建 OIDC 信任与最小权限角色
3) 写入抽象引用 secret-ref://iac-state/<env>
   以及 secret-ref://provider-cred/<env>/<cloud>
4) 用只读身份检查：能 plan 指定前缀，不能列出其他环境前缀
```

### 5.4 阶段 3：声明、模块与静态检查

提交模块与声明的变更。CI 在 plan 之前做格式与策略扫描（如 terraform fmt/validate，以及 checkov、tflint、tfsec 一类工具）。扫描不能替代 plan，但可以挡住明显的公钥桶、开放管理端口和缺失加密。

历史 DevSecOps 方法论把「安全变成默认行为」概括为：IaC 扫描、plan 审计、分支保护与环境审批。这是本阶段的设计原则，不表示某一套工具已经在读者环境里配好。

### 5.5 阶段 4：计划、批准、执行

同一命名空间的 `plan` 与 `apply` 必须使用同一声明 SHA、同一账号和同一 state key。`deploy` 不得隐式执行 `destroy`。破坏性变更要在计划中被单独标出并获得额外批准。

模板（未执行）：

```bash
# 模板：在隔离的工作目录中，由流水线注入后端与 provider 引用
terraform init
terraform plan -out=tfplan -detailed-exitcode
# 退出码约定（以官方 CLI 为准）：
#   0  无变更
#   1  出错
#   2  有变更且计划成功写入
# 审批通过且退出码为 2 时：
terraform apply tfplan
```

迁移旧 Backend 时，先在空闲窗口对同一份 state 做迁移初始化，再用「零增加、零变更、零销毁」的 plan 证明搬迁本身没有改资源。若 plan 显示出乎意料的重建，停止执行，先检查资源名是否与 state 空间一致，或是否误用了另一套声明。

```bash
# 模板：仅用于 Backend 迁移后的一致性核对，本次未执行
terraform init -migrate-state
terraform plan -detailed-exitcode
# 若迁移成功且未改变资源，预期退出码为 0
```

对 `existing` 行，流水线只允许刷新 inventory，不允许 init/apply/destroy。

### 5.6 阶段 5：CMDB 交接与配置收敛

apply 成功后，Terraform 输出标准化 CMDB。Ansible 在连接前先核对清单：

```bash
# 模板：主机名来自声明，不用 IP；本次未执行
ansible-inventory -i inventory/terraform_cmdb.py --host console.svc.example
ansible-inventory -i inventory/terraform_cmdb.py --graph
ansible -i inventory/terraform_cmdb.py console.svc.example -m ping
```

清单必须能回答：`ansible_host` 是否来自当前输出、环境组是否正确、实例标识是否匹配、选择器是否只包含预期主机。随后按标签执行 `install`、`configure`、`validate`。服务变更用 handler 做有条件的 reload，先做配置检查再重载。

若需要人工审计登录，只使用受控入口与审计身份，例如 `auditor@bastion.svc.example`，而不是分发长期 SSH 私钥到个人笔记本。历史方法论主张「人进入主机必须可审计」；具体产品（云厂商会话管理或自建堡垒）按环境选择，本册不指定唯一品牌。

### 5.7 阶段 6：验收与回执

把声明 SHA、state key、计划摘要、CMDB 摘要、Ansible 回执和验收结果写入 `runs/.../<run-id>.json`。没有回执的 apply，在本方案里视为未完成，即使云控制台已经能看到资源。

## 6 安全与运维

### 6.1 权限与密钥

最小权限按「环境 × 账号 × 操作」裁剪。CI 只需 `id-token` 一类联邦权限去换取短期凭证，不存储长期 Access Key。密钥不得进入 Git、镜像、URL、计划附件或日志；涉及敏感变量的任务应避免打印值，但要保留足够的控制流诊断（状态码、失败前置条件）。

发现泄漏时，先吊销和轮换，再清理历史并记录影响范围。只从当前提交里删掉文件，不算完成处置。

生产与非生产的密钥引用必须物理隔离。历史验收清单把「UAT 凭据无法读取生产前缀」列为必测项，本册把它保留为上线门槛，而不是已经打勾的现网成绩。

### 6.2 State 锁、版本与官方边界

图 3 说明 State 的隔离、锁与漂移检查如何放在一起。

[[fig3]]

关于 S3 Backend 的原生锁，以 HashiCorp 官方文档为能力边界，而不是以某一篇文章的口号为准：

- Terraform 1.10 引入 S3 原生锁，当时是 **opt-in 的实验能力**，并且可以与 DynamoDB 锁同时使用，两边都要取得锁才继续。
- Terraform 1.11 起，`use_lockfile` 成为一般可用说明中的推荐路径；DynamoDB 锁被标记为废弃，迁移期允许两者并存，确认所有使用者升级后再移除旧字段。
- `use_lockfile` 默认仍为 `false`，必须显式打开。启用后，IAM/桶策略需要覆盖与 state 对象并列的 `.tflock`（Get/Put/Delete）。
- 官方强烈建议 State 桶打开版本控制，以便误删或错误 apply 后恢复。

因此：知识库网格文章里「全面启用 `use_lockfile`、舍弃 DynamoDB」应理解为 **针对已升级到支持该能力的版本的设计目标**；历史 Landing Zone 稿把 `dynamodb_table` 写进 `backend.hcl` 的示例，在新版本中属于需要更新的部分。本册建议在流水线中钉住 `>= 1.11` 的 Terraform 或等价的 OpenTofu 版本（若采用 OpenTofu，以其官方 Backend 说明为准，不把 Terraform 的版本号直接套用），再启用原生锁并打开版本控制。本次制作未在任何账户中验证上述开关。

较新规范还要求：Backend 使用统一的 S3 兼容参数，不按资源所在云切换 Backend 类型。云厂商只影响 provider。State 凭据与 provider 凭据互相不能替代。

### 6.3 漂移与日常运营

漂移不是「偶尔跑一次计划看看」，而是一种必须能解释的差异：

- **声明与 State：** 定期（或每次合并前）对每个命名空间做 plan。退出码 0 表示该命名空间与声明一致；退出码 2 表示有漂移或有未入账变更，必须有人认领。不得在无人认领时自动 apply。
- **云事实与 State：** 控制台热修、手工改安全组、厂商侧自动替换实例，都会造成漂移。处理方式是回到声明补齐，或在批准后导入；禁止长期「控制台为准、代码随后再改」。
- **existing 与 Terraform：** existing 的漂移由 inventory 刷新和 Ansible check/diff 观察，不交给 `terraform refresh` 去猜测。
- **资源重建类漂移：** 先核对是不是资源名与 state 空间不一致，或变量 fallback 导致域名/主机名变化。这类问题看起来像漂移，本质是身份设计错误，按第 2.2 节修复，而不是反复 apply。

对计划变配、快照恢复、保留 IP、DNS 和 import，不能把「plan 成功」当成「云厂商一定能按计划执行」。需要先做 provider 能力预检：例如不允许的降配、目标盘小于源盘的块级恢复，应在执行前失败。替换实例成功后，先验证新的身份与健康检查，再精确地从原 state 删除旧地址并 import，然后重新生成 CMDB。不得让后续 Ansible 继续消费旧清单。

每次 `state rm`、`import`、`destroy` 前列出精确 address/ID，保留后端已有版本作为恢复点，并在完成后核对该 ID 确实落在 state 中。

### 6.4 变更中的安全默认

- 对象存储与备份桶默认私有，历史示例里的公有读不应再作为起步模板。
- 管理入口不向公网敞开；审计访问走受控主机名。
- DNS 变更默认保守。编排规划里把「未明确授权则不改 DNS」作为防误切的设计，本册采纳为建议，而不是声称某环境已经如此配置。
- 不可变构件：下游部署钉住摘要或版本，不把未验证的每日浮动标签写进默认路径。

## 7 验收、回滚与排障

### 7.1 验收表

表 2 把上线前必须能证明的事项列成可勾选的验收表。它吸收了网格系列的验证项、编排规划的门禁和 DevSecOps 闭环，但 **全部写成待证项**：不沿用历史文稿里的「已完成」勾选，以免把他人当时的实验记录误当成读者环境的现状。

[[table2]]

补充说明：表中「并发锁」一项，只有在 Backend 确实启用了锁、且 IAM 已覆盖锁对象时才有意义。若仍运行在未开锁的旧 Backend 上，该项应先记为阻塞，而不是测试失败后再争论工具对不对。

### 7.2 回滚

回滚要先问「回滚的是哪一层」：

- **业务或配置：** 回滚到先前的不可变构件或 Playbook 标签，不自动 destroy 云资源。
- **错误 apply 但资源仍在：** 用 State 桶的版本或已保存的计划，恢复 state 后再 plan，确认下一步是改回声明还是补一次正向修正。
- **替换式变更失败：** 保留新实例证据，不要在未记录 ID 的情况下删除；回切流量或 DNS 必须使用主机名，并再次生成 CMDB。
- **destroy：** 默认不在业务失败时触发。共享服务、外部资源和 existing 对象必须排除在销毁范围之外，除非有单独审批。

没有回执、没有精确地址列表的回滚，本身就是一次新的事故源。

### 7.3 排障线索

| 现象 | 优先检查 | 不要做的事 |
|---|---|---|
| 第二个任务立刻失败，提示无法获取锁 | 是否有未结束的 run、`.tflock` 权限、锁超时策略 | 手工删除锁对象而不确认持有者 |
| plan 要销毁并重建一台主机 | 资源名是否随触发变量变化、是否共用了错误的 state key | 直接 apply「让它先恢复」 |
| 对 existing 主机出现 Terraform 变更 | 声明是否被改成 terraform，或路由是否忽略了 management_mode | 用 apply 去「同步」现网 |
| OIDC 或计划在认证阶段失败 | 信任条件（仓库、工作流、环境、引用）、角色是否环境隔离 | 把长期密钥写回 CI「先打通」 |
| Ansible 连错主机或清单为空 | CMDB 是否来自刚刚那一次 apply、选择器是否过宽 | 临时改静态 IP 清单 |
| 审批后的 apply 与已审 plan 不一致 | 是否用了另一份声明 SHA 或重新算 plan | 在生产上即时改变量再 apply |

## 8 与另外三册的边界

本页只划交接点，不重复后三册的正文。

- **第 2 册《GitLab DevOps 解决方案》。** 本册不规定 GitLab CI 语法、Runner 拓扑、环境保护规则的产品细节。历史 Landing Zone 中的 GitLab 流水线长稿不纳入本册正文，留给第 2 册评估。本册交给 GitLab 的是：同一套声明 SHA、state key、审批含义（plan 已审、existing 不可 apply）和 CMDB 契约。
- **第 3 册《Gitea DevOps 解决方案》。** 轻量自托管的仓库、Actions 或外部 CI 如何对接，由第 3 册写。本册同样只要求：无论托管在何处，Oidc 或等价联邦、密钥引用和环境隔离不能变弱。
- **第 4 册《DocoCD / Flux CD + GitOps + Flagger》。** 工作负载的声明式同步、渐进发布与自动回滚由第 4 册写。本册的 GitOps 一词，仅指 **基础设施拓扑声明** 作为 IaC 的输入；不要把它理解成「已经用 Flux 管理了集群工作负载」。交接物是钉住的镜像/Chart 标识、环境名和主机/集群入口的主机名，而不是再维护一份云账号表。

若某一变更同时改基础设施与工作负载，必须拆成可独立审批、可独立回滚的两段，并用同一次运行记录把二者的 SHA 关联起来。

## 9 落地清单

按优先级排列。完成前一项再扩大范围。

1. 选定唯一的 State 键规范，并登记准备迁移的旧键。
2. 准备 S3 兼容 Backend：版本控制、加密、按环境前缀授权、显式启用与版本匹配的锁。
3. 密钥全部改为抽象引用与短期凭证；检查仓库、流水线变量和日志中没有长期密钥。
4. 写明第一个命名空间的声明字段，包括 `management_mode`。
5. 模块与声明分仓或分目录，模块版本钉死，渲染输入必填。
6. 流水线实现「扫描 → plan → 人审 → apply → 写回执」，`deploy` 不隐式 `destroy`。
7. apply 后产生 CMDB，Ansible 只消费该清单，并在空清单时失败。
8. existing 主机单独声明，用流水线测试证明不会对其执行 Terraform。
9. 为 UAT 与生产做前缀隔离抽检；为同一 state 做并发锁抽检。
10. 准备回滚说明书：state 版本如何取、业务如何回退、何种情况绝对不 destroy。
11. 约定漂移巡检频率与认领人；控制台热修必须在约定时间内回到声明。
12. 把本册附录中仍有效的历史观点留在设计说明里，把已过时的 Backend 与公有读示例明确标为废弃。

## 10 来源、缺口与使用限制

### 10.1 主来源（knowledge）

仓库：`https://github.com/ai-workspace-services/knowledge`  
钉住提交：`4caf841d5e864c6f98f22750dd48a6e22003420c`（2026-11-21 08:19:39，Asia/Shanghai）  
该仓库根目录没有 `AGENTS.md`，本次按 `README.md` 的导航约定只读使用。

实际阅读并纳入本册论证的路径包括：

- `content/02-iac-devops/multi-cloud-iac-mesh/` 中文系列（导读与 01–05）
- `content/02-iac-devops/cloud-infrastructure-devsecops-baseline/README.md`
- `.../09-cloud-infrastructure-devsecops-baseline-closing-the-loop.md`
- `.../10-multi-cloud-orchestrator-architecture.zh.md`
- `.../11-cloud-oidc-bootstrap-contract.zh.md`
- `docs/reference/platform-ops-toolkit/05-cloud-infrastructure-and-iac/howto/terraform-state-storage-multicloud.md`
- 目录占位：`terraform-opentofu/README.md`、`ansible/README.md`（以及同目录下 `gitlab`、`gitea`、`fluxcd`、`pulumi` 等占位，后三者留给其他分册或范围外工具）

编写时还遵循本机工程规范中的基础设施即代码、配置即代码与 GitOps 声明交付原则（用于边界与红线，不把规范文本整章搬进本册）。

### 10.2 补充来源（documents 历史库）

仓库：`https://github.com/haitaopanhq/documents`  
钉住提交：`b3bc0ae0afa3c64a5b6a244ca2144ab7679f0e1b`（2026-08-20 19:59:39，Asia/Shanghai）  
该仓库同样没有 `AGENTS.md`。只匹配本册主题的已读文件见附录 A，不整库搬运。

### 10.3 官方资料（仅核实边界）

- HashiCorp Terraform 文档：S3 Backend、`use_lockfile`、DynamoDB 锁废弃说明，以及 1.10 升级说明中「原生锁在 1.10 为实验、可与 DynamoDB 并存」的表述。
- AWS Prescriptive Guidance 中关于 Terraform 1.11 起将 S3 原生锁视为一般可用、并建议 `required_version = ">= 1.11"` 的指导。以上均为能力边界，不是本册对读者账户的检测结果。

### 10.4 材料缺口

- 知识库中 Terraform/OpenTofu 与 Ansible 的专题目录几乎仍是雷达占位，缺少可引用的版本对照、模块标准和已验收的示例仓库快照。本册因此把工具选择写成决策原则，而不是「已验证的标准版本表」。
- `documents` 中 `cloud-neutral-reference/08-iac-ansible-gitops/` 只有提纲，没有可引用正文。
- `Cloud-Neutral/.../2.2-Deploying-with-K8s-and-Terraform.md` 标注 draft，正文过短，且含未核实的成本比例与写死网段，不作为方案依据。
- Landing Zone 若干章节（含跨云架构专章、部分自动化小节）仍是 TODO；`assets/diagram1.png`、`diagram2.jpg` 大小为 0，无法复用，本册图均为重绘。
- 知识库基线目录里有大量代际升级与故障复盘，属于特定环境的运行记录。本册吸收其中可一般化的原则（单向数据流、禁止隐式 destroy、回执与快照），不把那些现网指标、地址和个案写成通用成果。

### 10.5 使用限制

本文件用于方案沟通与实施准备。它不替代变更审批，不构成对任何云账户、密钥系统或生产环境的操作授权。实施时必须用当时钉住的官方文档与仓库提交再次核对。

## 附录 A 历史资料匹配表

表中只列入本次实际读过、并判断与「IaC 基础设施交付」相关的 `documents` 文件。永久链接均钉到提交 `b3bc0ae0afa3c64a5b6a244ca2144ab7679f0e1b`。未列入的目录（可观测性、面试、数据库方案、Keycloak、纯网络专题等）留给其他分册或确认无关，不在此假装已经匹配。

[[tableA]]
