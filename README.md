<p align="center">
  <img src="assets/icon.png" width="84" height="84" alt="UE PerfectWorld">
</p>

<h1 align="center">UE PerfectWorld</h1>

<p align="center"><strong>面向 Unreal Engine 团队的 Codex 开发插件</strong></p>

<p align="center">
  <a href="#快速上手">快速上手</a> ·
  <a href="#技能一览">七个技能</a> ·
  <a href="#工作方式">工作方式</a> ·
  <a href="#工程经验">工程经验</a> ·
  <a href="#团队协作">团队协作</a> ·
  <a href="#从旧版升级">升级</a> ·
  <a href="CHANGELOG.md">更新日志</a>
</p>

**UE PerfectWorld** 把 UE 团队的开发约定、排障方法和评审经验整理成七个 Codex 技能和一套按需查阅的工程规则。你可以用自然语言让 Codex 在现有工程里设计方案、实现功能、排查故障、审查改动，或为接手的同事撰写中文开发文档。

**“改了角色移速，为什么进游戏还是原来的速度？”** 这个问题可能涉及 C++ 默认值、蓝图子类覆盖和服务端同步。插件会引导 Codex 从角色实际读取的值往回查，找出谁在什么时机写入了它，再指出哪些环节需要在编辑器或联机环境中确认。

```mermaid
flowchart LR
    T["任务目标<br/>先讨论、直接改、只审查"] --> C["UE PerfectWorld<br/>选择技能与专项检查"]
    P["项目证据<br/>源码、配置、资产、日志"] --> C
    R["团队经验<br/>工程约定、历史案例"] --> C
    C --> A["只读分析<br/>故障原因、方案、审查意见"]
    C --> B["实施与复查<br/>文件改动、验证结果"]
    C --> D["交接材料<br/>编辑器步骤、开发文档"]
    style C fill:#163957,stroke:#4687ad,color:#fff
```

## 快速上手

插件安装在 Codex 里。使用支持 `codex plugin` 的终端，添加插件市场、安装插件并检查状态。

```bash
codex plugin marketplace add 91pao/PerfectWorld
codex plugin add ue-perfectworld@perfectworld
codex plugin list --marketplace perfectworld --json
```

在输出中找到 `ue-perfectworld@perfectworld`，确认 `installed` 与 `enabled` 都是 `true`。在工程目录新开对话，先试一次只读检查。

> 用 UE PerfectWorld 检查当前工作区，告诉我找到了哪个 .uproject，项目检索工具是否可用。

如果刚改完一个组件，也可以直接从代码审查开始。

> 审查当前 diff，重点看交互组件销毁后还有哪些回调可能执行。给出触发条件、代码位置和影响，只做审查。

默认通过工作区搜索定位文件。项目若提供 `ue_rag_*` 检索工具，Codex 会在使用前检查索引状态，再用源码、配置或资产核实结果。[可选检索说明](references/ue-rag-integration.md)

## 技能一览

直接描述目标即可。比如排查 UMG 按钮失效时，故障排查技能负责追踪事件，蓝图技能协助核对资产和绑定。如果工作区只能看到 C++ 源码，Codex 会列出需要在编辑器里确认的步骤。

| 任务 | 可以这样问 | 你会拿到 |
| --- | --- | --- |
| [方案设计 · ue-draft](skills/ue-draft/SKILL.md) | 这段交互逻辑放在 ActorComponent 还是 Subsystem 更合适？ | 结合现有调用方、生命周期和依赖关系的取舍，建议改动位置与验收条件 |
| [开发与修复 · ue-implement](skills/ue-implement/SKILL.md) | 给交互组件增加完成通知，沿用现有委托写法，直接实现。 | 范围内的文件改动、受影响的调用方和实际验证结果 |
| [故障排查 · ue-investigate](skills/ue-investigate/SKILL.md) | 只有第二个客户端进场时报 Accessed None，帮我找第一次出错的位置。 | 从症状追到触发路径的证据、可能原因和能区分不同原因的检查方法 |
| [代码审查 · ue-review](skills/ue-review/SKILL.md) | 看看这次背包改动会不会让旧入口绕过容量检查。 | 按影响排序的具体问题、触发条件和代码依据，以及仍待验证的路径 |
| [蓝图协作 · ue-blueprint](skills/ue-blueprint/SKILL.md) | 按钮点了没反应，帮我核对 C++ 事件和 UMG 绑定。 | 相关接口、资产、绑定时机和编辑器核对步骤 |
| [开发文档 · ue-dev-doc](skills/ue-dev-doc/SKILL.md) | 把这次存档迁移写成给接手同事的开发文档。 | 根据最终差异和验证记录撰写的中文说明，涵盖设计取舍、兼容性和待验证项 |
| [环境检查 · ue-setup](skills/ue-setup/SKILL.md) | 确认当前工作区对应哪个 UE 工程。 | 工程路径、可用检索工具和索引状态 |

## 工作方式

Codex 根据你想要的结果选择技能。各个技能共用一套核心规则，约定可以改哪里、需要核对哪些项目事实、交付时要说明什么。具体的 UE 检查跟着任务走，改界面时关注数据来源与绑定，涉及发奖时再核对服务端权限和交易状态。

例如，背包里已有一个未读标记，现在主界面也要显示它。

