# 宣传页 · 深空版（v2，2026-12-02 定稿）

日期：2026-12-02
状态：继续使用 2026-12-01 的深空版 `web/landing.html`；2026-12-02 做的纸上版 v3 经老板评审「没之前的设计好看」，不采用，仅留本地 `web/landing-v3-paper.html`，不上线、不进新仓。

## 概念

深色底、星空、金色/紫色微光；不是通用 AI 落地页的霓虹按钮，而是「深空里的一间屋子」。打赏页 `web/support.html` 沿用同一套深空语言。

## 文件

- 页面：`web/landing.html`（54,257 B；本地与线上主体一致）
- 打赏页：`web/support.html`（26,638 B；深空版，群号/收款码/感谢名单）
- 分享卡：`web/og-1200x630.png`（284,016 B / sha16 `6D6B2D64AB2A77C0`）
- 静态包：`web/dist-static/`（`python web/build-static.py`）
- 纸上版备份：`web/landing-v3-paper.html`（本地留档，不上线）

## 设计 token

| 用途 | 值 |
|---|---|
| 深空底 | `#07070c` |
| 次级底 | `#0a0a12` |
| 主文字 | `#EDE9E3` |
| 弱文字 | `#948f88` |
| 金 | `#E0A63C` |
| 浅金 | `#F4CD86` |
| 紫 | `#8B7FF0` |
| 青 | `#5FD3C4` |
| 细线 | `rgba(255,255,255,.085)` |

字体：正文 `PingFang SC / Microsoft YaHei`；不加载外部字体，不依赖 CDN。

## 版式

00 hero：badge beta.15 + 大标题 + 立绘卡 + 三事实
01 她怎么说话：离线示例对话
02 她有的：七张功能卡
03 记忆星图：canvas + 面板
04 陪看：三步 + 假窗口
05 实机：六张截图
06 下载：beta.15 / 254,483,013 B / sha16 / 群号 / 未签名说明
07 规格与边界
08 更新日志（beta.15 → beta.10）
09 她不是什么
10 进群 / 打赏 / FAQ / 页脚

## 硬线

- 只读介绍页；不写「网页能聊天」。
- 不承诺「已合规」「已签名」。
- 立绘/语音标注「AI 生成」，不称画师手绘。
- 危机时不会自动通知第三方；只列 12356 / 120 / 110。
- 不改 `policy.html`、`soul.js` 与 app 树。

## 数据更新口径（2026-12-02）

- 版本：`0.3.0-beta.15`
- 安装包：`Yueyue-Setup-0.3.0-beta.15.exe` 254,483,013 B
- sha256 前16：`7BDEA7ACD2A68886`
- 群号：1002686604「404号玥玥小窝」
- 下载入口：`https://github.com/zhumo-jiabing/yueyue-download/releases/latest`
- 打赏页：只更新群号/收款码/感谢名单，不另做设计。

## 构建

```bash
cd K:\yueyueneiceban
python web\build-static.py
```

构建会断言下载 CTA、tagline、立绘、六张截图、四句披露、群号、政策/打赏链接，任一缺失直接 FAIL。
