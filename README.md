# 计算机网络 · 期末复习站

一个完全离线的单页复习网站：把老师划出的重点、13 份课件、作业原题、五章思维导图和实验专题放在同一个地方。

- 在线访问：<https://yifeipei06.github.io/network-review/>
- GitHub：<https://github.com/yifeipei06/network-review>

![首页预览](preview.jpg)

## 打开方式

**方式一：直接双击**

打开 `index.html` 即可。题目、图片、思维导图 PDF 都在本地，不需要联网。

**方式二：起一个本地服务器（推荐，PDF 预览更稳定）**

```powershell
cd C:\Users\Lenovo\Documents\deepseek-harness\default-workspace\network-review
python -m http.server 8765 --bind 127.0.0.1
```

然后访问：<http://127.0.0.1:8765/>

> 进度（做过哪些题、哪些题错了、展开过哪道大题）保存在当前浏览器的 `localStorage` 中；换浏览器或清缓存会重新开始。

## 内容

- **25 道选择题**：全部来自你上传的章节作业文档，保留原始题干、选项和题号来源；每题都有：
  - 标准答案
  - 详细解释
  - 易错点 / 题眼
  - 知识点归属（如“3.3 截断二进制指数退避”）
- **5 道大题**：
  1. CSMA/CD 冲突检测与有效速率（作业原题，2010·47）
  2. 子网划分 + IP 分片（作业原题，2018·47）
  3. 路由协议综合：RIP 距离向量 + OSPF/BGP（2024·47，作业未收录，补充真题）
  4. TCP 拥塞控制（2023·47，作业未收录，补充真题）
  5. 一次 Web 访问的 ARP、交换表与 DNS（作业原题，2021·47）
- **课件精华**：按老师上传的 13 份课件（09-15 至 12-18）逐讲整理索引，并做六章提炼；同时标出课件缺口（第4章路由/NAT、第6章 WWW/电子邮件、第3章信道利用率），这些部分由作业题、思维导图和补充真题补齐。
- **思维导图**：第一至第五章原版导图；第六章用自绘协议栈速查补齐。
- **实验专题**：Wireshark 过滤器、Hub/Switch/Router、ARP、子网、ICMP、RIP、NAPT、TCP、DNS/DHCP。
- **速查表**：公式、地址/分片、链路层、路由、TCP、应用层、抓包。
- **实验手册 PDF**：原始实验讲义放在 `assets/docs/experiment-guide.pdf`。

### 关于“原题”的口径

25 道选择题全部来自作业文档，没有改写题干。5 道大题中，第 1、2、5 道是作业里的 9 分原题；作业中路由与拥塞部分只有选择题，没有 9 分大题，所以第 3、4 道选用 2024、2023 年 408 真题原题补齐，并在卡片上明确标注为“补充真题（作业未收录）”。

## 网站结构

```text
network-review/
├─ index.html                 页面骨架
├─ styles.css                 视觉与响应式样式
├─ app.js                     路由、刷题、大题、导图弹层、进度
├─ data.js                    题目/大题/实验/速查数据（网站读取）
├─ data.json                  同上，便于程序处理
├─ build_data.py              从结构化内容重新生成 data.js / data.json
├─ preview.jpg                首页预览图
├─ README.md
└─ assets/
   ├─ images/
   │  ├─ questions/           作业原题的题图
   │  ├─ supplement/          补充真题的拓扑重绘图
   │  └─ mindmap-*.png/webp   五章思维导图
   └─ docs/
      ├─ 01-overview-mindmap.pdf
      ├─ 02-physical-mindmap.pdf
      ├─ 03-datalink-mindmap.pdf
      ├─ 04-network-mindmap.pdf
      ├─ 05-transport-mindmap.pdf
      └─ experiment-guide.pdf
```

## 怎么用

1. 先看“老师重点”，把带 ★ 的条目在书上找到对应位置。
2. 刷“25 道选择”：错题会标红，右侧“只看错题”可以二刷；每题下方有知识点归属。
3. “5 道大题”建议先在纸上写步骤，再展开。看“推理过程”时对照“踩分点”。
4. “思维导图”点图片放大；PDF 按钮可以下载原图或打印。
5. 考前翻“速查表”和“实验专题”。

## 已验证

- 27 项自动化浏览器检查通过：题目切换、答对/答错样式、错题筛选、答案速查、导图弹层、大图打开、SVG 加载、数据完整性。
- 桌面端（1440×1300）逐页截图检查：首页、老师重点、课件精华、25 道选择、5 道大题、思维导图、实验、速查。
- 手机端（390×844）检查：首页、答题页、移动菜单，无横向溢出。

## 修改内容

题目和答案都在 `build_data.py` 里。改完后运行：

```powershell
python build_data.py
```

会重新生成 `data.js` 和 `data.json`；页面不用改。

如果只想改样式，编辑 `styles.css`。如果只想改交互，编辑 `app.js`。

## 部署

仓库使用 GitHub Pages 的 Actions 工作流部署。推送到 `main` 分支后，`.github/workflows/pages.yml` 会自动把整站发布到：

<https://yifeipei06.github.io/network-review/>

## 说明

- 站点没有外部 CDN、字体或脚本依赖，可离线使用。
- 2024·47 的拓扑图是为了适配网页排版按题干重绘的示意图；题干、问题与答案仍是原题内容。
- 实验手册中的截图和命令属于原始讲义；网站中的“实验专题”是复习卡片，不替代看一遍原讲义。
