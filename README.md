<p align="center">
  <img src="assets/icon.png" width="88" height="88" alt="UE PerfectWorld">
</p>

<h1 align="center">UE PerfectWorld</h1>

<p align="center">
  面向 Unreal Engine 项目的 Codex 插件，覆盖 C++、蓝图协作、多人 PIE 排查和代码审查。
</p>

<p align="center">
  <a href="CHANGELOG.md#106---2026-12-21"><strong>v1.0.6</strong></a> ·
  <a href="#快速上手">快速上手</a> ·
  <a href="#巡逻队案例">巡逻队案例</a> ·
  <a href="#技能一览">七个技能</a> ·
  <a href="#从旧版升级">升级</a> ·
  <a href="CHANGELOG.md">更新日志</a> ·
  <a href="LICENSE">MIT</a>
</p>

在 Codex 中打开 UE 工程，直接说想查什么、改什么，或者只想看方案。插件让 Codex 沿着真实调用方、项目配置和运行日志查证，并根据任务选择需要核对的 UE 规则。

> **试着问**　刚跑了一局双人 PIE，巡逻怪停了几秒。请对齐服务端和客户端日志，看看它后来有没有移动，以及这局实际验证了几个玩家。只排查。

## 快速上手

在支持 `codex plugin` 的终端中，将 GitHub 仓库添加为插件市场，再安装 UE PerfectWorld。插件装在 Codex 侧，UE 工程可直接使用现有目录结构。

```bash
codex plugin marketplace add 91pao/PerfectWorld
codex plugin add ue-perfectworld@perfectworld
codex plugin list --marketplace perfectworld --json
```

在 `installed` 数组中找到 `ue-perfectworld@perfectworld`，核对 `version` 为 `1.0.6`，`installed` 和 `enabled` 均为 `true`。在 UE 项目目录新开对话，试试下面这句。

> 用 UE PerfectWorld 检查当前工作区，告诉我找到了哪个 .uproject，以及有哪些可用的检索工具。

`ue-setup` 只读检查当前目录和父目录。RAG 服务和索引由项目另行提供，直接搜索项目文件也可完成查证。已有 `ue_rag_*` 工具时，先确认索引状态，再回到源码、配置或资产核实关键事实。[可选检索说明](references/ue-rag-integration.md)

## 巡逻队案例

一支巡逻队出现在第二名玩家附近。下面用同一个问题演示如何先查证、修正方案，再实施和复核。案例使用模拟距离和日志，具体规则由项目决定。

### 先对齐刷怪条件

> **查证与方案 · S1 + S2**　多人时巡逻队离谁多远才能刷？为什么会落进禁刷区？查一下采样、NavMesh 投影和实际投放用的是哪个点，先给方案。
>
> **修正条件**　距离取配置的最小采样半径。用投影后的队伍中心逐个检查有效玩家的水平距离。禁刷区只卡队伍中心，队员可以散布到边缘。每个队员仍要有完整路径。
>
> **实施 · S3**　按刚才修正的条件实现，只改规划器和对应测试。把第二名玩家和成员寻路失败都测到。

把最小采样半径设成 **60 米**，用几组能区分不同实现的输入检查最终代码。每行假定其余条件都满足。

| 场景 | 输入 | 预期结果 |
| --- | --- | --- |
| 配置生效 | 中心距最近玩家 65 米 | 通过距离检查，能发现写死 75 米的实现 |
| 第二名玩家靠近 | 中心距两名玩家分别为 110 米、35 米 | 拒绝该中心，能发现只检查首名玩家的实现 |
| 投影改变落点 | 采样点在禁刷区外，投影后的中心在区内 | 拒绝该中心 |
| 队形散布 | 中心合规，一名队员散入禁刷区边缘，路径完整 | 允许这次散布 |
| 成员不可达 | 中心合规，一名队员只有部分路径 | 成员寻路检查失败 |

### 再看一局 PIE

> **只读排查**　这局 Mob_7 报过一次无路径，它一直卡住了吗？这次能验证双人距离吗？

先用地图、局次、时间和进程找到当局的服务端日志，接上轮转文件。再沿同一个请求和角色还原事件。下面取自仓库的 `pie-run-and-retry` 样例。

```mermaid
sequenceDiagram
    participant S as 服务端请求 8
    participant M as 巡逻怪 Mob_7
    S->>M: 0.95 秒，移动中断，安排 5 秒后重试
    Note over S,M: 5.00 秒，采样时没有路径，仍在等待重试
    S->>M: 5.96 秒，移动请求获接收
    M-->>S: 随后位置发生变化，进入战斗
```

