---
name: github-profile-diy
description: Maximally DIY a GitHub profile in Muse — animated blinking avatar GIF, twinkling banner, typing SVG, badges, visitor counter, stats/streak cards, contribution snake and 3D contribution calendar workflows, pins, status and social preview, with every third-party widget verified live before embedding. 触发词「帮我 DIY GitHub 主页」。Use when the user wants a personalized/beautiful GitHub profile README, animated avatar, contribution snake, or profile widgets.
category: creative-design
---

# GitHub 主页 DIY（最个性化版）

把一个默认的 GitHub 主页，改造成一眼能认出是谁的个性化主页：动态头像、闪烁横幅、打字机、徽章墙、数据卡、贡献贪吃蛇、3D 贡献日历、置顶、状态签名、分享预览图，一套全上。

## 先说清边界

- **只改用户自己的账号**，登录走保存登录或用户本人授权，不索要密码进聊天。
- **数据不造假**：Star、访客、连续贡献都用真实服务渲染，不写假数字、不买 Star。
- **第三方小部件先验活**：每个外部 SVG 服务嵌入前先请求一次确认返回 200，挂了的跳过，不要在主页留裂图。
- **权限现实**：`gh` CLI token 可能缺 `workflow` 和 `user` scope——建 workflow 文件、改头像/状态/置顶这类操作走 GitHub 网页 UI（浏览器任务），README 和图片走 Contents API。先查 scope 再选路线，不要硬撞。

## 第一步：确认风格

1. 主色调（默认跟用户头像同色系）、吉祥物/头像形象、名字与一句话定位。
2. 要展示什么：代表项目、社交账号徽章、技能墙、数据卡。
3. 语言：中文为主、英文为辅（折叠区放英文版），或反过来。

## 第二步：头像（动态版优先）

- 静态版：方形 800×800，主体居中，四周留白，缩小到 40px 还能认出。
- 动态版：GIF，浮动 + 眨眼 + 星光即可，**文件必须 <1MB**（GitHub 硬限制）。压法：降到 400×400、量化 128 色、16 帧左右、帧间隔 120–150ms。
- 眨眼帧：在眼睛位置画肤色圆角块 + 弧线眼睑，只占 2 帧。
- 上传：Settings → Profile picture → Edit → Upload，默认方形裁剪。上传后以头像源地址为准验证，页面大图可能有缓存延迟。

## 第三步：个人主页仓库与横幅

1. 建公开仓库 `<用户名>/<用户名>`，根目录 `README.md` 即主页展示区。
2. 横幅图 1600×520：渐变底 + 星点 + 标题 + 定位 + 头像圆图；进阶版做星星闪烁 GIF（12 帧叠加随机星点亮度变化），放 `assets/banner.gif` 引用。
3. 名字、简介、地点、状态签名（emoji + 一句话，可设永不过期）在网页 UI 设置；简介一句话讲清「谁 + 做什么」。

## 第四步：README 小部件（逐个验活再嵌）

2026-12-22 实测可用（嵌入前仍要复验）：

| 小部件 | 服务 |
|---|---|
| 打字机动画 | `readme-typing-svg.demolab.com` |
| 连续贡献卡 | `streak-stats.demolab.com` |
| 访客计数 | `komarev.com/ghpvc` |
| 技能图标墙 | `skillicons.dev` |
| 波浪页脚 | `capsule-render.vercel.app` |
| 数据卡/语言卡 | `github-readme-stats.vercel.app` |
| 每日一句 | `quotes-github-readme.vercel.app` |
| 徽章 | `img.shields.io` |

同日实测返回 402、默认跳过：`github-profile-trophy.vercel.app`、`github-readme-activity-graph.vercel.app`。要用先复验，恢复了再加。

推荐版式顺序：动态横幅 → 打字机 → 身份徽章行 → 访客/关注/Star 徽章 → 关于我 → 现在在忙什么（清单）→ 代表项目卡 → 技能墙 → 数据卡 → 贪吃蛇 → 3D 日历 → 每日一句 → 英文版/花絮折叠区 → 波浪页脚。

## 第五步：贡献贪吃蛇（自动更新）

在主页仓库建 `.github/workflows/snake.yml`：

```yaml
name: Generate Snake
on:
  schedule:
    - cron: "0 0 * * *"
  workflow_dispatch:
permissions:
  contents: write
jobs:
  generate:
    runs-on: ubuntu-latest
    steps:
      - uses: Platane/snk/svg-only@v3
        with:
          github_user_name: ${{ github.repository_owner }}
          outputs: |
            dist/github-contribution-grid-snake.svg
            dist/github-contribution-grid-snake-dark.svg?palette=github-dark
      - uses: crazy-max/ghaction-github-pages@v4
        with:
          target_branch: output
          build_dir: dist
        env:
          GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
```

README 用 `<picture>` 按深浅色引用 `output` 分支的两个 SVG。建好后手动 Run workflow 一次，确认 `output` 分支生成再宣称完成。token 缺 `workflow` scope 时，workflow 文件必须在网页编辑器里创建。

## 第六步：3D 贡献日历

建 `.github/workflows/3d-contrib.yml`，用 `yoshi389111/github-profile-3d-contrib@latest`，环境变量 `GITHUB_TOKEN` + `USERNAME`，生成后 `git add -A` 提交回 main（无变化时跳过提交）。README 引用 `profile-3d-contrib/profile-night-rainbow.svg`（夜空彩虹版）等生成文件。同样手动触发一次并确认文件存在。

## 第七步：置顶、状态、分享预览

- 置顶：主页 Customize your pins，选代表仓库（最多 6 个）。
- 状态：头像菜单 Set status，emoji + 一句话，选不过期。
- 社交预览：仓库 Settings → Social preview，上传 1280×640 横幅版，分享到社交平台时显示。

## 验收清单

- [ ] 头像（含动态）源地址已更新，主页大图缓存延迟已说明
- [ ] 横幅/打字机/徽章/数据卡全部渲染，无裂图
- [ ] 贪吃蛇与 3D 日历 workflow 首跑成功，产物文件真实存在
- [ ] 置顶、状态、简介、地点、分享预览齐全
- [ ] 深色/浅色模式各看一眼，折叠区能展开

## 常见翻车

| 问题 | 原因 | 对策 |
|---|---|---|
| GIF 头像被拒 | 超 1MB | 降尺寸、量化颜色、减帧 |
| workflow 建不了 | token 缺 workflow scope | 网页编辑器创建，或重新授权加 scope |
| 小部件裂图 | 第三方服务挂了/收费 | 嵌入前逐个验 200，挂的直接删 |
| 贪吃蛇不显示 | 首跑未完成或 output 分支未生成 | 等 run 成功、查分支文件再汇报 |
| HTML 标签露出 | 表格等原始 HTML 写错 | 改用 Markdown 引用块/列表 |


---

Source repo: https://github.com/oaze-aigc/github-profile-diy-skill (MIT, by oaze-aigc)
