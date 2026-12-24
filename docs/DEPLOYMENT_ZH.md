# Xiaolei.ren 安全部署说明

本项目是基于官方开源 al-folio (Jekyll) 的完整源码迁移方案，原站点 GitHub + Netlify + 自定义域名不需要改变。

## 第一步：先预览，不要直接覆盖 main

1. 下载源码 ZIP，解压后保留目录全部文件（包含隐藏的 .github、.gitignore 等）。
2. 本地克隆原 GitHub 仓库 https://github.com/xiaoleiren/xiaolei.ren ，备份原 main 分支，创建 redesign-al-folio 分支。
3. 在新分支中，用新版文件替换旧 Hugo 源码及与 Hugo 有关的生成目录和部署设置；**保留 .git 目录**，不执行任何强制推送。
4. 提交并推送新分支，然后创建 Pull Request；原 main 和生产环境暂时不动。
5. 使用 GitHub 的 Verify academic website 工作流和 Netlify Deploy Preview 验证构建；预览通过后再合并。

## Netlify 配置

新版 netlify.toml 已配置：

- Build command: bash scripts/build.sh
- Publish directory: _site
- Base directory: 仓库根目录
- Ruby: 3.3.5；Node: 22；JEKYLL_ENV: production

确认 Netlify 未强制保留旧的 Hugo 命令、public 发布目录或 Hugo 构建插件。域名、DNS、HTTPS、原 GitHub 仓库地址不动。

## 后续只修改内容文件

- 首页：_pages/about.md
- 研究：_pages/research.md
- 学生及实验室：_data/people.yml
- 论文：_bibliography/papers.bib
- 课程：_teachings/ 各课程 Markdown 文件
- 服务：_pages/service.md
- 招生：_pages/join.md
- 简短教育与工作经历：_pages/about.md（不单独设置 CV 页面）
- 主题定制：assets/css/ren.css

发布前：本人确认公开头像的授权、论文作者和链接、学期与招生信息。课程具体大纲、课件和作业尚未提供，不虚构。2026 年论文正式出版链接待补齐。

完整离线预览是独立 HTML 文件，可在电脑上直接打开，方便确认设计、内容与页面流程；它不是 Jekyll 实际构建结果。当前环境缺 Ruby/Jekyll 与浏览器运行程序，未完成真实生产构建和浏览器视觉测试；必须先通过 Netlify Deploy Preview。

## 配色设置

最终配色：保留 V3 蓝色 #145BBB，原金色替换为高饱和亮黄色 #FFDD00（参考课题组房间蓝黄配色）。不再提供绿色对比按钮。黄色只作为导航下划线、信息强调标记等，不用浅黄色小字。