**这局能确认短暂停顿和后续移动。** 5.96 秒的记录只说明控制器接收了请求，后续位置变化才证明角色重新移动。服务端只记录到一名玩家成功入场，日志也缺少投放时的距离，双人距离规则仍待验证。[多人日志排查规则](references/ue-bugfix-discipline.md#pie-and-multiplayer-logs) · [完整回归场景](evals/skill-routing.json)

## 技能一览

日常对话可以直接描述任务。需要精确指定某个技能时，可使用表中的名称。

| 想做的事 | 技能 | 工作范围 |
| --- | --- | --- |
| 查崩溃、编译错误或对局日志 | [ue-investigate](skills/ue-investigate/SKILL.md) | 只读还原故障路径，说明证据、可能原因和下一项验证 |
| 比较方案、写 S2 或拿到可手贴的代码 | [ue-draft](skills/ue-draft/SKILL.md) | 只读给出取舍、改动位置和验收条件。手贴代码附定位和替换顺序 |
| 实现功能、修复问题 | [ue-implement](skills/ue-implement/SKILL.md) | 按最新确认的范围改文件，复查最终差异和最可能的回归 |
| 审查 diff 或核对手贴结果 | [ue-review](skills/ue-review/SKILL.md) | 只读报告问题位置、触发条件、后果和依据，标明验证缺口 |
| 查蓝图覆盖、UMG 绑定或编辑器配置 | [ue-blueprint](skills/ue-blueprint/SKILL.md) | 配合主任务核对 C++ 和资产各自负责的行为，列出编辑器检查项 |
| 给接手同事写中文开发文档 | [ue-dev-doc](skills/ue-dev-doc/SKILL.md) | 依据最终改动、评审和验证记录整理交付材料 |
| 检查项目和检索环境 | [ue-setup](skills/ue-setup/SKILL.md) | 只读定位工程与可选检索工具，报告已核实的状态 |

## 项目规则怎么用

同样是一行改动，给计数式多加一项和给发奖 RPC 放宽一个条件，需要检查的内容差别很大。插件按涉及的行为选取规则。[核心规则](references/ue-core-rules.md)

| 涉及的行为 | 重点检查 | 规则 |
| --- | --- | --- |
| RPC、复制、发奖 | 谁有权修改状态，重复请求会不会重复发放，失败后能否恢复 | [网络权威](references/ue-client-server-boundary-rules.md) · [交易](references/ue-economy-rpc-rules.md) |
| 共享名额、异步回调、对象池 | 谁先占用，哪些入口可能漏算，取消后的旧回调会不会释放新请求的名额 | [共享资源与生命周期](references/ue-architecture.md) |
| 多入口操作、UMG | 同一业务限制由谁执行，界面参数何时生效，下一次操作会读到什么 | [职责与状态](references/ue-project-consistency.md) · [界面参数](references/ue-ui-param-contract-rules.md) |
| 数据表和资产导入 | 连续导入两张表后，旧行、无关字段和各表的导入来源是否正确 | [编辑与导入](references/ue-edit-safety.md) |
| 性能优化 | 复杂度、遍历次数和实测耗时分别有什么证据，场景负载和构建是否可比 | [性能判断](references/ue-bugfix-discipline.md#timing-and-performance) |

### C++ 注释和作者标记

在采用 PerfectWorld 署名约定的项目里，先读改动位置前后的作者区间。给同事已有的 `.cpp` 实现补一段完整逻辑，且该处尚无标记覆盖时，才使用一对 `begin` 和 `end`。表达式末尾增加一个计数项时，直接保持表达式完整。

```cpp
return NoPathCount
    + InterGroupConflictCount
    + PlayerProximityCount;
```

头文件保留调用约定、单位和有效边界，作者标记留给符合条件的实现段。中文短注释默认省略句尾句号。整理旧注释时，可以直接指定“只清理这四个文件里我的标记”，其他作者的区间和文字都受保护。[注释规则与示例](references/ue-comment-log-rules.md) · [C++ 风格](references/ue-code-style.md)

## 从旧版升级

通过 GitHub 安装的用户先刷新市场，再安装更新后的插件。最后核对版本和启用状态，新开对话加载技能。

```bash
codex plugin marketplace upgrade perfectworld
codex plugin add ue-perfectworld@perfectworld
codex plugin list --marketplace perfectworld --json
```

如果 `marketplaceSource.sourceType` 是 `local`，请先更新 `marketplaceSource.source` 指向的本地仓库，再执行上面的后两条命令。

### 从 0.7.1 迁到 1.0.x

- **按需求开始**　可以直接要求“修复这个问题并复查”，也可以只做 S1 + S2。团队仍可沿用 S0 范围、S1 查证、S2 方案、S3 实施、S4 验证、S5 审查、S6 交付这些简称。
- **按任务协作**　`ue-setup` 改为只读检查，并发设置由使用者管理。采用多代理协作时，每个文件、资产和编辑器会话各有一个写入者，合并后复查最终结果。
- **明确操作范围**　实施请求覆盖范围内的排查、修改和复查。完整 UE 构建、长时间编译、打包、外部写入、提交和推送需要明确授权。源码检查、编译、PIE、联机和打包各自记录验证结果。

查看 [0.7.1 至 1.0.6 逐版变化](CHANGELOG.md#版本索引) 或 [0.7.1 版图解](https://github.com/91pao/PerfectWorld/blob/v0.7.1/README.md)。

## 开发与验证

在插件仓库根目录运行静态检查。

```bash
python -B tests/validate_plugin.py
```

脚本检查插件与市场清单、版本记录、7 个技能的元数据和引用路径，以及 26 个回归场景的数据结构。行为回归需要在独立对话里运行对应提示，检查实际文件差异和工具操作。注释样例另有脚本，可生成四个目标文件和一个范围外的对照文件，检查整理结果与重复执行效果。

[评测步骤](evals/README.md) · [场景清单](evals/skill-routing.json) · [项目案例](references/ue-incident-cases.md) · [反馈问题](https://github.com/91pao/PerfectWorld/issues)
