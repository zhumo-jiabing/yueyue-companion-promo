<div align="center">

<img src="readme-hero.png" alt="玥玥 · 心灵同行者" width="820">

# 玥玥 · 心灵同行者

**不是助手，是坐在你旁边的那个「人」。**

本地优先的 Windows 桌面 AI 同行者 · 内测中 · 免费

[**↓ 下载内测版**](https://github.com/zhumo-jiabing/yueyue-download/releases/latest) ·
[官网介绍页](https://magnificent-gaufre-629323.netlify.app/) ·
[更新日志](CHANGELOG.md)

</div>

---

> **这个仓库放什么**：她的介绍、截图、更新日志、设计与许可说明。
> **源码不在这里**：核心程序是闭源的，只保留在私有仓库。
> **安装包也不在这里**：[`yueyue-download`](https://github.com/zhumo-jiabing/yueyue-download) 才是下载入口。

---

## 下载（Windows 10 / 11 · 64 位）

| 你要下什么 | 去哪 |
|---|---|
| **安装包**（约 243 MB） | [`yueyue-download` → Releases](https://github.com/zhumo-jiabing/yueyue-download/releases/latest) |
| 安装说明（文字，先看这个） | 同一个 Release 里的 `INSTALL-*.txt` |
| 校验和 | 同一个 Release 里的 `SHA256SUMS-*.txt` |

**三步装完**：

1. 打开 [下载页](https://github.com/zhumo-jiabing/yueyue-download/releases/latest)，点 `Yueyue-Setup-0.3.0-beta.17.exe`
2. 双击安装；SmartScreen 弹窗时点「更多信息 → 仍要运行」（安装包未签名，这是我们目前的状态，不瞒你）
3. 装完打开，选年龄档 → 勾选同意 → 定制她的性格 → 进入安全屋

**她没有内置 API Key**：第一次用要在「设置 → 模型」里填自己的（DeepSeek / 智谱 / 任意 OpenAI 兼容端点都行）。这一步是必须的，因为她不会替你付钱。

---

## 宣传页

![玥玥分享卡](web/og-1200x630.png)

线上：https://magnificent-gaufre-629323.netlify.app/  
源文件：[web/landing.html](web/landing.html) · 打赏页：[web/support.html](web/support.html) · 设计说明：[web/PROMO-DESIGN.md](web/PROMO-DESIGN.md)

右上角可切换主题：**跟随时间（07:00–19:00 白天）/ 白天 / 深色**，选择记在本地；打赏页同步。

2026-12-02 按老板意见保留深空版；下载数据已同步到 beta.17，纸上版不采用。

---

## 她是什么

- **双脑**：思考脑先想清楚（回复意图、情绪、要不要用记忆），说话嘴再按人格把话说出来。两个脑可以是不同的模型，你自己配
- **记得住**：聊过的事存在本机 IndexedDB，星图里一条条看得见，能改、能删、能标核心
- **会出声**：本地语音合成，不联网也能说话；语音输入用完即弃、不落盘
- **坐在桌面上**：Q 版小窗常驻，会动、有气泡，可以拖到任何角落
- **陪你打游戏**：点一下「🎬 陪看」，她会看你窗口的画面帧（只发给你自己配的视觉模型，不存截图）；认得出的说认得，认不出的会上网查一次，然后把结论记在本机——下次再看同一个窗口不用再联网。旁边还有一个「🪟 读取窗口」开关，只读标题和程序名，不出本机

## 她不是什么

- **不是真人**，也不会假装是。第一句话她就会告诉你：我是程序
- **不是治疗师**。你说很难受，她会陪着、会给你危机热线，但她不做诊断、不评估风险等级、不联系任何人
- **不会替你报警 / 通知家人 / 发短信**。做不到就说做不到，安全话术必须是真的
- **不制造依赖**：不劝你只跟她说话，不假装懂你超过你自己

---

<table>
<tr>
<td width="50%"><img src="readme-chat.png" alt="聊天与双脑"><br><sub><b>双脑对话</b>：思考脑想，说话嘴说</sub></td>
<td width="50%"><img src="readme-memory.png" alt="记忆星图"><br><sub><b>记忆星图</b>：800 条记忆按类型分星系</sub></td>
</tr>
<tr>
<td width="50%"><img src="readme-pet.png" alt="桌面宠物窗"><br><sub><b>桌面陪伴</b>：Q 版小窗常驻</sub></td>
<td width="50%"><img src="readme-hero.png" alt="主界面"><br><sub><b>主界面</b>：她坐在窗边，你可以什么都不说</sub></td>
</tr>
</table>

---

## 常见问题

<details>
<summary><b>需要联网吗？</b></summary>

记忆、语音、界面都在本机。只有「你主动发出去的对话」会送到你自己配置的模型服务商——用哪家、走哪个端点，由你填。
</details>

<details>
<summary><b>要钱吗？</b></summary>

软件本身免费，内测期没有任何付费功能。模型 API 的费用是你自己向服务商付的，我们不抽成、不中转。
</details>

<details>
<summary><b>为什么安装包没签名？</b></summary>

代码签名证书要付费且需要企业主体，我们现在是个人内测阶段。SmartScreen 会提示，这是真实情况，不隐瞒。校验和请对着 `SHA256SUMS` 自己核一遍。
</details>

<details>
<summary><b>能看源码吗？</b></summary>

核心程序闭源。会开源的是「外围引擎」那一层（插件、主题这类不碰记忆和人格的部分），具体边界写在 [OPEN-SOURCE-BOUNDARY.md](OPEN-SOURCE-BOUNDARY.md)。
</details>

<details>
<summary><b>出问题了找谁？</b></summary>

在这个仓库提 [Issue](https://github.com/zhumo-jiabing/yueyue-companion-promo/issues)，或者加 QQ 群 **1002686604**。
</details>

---

## 许可与声明

- **核心程序**：闭源，保留全部权利。早期版本（0.3.0-beta.7 ~ beta.11）曾标注过 AGPL-3.0；自 **0.3.0-beta.15** 起新版本统一为 [PolyForm Noncommercial 1.0.0](LICENSE)。此前已公开版本的权利义务以当时许可为准——个人、学习、非商业用途免费；任何商业用途需单独书面授权
- **品牌资产**：「玥玥」「竹箓」名称、立绘、音色、人格提示词矩阵保留全部权利
- **第三方组件**：见 [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md)（Live2D Cubism SDK、Electron、Koishi 等）
- **美术**：立绘与界面插图为 AI 生成，非画师手绘；不声称是人工绘制
- **合规状态**：本软件为本地桌面工具，正在做软件著作权登记与法律评估；不对「已合规」作任何承诺

<div align="center"><sub>© 2026 竹箓 · 玥玥项目 · 内测中</sub></div>
