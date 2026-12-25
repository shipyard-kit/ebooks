#!/usr/bin/env python3
"""Additional architecture diagrams for the complete v0.1 PDF."""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from render_diagrams import (  # noqa: E402
    BLUE,
    BLUE_FILL,
    FILL,
    GREEN,
    GREEN_FILL,
    AMBER,
    AMBER_FILL,
    SIDE,
    SIDE_FILL,
    INK,
    LINE,
    MUTED,
    write_dot,
    render_dot,
)


def box(name: str, label: str, fill: str = FILL, color: str = LINE, **attrs) -> str:
    extra = " ".join(f'{k}="{v}"' for k, v in attrs.items())
    return f'  {name} [label="{label}", fillcolor="{fill}", color="{color}" {extra}];\n'


def dots() -> list[str]:
    names: list[str] = []

    write_dot(
        "c1-01-loop-is-not-workflow",
        f"""
        rankdir=LR;
        subgraph cluster_l {{
          label="私有截屏循环";
          labelloc=t; fontsize=16; fontname="Noto Sans CJK SC";
          color="{LINE}"; bgcolor="white";
          {box("a1", "截屏", BLUE_FILL, BLUE)}
          {box("a2", "模型决策", BLUE_FILL, BLUE)}
          {box("a3", "点击 / 输入", BLUE_FILL, BLUE)}
          a1 -> a2 -> a3 -> a1;
        }}
        subgraph cluster_r {{
          label="Harness Workflow 还缺这些环节";
          labelloc=t; fontsize=16; fontname="Noto Sans CJK SC";
          color="{AMBER}"; bgcolor="{AMBER_FILL}";
          {box("b1", "开会话", AMBER_FILL, AMBER)}
          {box("b2", "按需装配", AMBER_FILL, AMBER)}
          {box("b3", "步进与路由", AMBER_FILL, AMBER)}
          {box("b4", "权限闸门", AMBER_FILL, AMBER)}
          {box("b5", "验证与回退", AMBER_FILL, AMBER)}
          b1 -> b2 -> b3 -> b4 -> b5;
        }}
        a2 -> b3 [style=invis];
        """,
    )
    names.append("c1-01-loop-is-not-workflow")

    write_dot(
        "c1-02-workflow-eight-stages",
        f"""
        rankdir=TB;
        {box("wf", "Harness Workflow", AMBER_FILL, AMBER)}
        {box("s1", "1 开会话", AMBER_FILL, AMBER)}
        {box("s2", "2 按需装配 Skills / 记忆", AMBER_FILL, AMBER)}
        {box("s3", "3 步进", AMBER_FILL, AMBER)}
        {box("s4", "4 路由到某一路挂载", AMBER_FILL, AMBER)}
        {box("s5", "5 穿过权限闸门", AMBER_FILL, AMBER)}
        {box("s6", "6 执行与观察", AMBER_FILL, AMBER)}
        {box("s7", "7 验证", AMBER_FILL, AMBER)}
        {box("s8", "8 必要时调度或回退", AMBER_FILL, AMBER)}
        wf -> s1;
        s1 -> s2 -> s3 -> s4 -> s5 -> s6 -> s7 -> s8;
        s7 -> s3 [style=dashed, label="未通过则再步进", fontsize=13];
        """,
    )
    names.append("c1-02-workflow-eight-stages")

    write_dot(
        "c1-03-loop-then-orchestrate",
        f"""
        rankdir=TB;
        {box("loop", "截屏循环\\n（执行与观察的局部）", BLUE_FILL, BLUE)}
        {box("bus", "插件总线\\n登记 · 调用 · 权限 · 取消 · 回传", BLUE_FILL, BLUE)}
        {box("wf", "Harness Workflow 编排整条流", AMBER_FILL, AMBER)}
        loop -> bus [label="先挂上总线"];
        wf -> bus [label="再经总线派出调用"];
        """,
    )
    names.append("c1-03-loop-then-orchestrate")

    write_dot(
        "c2-01-route-decision",
        f"""
        rankdir=TB;
        {box("q1", "这一步有没有稳定、结构化的 API？", AMBER_FILL, AMBER)}
        {box("api", "走 API 挂载", GREEN_FILL, GREEN)}
        {box("q2", "必须看见 GUI，或要跨应用操作界面？", AMBER_FILL, AMBER)}
        {box("q3", "有没有结构化的浏览器接口？", AMBER_FILL, AMBER)}
        {box("br", "走浏览器挂载", BLUE_FILL, BLUE)}
        {box("desk", "走桌面挂载", SIDE_FILL, SIDE)}
        q1 -> api [label="有"];
        q1 -> q2 [label="没有"];
        q2 -> q3 [label="主要在网页内"];
        q2 -> desk [label="必须看系统 GUI / 跨应用"];
        q3 -> br [label="有"];
        q3 -> desk [label="没有，只能看像素"];
        """,
    )
    names.append("c2-01-route-decision")

    write_dot(
        "c2-02-three-capability-mounts",
        f"""
        rankdir=TB;
        {box("wf", "Harness Workflow · 路由这一步", AMBER_FILL, AMBER)}
        {box("bus", "同一条插件总线", BLUE_FILL, BLUE)}
        {box("api", "API 能力", GREEN_FILL, GREEN)}
        {box("br", "浏览器能力", BLUE_FILL, BLUE)}
        {box("desk", "桌面能力", SIDE_FILL, SIDE)}
        wf -> bus;
        bus -> api;
        bus -> br;
        bus -> desk;
        """,
    )
    names.append("c2-02-three-capability-mounts")

    write_dot(
        "c2-03-browser-on-bus",
        f"""
        rankdir=TB;
        {box("form", "挂载形态\\nMCP / Skills / plugin / Browser-Use 工具", FILL, LINE)}
        {box("bus", "插件总线契约", BLUE_FILL, BLUE)}
        {box("cap", "浏览器能力\\n打开页面 · 选择元素 · 键入 · 截图回传", SIDE_FILL, SIDE)}
        {box("obs", "观察结果回到总线\\n供下一步验证或改路", AMBER_FILL, AMBER)}
        form -> bus -> cap -> obs -> bus [constraint=true];
        """,
    )
    names.append("c2-03-browser-on-bus")

    write_dot(
        "c2-04-api-on-bus",
        f"""
        rankdir=LR;
        {box("step", "Workflow 某一步", AMBER_FILL, AMBER)}
        {box("bus", "总线：登记 / 调用 / 权限 / 取消 / 回传", BLUE_FILL, BLUE)}
        {box("api", "API / SDK / MCP 工具", GREEN_FILL, GREEN)}
        {box("ret", "结构化结果\\n便于验证", GREEN_FILL, GREEN)}
        step -> bus -> api -> ret -> bus;
        """,
    )
    names.append("c2-04-api-on-bus")

    write_dot(
        "c4-01-tool-to-toolset",
        f"""
        rankdir=LR;
        subgraph cluster_a {{
          label="旧的单工具契约";
          labelloc=t; fontname="Noto Sans CJK SC"; color="{LINE}";
          {box("t1", "screenshot", FILL, LINE)}
          {box("t2", "click / type", FILL, LINE)}
          {box("t3", "一次一个动作", FILL, LINE)}
        }}
        subgraph cluster_b {{
          label="Toolset 对齐后";
          labelloc=t; fontname="Noto Sans CJK SC"; color="{BLUE}";
          {box("u1", "成员工具仍单独登记", BLUE_FILL, BLUE)}
          {box("u2", "批量动作可作为一次调用", BLUE_FILL, BLUE)}
          {box("u3", "区域放大等新语义", BLUE_FILL, BLUE)}
        }}
        t3 -> u1 [style=invis];
        """,
    )
    names.append("c4-01-tool-to-toolset")

    write_dot(
        "c4-02-both-ends-align",
        f"""
        rankdir=TB;
        {box("model", "模型侧\\n按新契约发出成员工具 / 批量 / 放大", BLUE_FILL, BLUE)}
        {box("bus", "总线两端都要对齐同一份契约", AMBER_FILL, AMBER)}
        {box("rt", "运行时 / 挂载侧\\n能解析、鉴权、执行并按契约回传", GREEN_FILL, GREEN)}
        model -> bus -> rt;
        rt -> bus [label="回传", style=dashed];
        bus -> model [style=invis];
        """,
    )
    names.append("c4-02-both-ends-align")

    write_dot(
        "c4-03-contract-mismatch",
        f"""
        rankdir=LR;
        {box("send", "模型发出批量或新语义", SIDE_FILL, SIDE)}
        {box("old", "挂载只认旧的单步工具", FILL, LINE)}
        {box("fail", "调用失败、误执行或无法取消", AMBER_FILL, AMBER)}
        send -> old -> fail;
        """,
    )
    names.append("c4-03-contract-mismatch")

    write_dot(
        "c5-01-mounted-not-runnable",
        f"""
        rankdir=TB;
        {box("reg", "插件已登记到总线", GREEN_FILL, GREEN)}
        {box("call", "Workflow 发出调用", AMBER_FILL, AMBER)}
        {box("gate", "权限闸门\\n允许 / 拒绝 / 待审批", SIDE_FILL, SIDE)}
        {box("run", "才允许执行", GREEN_FILL, GREEN)}
        {box("stop", "动作不得先发生", AMBER_FILL, AMBER)}
        reg -> call -> gate;
        gate -> run [label="允许"];
        gate -> stop [label="拒绝或待批"];
        """,
    )
    names.append("c5-01-mounted-not-runnable")

    write_dot(
        "c5-02-approval-path",
        f"""
        rankdir=TB;
        {box("req", "高权限调用\\n例如桌面键入、写记忆、付款类 API", BLUE_FILL, BLUE)}
        {box("gate", "审批作为总线上的能力", SIDE_FILL, SIDE)}
        {box("human", "人审或策略引擎裁决", AMBER_FILL, AMBER)}
        {box("ok", "批准后经原调用回传继续", GREEN_FILL, GREEN)}
        {box("no", "拒绝则取消，不落地", FILL, LINE)}
        req -> gate -> human;
        human -> ok;
        human -> no;
        """,
    )
    names.append("c5-02-approval-path")

    write_dot(
        "c5-03-permission-scope",
        f"""
        rankdir=TB;
        {box("gate", "闸门要问清范围", AMBER_FILL, AMBER)}
        {box("p1", "谁可以截屏 / 键入", FILL, LINE)}
        {box("p2", "连哪一台桌面、哪个浏览器域", FILL, LINE)}
        {box("p3", "哪些 API、哪些记忆读写", FILL, LINE)}
        {box("p4", "取消范围覆盖哪一次调用", FILL, LINE)}
        gate -> p1;
        gate -> p2;
        gate -> p3;
        gate -> p4;
        """,
    )
    names.append("c5-03-permission-scope")

    write_dot(
        "c6-01-claim-vs-verify",
        f"""
        rankdir=LR;
        {box("claim", "Agent 说这一步做完了", FILL, LINE)}
        {box("wf", "Workflow 还不能收束", AMBER_FILL, AMBER)}
        {box("ver", "按契约做验证\\n对照状态、回传或观察", GREEN_FILL, GREEN)}
        claim -> wf -> ver;
        """,
    )
    names.append("c6-01-claim-vs-verify")

    write_dot(
        "c6-02-verify-sources",
        f"""
        rankdir=TB;
        {box("ver", "验证要从总线回传取证", AMBER_FILL, AMBER)}
        {box("v1", "API：读结构化返回或再查询", GREEN_FILL, GREEN)}
        {box("v2", "浏览器：DOM 或约定截图", BLUE_FILL, BLUE)}
        {box("v3", "桌面：截屏对照约定区域", SIDE_FILL, SIDE)}
        {box("v4", "记忆：写入后可再读回", FILL, LINE)}
        ver -> v1;
        ver -> v2;
        ver -> v3;
        ver -> v4;
        """,
    )
    names.append("c6-02-verify-sources")

    write_dot(
        "c6-03-verify-fail-path",
        f"""
        rankdir=TB;
        {box("act", "执行与观察完成", BLUE_FILL, BLUE)}
        {box("ver", "验证", AMBER_FILL, AMBER)}
        {box("ok", "通过，进入下一步", GREEN_FILL, GREEN)}
        {box("fail", "未通过", SIDE_FILL, SIDE)}
        {box("r1", "重试原路", FILL, LINE)}
        {box("r2", "改路由", FILL, LINE)}
        {box("r3", "回退并停止", AMBER_FILL, AMBER)}
        act -> ver;
        ver -> ok [label="通过"];
        ver -> fail [label="失败"];
        fail -> r1;
        fail -> r2;
        fail -> r3;
        """,
    )
    names.append("c6-03-verify-fail-path")

    write_dot(
        "c7-01-subagent-vs-teams",
        f"""
        rankdir=LR;
        subgraph cluster_a {{
          label="子代理";
          labelloc=t; fontname="Noto Sans CJK SC"; color="{LINE}";
          {box("p", "父会话派出", FILL, LINE)}
          {box("s", "短任务、结果交回", BLUE_FILL, BLUE)}
          p -> s;
        }}
        subgraph cluster_b {{
          label="Agent Teams";
          labelloc=t; fontname="Noto Sans CJK SC"; color="{SIDE}";
          {box("lead", "Lead 主持", SIDE_FILL, SIDE)}
          {box("t1", "队友独立会话", GREEN_FILL, GREEN)}
          {box("t2", "共享任务清单", AMBER_FILL, AMBER)}
          {box("t3", "总线消息交办", BLUE_FILL, BLUE)}
          lead -> t1;
          lead -> t2;
          lead -> t3;
        }}
        s -> lead [style=invis];
        """,
    )
    names.append("c7-01-subagent-vs-teams")

    write_dot(
        "c7-02-teams-structure",
        f"""
        rankdir=TB;
        {box("lead", "Lead 会话", SIDE_FILL, SIDE)}
        {box("list", "共享任务清单", AMBER_FILL, AMBER)}
        {box("bus", "同一条插件总线", BLUE_FILL, BLUE)}
        {box("m1", "队友 A 独立会话", GREEN_FILL, GREEN)}
        {box("m2", "队友 B 独立会话", GREEN_FILL, GREEN)}
        lead -> list;
        lead -> bus;
        list -> m1;
        list -> m2;
        bus -> m1;
        bus -> m2;
        m1 -> list [style=dashed, label="回写状态"];
        m2 -> list [style=dashed];
        """,
    )
    names.append("c7-02-teams-structure")

    write_dot(
        "c7-03-when-teams",
        f"""
        rankdir=TB;
        {box("q", "这一步需要多角色并行、长期协同吗？", AMBER_FILL, AMBER)}
        {box("sub", "子代理就够了\\n单目标、短交办、结果收回", GREEN_FILL, GREEN)}
        {box("team", "交给 Agent Teams\\n独立会话 + 共享任务 + 总线消息", SIDE_FILL, SIDE)}
        q -> sub [label="不需要"];
        q -> team [label="需要"];
        """,
    )
    names.append("c7-03-when-teams")

    write_dot(
        "c8-01-sessions-on-bus",
        f"""
        rankdir=TB;
        {box("bus", "同一条插件总线", BLUE_FILL, BLUE)}
        {box("s1", "会话 A", GREEN_FILL, GREEN)}
        {box("s2", "会话 B", SIDE_FILL, SIDE)}
        {box("s3", "会话 C / 队友会话", AMBER_FILL, AMBER)}
        bus -> s1;
        bus -> s2;
        bus -> s3;
        """,
    )
    names.append("c8-01-sessions-on-bus")

    write_dot(
        "c8-02-isolation",
        f"""
        rankdir=TB;
        {box("iso", "交办前先隔离", AMBER_FILL, AMBER)}
        {box("k", "会话键与任务键", BLUE_FILL, BLUE)}
        {box("art", "产物目录按会话 / 任务隔离", GREEN_FILL, GREEN)}
        {box("perm", "权限范围绑在本次会话", SIDE_FILL, SIDE)}
        {box("can", "取消只停本调用，不误伤旁路", FILL, LINE)}
        iso -> k;
        iso -> art;
        iso -> perm;
        iso -> can;
        """,
    )
    names.append("c8-02-isolation")

    write_dot(
        "c8-03-handoff",
        f"""
        rankdir=LR;
        {box("a", "会话 A 要交办", FILL, LINE)}
        {box("bus", "经总线发消息 / 登任务", BLUE_FILL, BLUE)}
        {box("b", "会话 B 在自己的工作区执行", GREEN_FILL, GREEN)}
        {box("no", "不直接改对方文件或权限", AMBER_FILL, AMBER)}
        a -> bus -> b;
        a -> no [style=dashed, label="禁止直连踩踏"];
        """,
    )
    names.append("c8-03-handoff")

    write_dot(
        "c9-01-assemble-workflow",
        f"""
        rankdir=TB;
        {box("s1", "开会话", AMBER_FILL, AMBER)}
        {box("s2", "按需装配 Skills / 记忆", AMBER_FILL, AMBER)}
        {box("s3", "步进", AMBER_FILL, AMBER)}
        {box("s4", "路由：API / 浏览器 / 桌面 / Teams", BLUE_FILL, BLUE)}
        {box("s5", "权限与审批闸门", SIDE_FILL, SIDE)}
        {box("s6", "执行与观察", GREEN_FILL, GREEN)}
        {box("s7", "验证", GREEN_FILL, GREEN)}
        {box("s8", "调度、停止或回退", FILL, LINE)}
        s1 -> s2 -> s3 -> s4 -> s5 -> s6 -> s7 -> s8;
        """,
    )
    names.append("c9-01-assemble-workflow")

    write_dot(
        "c9-02-on-demand-memory",
        f"""
        rankdir=TB;
        {box("wf", "按需装配", AMBER_FILL, AMBER)}
        {box("sk", "Skills 说明书", BLUE_FILL, BLUE)}
        {box("mem", "记忆读写", SIDE_FILL, SIDE)}
        {box("bus", "都作为总线挂载，而不是一开场全部塞进上下文", GREEN_FILL, GREEN)}
        wf -> sk -> bus;
        wf -> mem -> bus;
        """,
    )
    names.append("c9-02-on-demand-memory")

    write_dot(
        "c9-03-end-to-end",
        f"""
        rankdir=LR;
        {box("user", "用户目标", FILL, LINE)}
        {box("wf", "Workflow", AMBER_FILL, AMBER)}
        {box("bus", "插件总线", BLUE_FILL, BLUE)}
        {box("caps", "API / 浏览器 / 桌面\\n记忆 / 审批 / Teams", SIDE_FILL, SIDE)}
        {box("out", "经验证的结果", GREEN_FILL, GREEN)}
        user -> wf -> bus -> caps;
        caps -> bus [label="回传"];
        wf -> out [style=dashed, label="验证通过"];
        """,
    )
    names.append("c9-03-end-to-end")

    write_dot(
        "c10-01-stop-cancel",
        f"""
        rankdir=TB;
        {box("stop", "要停下来", AMBER_FILL, AMBER)}
        {box("bus", "取消必须穿过总线", BLUE_FILL, BLUE)}
        {box("one", "停这一次调用", GREEN_FILL, GREEN)}
        {box("sess", "停这一次会话", SIDE_FILL, SIDE)}
        {box("all", "停整条 Workflow", FILL, LINE)}
        stop -> bus;
        bus -> one;
        bus -> sess;
        bus -> all;
        """,
    )
    names.append("c10-01-stop-cancel")

    write_dot(
        "c10-02-rollback",
        f"""
        rankdir=TB;
        {box("fail", "验证失败，或铺太满要收", AMBER_FILL, AMBER)}
        {box("rb", "回退", SIDE_FILL, SIDE)}
        {box("u1", "撤销未完成调用", FILL, LINE)}
        {box("u2", "恢复到上一验证点", GREEN_FILL, GREEN)}
        {box("u3", "必要时改路由再跑", BLUE_FILL, BLUE)}
        fail -> rb;
        rb -> u1;
        rb -> u2;
        rb -> u3;
        """,
    )
    names.append("c10-02-rollback")

    write_dot(
        "c10-03-staged-mounts",
        f"""
        rankdir=LR;
        {box("few", "先少挂一点\\n只装配本步需要的能力", GREEN_FILL, GREEN)}
        {box("need", "下一步需要时再挂", BLUE_FILL, BLUE)}
        {box("full", "不要一开场挂满桌面、浏览器、全部 API 和记忆", AMBER_FILL, AMBER)}
        few -> need;
        need -> full [style=dashed, label="避免"];
        """,
    )
    names.append("c10-03-staged-mounts")

    write_dot(
        "k-01-kernel-bus-workflow",
        f"""
        rankdir=TB;
        {box("kern", "开源 Agent 内核\\n会话、模型调用、工具循环", FILL, LINE)}
        {box("bus", "插件总线契约\\n登记、调用、权限、取消、回传", BLUE_FILL, BLUE)}
        {box("wf", "Harness Workflow\\n编排、路由、验证、回退", AMBER_FILL, AMBER)}
        kern -> bus;
        wf -> bus;
        """,
    )
    names.append("k-01-kernel-bus-workflow")

    write_dot(
        "bu-01-crawler-to-browser-use",
        f"""
        rankdir=LR;
        {box("c1", "请求级抓取\\n发请求、解析 HTML / 接口\\n不必渲染页面", FILL, LINE)}
        {box("c2", "浏览器脚本\\n打开真实页面\\n按固定步骤点击、填写", FILL, LINE)}
        {box("c3", "AI Browser Use\\n按目标观察页面\\n再决定下一步操作", BLUE_FILL, BLUE)}
        c1 -> c2 -> c3;
        """,
    )
    names.append("bu-01-crawler-to-browser-use")

    write_dot(
        "bu-02-constraints-to-gate",
        f"""
        rankdir=LR;
        subgraph cluster_l {{
          label="站点一侧的约束（背景，不是绕过对象）";
          labelloc=t; fontsize=16; fontname="Noto Sans CJK SC";
          color="{AMBER}"; bgcolor="{AMBER_FILL}";
          {box("k1", "验证码", AMBER_FILL, AMBER)}
          {box("k2", "设备 / 浏览器指纹", AMBER_FILL, AMBER)}
          {box("k3", "频率限制", AMBER_FILL, AMBER)}
          {box("k4", "WAF / 机器人管理", AMBER_FILL, AMBER)}
          {box("k5", "行为检测与反自动化策略", AMBER_FILL, AMBER)}
          {box("k6", "robots.txt、服务条款、授权", AMBER_FILL, AMBER)}
        }}
        {box("gate", "权限闸门与合规边界\\n能否打开该域、能否键入、未授权则停止", GREEN_FILL, GREEN)}
        k1 -> gate;
        k2 -> gate;
        k3 -> gate;
        k4 -> gate;
        k5 -> gate;
        k6 -> gate;
        """,
    )
    names.append("bu-02-constraints-to-gate")

    write_dot(
        "bu-03-browser-use-on-bus",
        f"""
        rankdir=TB;
        {box("form", "挂载形态\\nBrowser-Use 工具 / MCP 浏览器服务 / 运行时 plugin", FILL, LINE)}
        {box("bus", "插件总线契约\\n登记、调用、权限、取消、回传", BLUE_FILL, BLUE)}
        {box("cap", "浏览器能力\\n打开页面 · 观察结构或截图 · 操作 · 回传", SIDE_FILL, SIDE)}
        {box("wf", "Harness Workflow\\n经总线派出，不把私有爬虫脚本当成一条流", AMBER_FILL, AMBER)}
        form -> bus;
        wf -> bus;
        bus -> cap;
        cap -> bus [label="观察与结果回传", fontsize=13];
        """,
    )
    names.append("bu-03-browser-use-on-bus")

    write_dot(
        "bu-04-both-are-trends",
        f"""
        rankdir=LR;
        {box("bus", "同一条插件总线", BLUE_FILL, BLUE)}
        subgraph cluster_l {{
          label="更常见、覆盖面更大的路径";
          labelloc=t; fontsize=16; fontname="Noto Sans CJK SC";
          color="{BLUE}"; bgcolor="{BLUE_FILL}";
          {box("bu", "Browser Use\\n主要发生在网页里的步骤", BLUE_FILL, BLUE)}
        }}
        subgraph cluster_r {{
          label="浏览器覆盖不到时仍需要";
          labelloc=t; fontsize=16; fontname="Noto Sans CJK SC";
          color="{GREEN}"; bgcolor="{GREEN_FILL}";
          {box("cu", "Computer-Use\\n原生 C/S、系统设置、跨应用 GUI", GREEN_FILL, GREEN)}
        }}
        bus -> bu;
        bus -> cu;
        """,
    )
    names.append("bu-04-both-are-trends")

    return names


def main():
    for name in dots():
        png = render_dot(name)
        print("png", png, png.stat().st_size)


if __name__ == "__main__":
    main()