| 你现在需要什么 | Codex 会关注什么 |
| --- | --- |
| **先讨论方案** | 找出谁保存未读状态、谁有权清除它，判断两个界面能否共用已有的数据和事件。 |
| **直接实现** | 核对现有数据源，接入主界面的刷新与解绑逻辑，检查关闭、重开和已读同步。 |
| **我来手动贴代码** | 标明文件、替换位置、关联片段和应用顺序，在对话里给出可粘贴的代码。[手贴代码约定](references/ue-paste-code-gate.md) |
| **只看现有改动** | 对照实际 diff，检查打开界面是否意外清掉未读状态，以及一个入口确认已读后另一个入口是否还显示旧值。 |

**规划、排查、手贴代码和单独审查都保持只读。** 明确要求实现或修复后，Codex 可以在指定范围内查证、修改并复查。中途修正需求时，新的决定会同时进入实现和验收条件。完整 UE 构建、长时间编译、打包、外部写入、提交和推送需要明确授权。[核心规则](references/ue-core-rules.md)

## 工程经验

团队曾遇到过一个共享点位问题。任务先占点时，增援会避让。调换顺序后，旧入口却绕过了占用检查。插件把这段经验提炼成可以复用的检查方法，遇到共享资源就核对双方的真实入口、占用顺序和释放时机。[项目案例](references/ue-incident-cases.md)

| 工程场景 | 值得追问的问题 | 对应规则 |
| --- | --- | --- |
| C++、反射与蓝图 | 新接口的模块依赖是否可见？蓝图子类是否覆盖了默认值？已有调用方如何初始化？ | [C++ 规范](references/ue-code-style.md) · [接口与状态](references/ue-project-consistency.md) |
| 网络、RPC 与交易 | 谁确认请求者身份？断线重试会不会重复发放奖励？背包满时领取状态何时写入？ | [网络权威](references/ue-client-server-boundary-rules.md) · [事务处理](references/ue-economy-rpc-rules.md) |
| 异步加载、对象池与共享占用 | 请求取消后名额是否释放？组件复用后，旧回调还能改动新请求吗？ | [共享资源与生命周期](references/ue-architecture.md) |
| UMG 与界面参数 | 不同入口传入的数据是否一致？界面重建时由谁刷新、确认和清理状态？ | [界面参数](references/ue-ui-param-contract-rules.md) |
| DataTable 与资产导入 | 连续导入两张表并重复一轮后，旧行、平台覆盖值和各自的 CSV 来源是否正确？ | [编辑与导入](references/ue-edit-safety.md) |
| 多人 PIE 与日志 | 服务端实际接入了哪些玩家？不同进程记录的是同一局、同一个请求吗？重试后发生了什么？ | [多人日志排查](references/ue-bugfix-discipline.md#pie-and-multiplayer-logs) |

### 验证结果怎么看

把两次完整遍历合并为一次，可以从代码核实遍历次数减半。要回答“帧耗时降低了多少”，还需要同场景、同负载和同构建条件下的计时。交付时，Codex 会说明结论来自源码检查、编译、编辑器、PIE、联机还是打包验证，并列出影响判断的验证缺口。[性能分析](references/ue-bugfix-discipline.md#timing-and-performance) · [交付前复查](references/ue-self-review.md)

## 团队协作

**沿用项目约定**　实现前先看同模块里负责相同行为的代码，复用现有接口、配置和命名习惯。涉及团队署名时，结合改动位置、代码归属和已有标记确定范围，保护其他人的修改。[注释与署名约定](references/ue-comment-log-rules.md)

**按需要分工**　小改动可以在一次对话里完成。跨模块任务在允许使用多代理时，可以并行查调用方、配置和测试。每个文件、资产和编辑器会话由一名写入者负责，整合后再核对最终差异和受影响路径。

**用阶段名沟通**　团队可以按需组合 S0 到 S6 的简称。“先做 S1 + S2”会得到查证结果和实施方案，“按刚才确认的范围进入 S3”则开始改动。

| S0 | S1 | S2 | S3 | S4 | S5 | S6 |
| --- | --- | --- | --- | --- | --- | --- |
| 明确范围 | 查证现状 | 设计方案 | 代码实施 | 验证行为 | 审查改动 | 交付结果 |

## 从旧版升级

通过 GitHub 添加插件市场的用户，运行以下命令刷新来源、更新插件并检查启用状态，随后新开对话。

```bash
codex plugin marketplace upgrade perfectworld
codex plugin add ue-perfectworld@perfectworld
codex plugin list --marketplace perfectworld --json
```

如果 `marketplaceSource.sourceType` 为 `local`，先更新 `marketplaceSource.source` 指向的本地仓库，再执行上面的后两条命令。[正式发布](https://github.com/91pao/PerfectWorld/releases) · [逐版更新日志](CHANGELOG.md)

## 维护与评测

[skills/](skills/) 存放任务入口，[references/](references/) 存放工程规则和案例，[evals/](evals/) 提供回归场景。在仓库根目录运行静态检查，核对插件清单、版本记录、技能元数据、引用路径和场景结构。

```bash
python -B tests/validate_plugin.py
```

评估技能在实际任务中的表现时，按场景准备独立工作区和新对话，检查它选择了哪些技能、读写了哪些文件、执行了哪些验证。可复现的问题可以连同提示、预期结果和实际差异一起提交。[评测方法](evals/README.md) · [反馈问题](https://github.com/91pao/PerfectWorld/issues) · [MIT 许可](LICENSE)
