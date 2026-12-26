# -*- coding: utf-8 -*-
"""Build the offline review-site data file from curated homework material."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent

chapters = [
    {
        "id": "ch1", "name": "第一章 概述", "short": "概述", "color": "#6f6a5f",
        "teacher": "选择题为主；1.6 性能指标是老师点名的重点。",
        "points": [
            {"title": "1.6 性能指标（重点）", "star": True, "detail": "发送时延 = 帧长 / 速率；传播时延 = 距离 / 传播速度；时延带宽积 = 传播时延 × 带宽；吞吐量看瓶颈链路。"},
            {"title": "协议三要素", "star": True, "detail": "语法=格式；语义=含义与动作；时序/同步=事件顺序。"},
            {"title": "体系结构", "star": False, "detail": "OSI 七层、TCP/IP 四层；协议是水平的，服务是垂直的；相邻层通过接口交互。"},
            {"title": "交换方式", "star": False, "detail": "电路交换、报文交换、分组交换；分组交换采用存储转发，理解分组拆装与转发时延。"},
            {"title": "设备所在层次", "star": False, "detail": "集线器 L1、交换机/网桥 L2、路由器 L3。"}
        ]
    },
    {
        "id": "ch2", "name": "第二章 物理层", "short": "物理层", "color": "#2f7d6b",
        "teacher": "全章以选择题为主；奈氏、香农、调制、编码、码分复用逐项过关。",
        "points": [
            {"title": "物理层任务与四个特性", "star": True, "detail": "机械（形状/尺寸/引脚）、电气（电压范围）、功能（电平意义）、过程（事件顺序）。"},
            {"title": "奈氏准则", "star": True, "detail": "无噪声：C = 2W log₂M bit/s；码元速率上限 2W Baud。注意 W 是带宽、M 是状态数。"},
            {"title": "香农公式", "star": True, "detail": "有噪声：C = W log₂(1+S/N)；30 dB 对应 S/N = 1000。"},
            {"title": "四种编码", "star": True, "detail": "NRZ、RZ、曼彻斯特、差分曼彻斯特；曼彻斯特码元中间必跳，差分看码元起点边界。"},
            {"title": "调制与 QAM", "star": True, "detail": "ASK 调幅、FSK 调频、PSK 调相、DPSK 差分调相；QAM 同时调幅调相，M 进制每码元 log₂M bit。"},
            {"title": "码分复用 CDMA", "star": True, "detail": "正交码片；发送方乘码片、接收方做内积。掌握 4 位码片的内积计算。"},
            {"title": "传输媒体与以太网命名", "star": False, "detail": "双绞线、同轴电缆、光纤；10BASE-T/100BASE-T 的 T 表示双绞线，BASE 表示基带。"}
        ]
    },
    {
        "id": "ch3", "name": "第三章 数据链路层", "short": "链路层", "color": "#b36a3c",
        "teacher": "3.3 广播信道是重中之重；CSMA/CD、设备差异、MAC 地址三类、碰撞域/广播域、交换机自学习。",
        "points": [
            {"title": "三个基本问题", "star": True, "detail": "封装成帧、透明传输、差错控制（CRC/FCS）。"},
            {"title": "CSMA/CD", "star": True, "detail": "先听后发、边发边听、冲突停发、随机重发；接收方在发送期间检测冲突。"},
            {"title": "争用期与最小帧长", "star": True, "detail": "Lmin = 2τR；10 Mb/s 以太网争用期 51.2 μs，最小帧 64 B。"},
            {"title": "截断二进制指数退避", "star": True, "detail": "第 n 次冲突 k=min(n,10)，从 0~2^k−1 中随机取 r，等待 r×争用期。"},
            {"title": "MAC 地址三种类型", "star": True, "detail": "单播（单站）地址、组播（组）地址、广播地址 FF-FF-FF-FF-FF-FF。"},
            {"title": "碰撞域与广播域", "star": True, "detail": "集线器不隔离；交换机隔离碰撞域但不隔离广播域（VLAN 才能切）；路由器两者都隔离。"},
            {"title": "交换机自学习", "star": True, "detail": "收到帧先学习“源 MAC + 入口端口”；目的已知就定向转发，未知/广播就泛洪，超时老化。"},
            {"title": "以太网类型", "star": True, "detail": "10BASE5/10BASE2/10BASE-T/100BASE-T/1000BASE-T；前面是速率，后面是传播媒体。"},
            {"title": "高速以太网与全双工", "star": False, "detail": "全双工方式不使用 CSMA/CD；100BASE-TX/T4/FX 的媒体不同；千兆半双工才用载波延伸。"}
        ]
    },
    {
        "id": "ch4", "name": "第四章 网络层", "short": "网络层", "color": "#3d5e97",
        "teacher": "子网划分一个大题；4.2 知识点 12/13（IP 数据报、分片）、4.3 转发分组、4.6 路由选择、4.8 NAT/NAPT。",
        "points": [
            {"title": "子网划分与边界地址", "star": True, "detail": "网络地址 = IP AND 掩码；广播地址 = 网络地址 + 主机位全 1；最小可分配 = 网络地址+1，最大 = 广播地址−1。"},
            {"title": "CIDR 与路由聚合", "star": True, "detail": "最长前缀匹配；聚合取共同前缀。注意 /20 的第三字节块是 16 的倍数。"},
            {"title": "IP 数据报与分片", "star": True, "detail": "总长度含首部；每片数据长度是 8 的倍数；片偏移 = 数据起点 / 8；MF 表示后面还有分片。"},
            {"title": "NAT / NAPT", "star": True, "detail": "NAT 改源/目的 IP；NAPT 再用端口区分内网主机。内网出公网通常改源 IP。"},
            {"title": "RIP 距离向量", "star": True, "detail": "收到邻居向量后：候选距离 = 直连距离 + 邻居距离；取最小；RIP 最大 15，16 表示不可达。"},
            {"title": "路由协议选型", "star": True, "detail": "RIP(UDP 520) 距离向量；OSPF(IP 89) 链路状态；BGP(TCP 179) 路径向量。"},
            {"title": "ARP / ICMP / IPv6", "star": False, "detail": "ARP：IP→MAC；ICMP 差错与询问；IPv6 首部固定 40 B，TTL 对应 Hop Limit。"},
            {"title": "IP 地址与 MAC 地址", "star": False, "detail": "路由器转发时源/目的 IP 通常不变，MAC 地址逐跳改变；NAT 才会改 IP。"},
            {"title": "转发分组", "star": False, "detail": "路由器按目的前缀最长匹配、默认路由兜底；转发与路由选择是两个不同动作。"}
        ]
    },
    {
        "id": "ch5", "name": "第五章 运输层", "short": "运输层", "color": "#8b4b78",
        "teacher": "5.6 可靠传输、5.8 拥塞控制、5.9 连接管理；拥塞控制四个细分考点必须能画表。",
        "points": [
            {"title": "UDP 与 TCP 特性", "star": True, "detail": "UDP 无连接、不可靠、首部 8 B、面向报文；TCP 面向字节流、可靠、有序、首部最小 20 B。"},
            {"title": "三次握手 / 四次挥手", "star": True, "detail": "SYN 与 FIN 各占 1 个序号；TIME_WAIT 等 2MSL；客户端主动关闭先进 FIN_WAIT_1。"},
            {"title": "可靠传输", "star": True, "detail": "序号、累计确认、超时重传、快速重传；发送窗口 = min(拥塞窗口, 接收窗口)。"},
            {"title": "滑动窗口与流量控制", "star": True, "detail": "rwnd 是接收方能力；接收缓存只进不出会逐步压缩窗口。"},
            {"title": "拥塞控制四件事", "star": True, "detail": "慢开始、拥塞避免、快重传、快恢复；超时和 3 个重复 ACK 的处理不同。快恢复按本课程教材：ssthresh=cwnd/2，cwnd=ssthresh。"},
            {"title": "关键状态", "star": True, "detail": "SYN_SENT、ESTABLISHED、FIN_WAIT_1/2、CLOSE_WAIT、LAST_ACK、TIME_WAIT、CLOSED。"},
            {"title": "序号与确认号", "star": True, "detail": "确认号 = 期望收到的下一个字节序号；消耗序号的是 SYN/FIN 各 1，载荷按字节数。"}
        ]
    },
    {
        "id": "ch6", "name": "第六章 应用层", "short": "应用层", "color": "#a65a47",
        "teacher": "题量大、以选择题为主；用协议表 + 一次 Web 访问流程把 DNS、HTTP、FTP、SMTP、POP3/IMAP 串起来。",
        "points": [
            {"title": "DNS", "star": True, "detail": "层次化域名服务器；递归/迭代查询；缓存；默认 UDP 53；本地域名服务器是递归入口。"},
            {"title": "HTTP", "star": True, "detail": "非持续连接 2RTT + 传输；持续连接 1RTT + 传输；请求行/状态行/首部字段。"},
            {"title": "FTP", "star": True, "detail": "控制连接 21（持久），数据连接 20/临时端口（每次传输后关闭）；主动/被动模式。"},
            {"title": "电子邮件", "star": True, "detail": "SMTP 25：用户代理→发送服务器、服务器→服务器；POP3 110 / IMAP 143 负责收取；SMTP 原始只传 7 bit ASCII。"},
            {"title": "DHCP", "star": False, "detail": "Discover–Offer–Request–ACK；UDP 67/68；用于动态获取 IP/掩码/网关/DNS。"},
            {"title": "C/S 与 P2P", "star": False, "detail": "C/S 通过服务器提供服务；P2P 节点对等，分发大文件通常更省时间。"},
            {"title": "一次 Web 访问", "star": True, "detail": "DNS→ARP→TCP 三次握手→HTTP；中途所有 ARP 广播、交换机学习、网关 MAC 都要能解释。"}
        ]
    }
]

mc = [
    {
        "id": "m01", "number": 1, "chapter": "ch1", "original": "作业第5题",
        "source": "2020 全国联考 · 33", "point": "1.7 体系结构：协议三要素", "difficulty": "基础",
        "stem": "图1.1描述的协议要素是（ ）。",
        "context": "I. 语法　　II. 语义　　III. 时序",
        "image": "assets/images/questions/ch1-p022.png", "imageAlt": "发送方与接收方的时序图",
        "options": [
            {"key": "A", "text": "仅 I"}, {"key": "B", "text": "仅 II"},
            {"key": "C", "text": "仅 III"}, {"key": "D", "text": "I、II 和 III"}
        ],
        "answer": "C",
        "explanation": "图里画的是发送方与接收方“什么时候发、什么时候确认、谁先谁后”的交互顺序，没有给出字段格式，也没有给控制信息的语义，因此只体现<b>时序（同步）</b>。协议三要素：语法看格式，语义看含义/动作，时序看事件顺序。",
        "trap": "看到“协议三要素”就想选 D。做题先问：图中到底画了格式、含义，还是只有先后顺序？"
    },
    {
        "id": "m02", "number": 2, "chapter": "ch2", "original": "作业第1题",
        "source": "2023 全国联考 · 34", "point": "2.2 调制方法：ASK/FSK/PSK", "difficulty": "基础",
        "stem": "在下列二进制数字调制方法中，需要2个不同频率载波的是（ ）。",
        "options": [
            {"key": "A", "text": "ASK"}, {"key": "B", "text": "PSK"},
            {"key": "C", "text": "FSK"}, {"key": "D", "text": "DPSK"}
        ],
        "answer": "C",
        "explanation": "FSK（Frequency Shift Keying，频移键控）用不同频率的载波表示 0 和 1，所以需要 2 个不同频率。ASK 改变振幅，PSK/DPSK 改变相位（DPSK 看相邻码元相位差），都不靠“换频率”。",
        "trap": "记住首字母：ASK→振幅，FSK→频率，PSK→相位。"
    },
    {
        "id": "m03", "number": 3, "chapter": "ch2", "original": "作业第2题",
        "source": "2023 全国联考 · 34", "point": "2.2.3 奈氏准则：QAM 状态数", "difficulty": "核心",
        "stem": "某无噪声理想信道带宽为4MHz，采用QAM调制，若该信道的最大数据传输率为48Mbps，则该信道采用的QAM调制方案是（ ）。",
        "options": [
            {"key": "A", "text": "QAM-16"}, {"key": "B", "text": "QAM-32"},
            {"key": "C", "text": "QAM-64"}, {"key": "D", "text": "QAM-128"}
        ],
        "answer": "C",
        "explanation": "无噪声用奈氏准则：C = 2W log₂M。代入 48 Mbps = 2×4 MHz×log₂M，得 log₂M = 6，所以 M = 2⁶ = 64，即 QAM-64。注意 48/8=6，不是 48/4。",
        "trap": "QAM-M 中 M 是“状态数/星座点数”，每码元携带 log₂M 个 bit。"
    },
    {
        "id": "m04", "number": 4, "chapter": "ch2", "original": "作业第4题",
        "source": "2021 全国联考 · 34", "point": "2.2.2 差分曼彻斯特编码", "difficulty": "拔高",
        "stem": "图2.1为一段差分曼彻斯特编码信号波形，则其编码的二进制位串是（ ）。",
        "image": "assets/images/questions/ch2-p011.png", "imageAlt": "差分曼彻斯特编码波形",
        "options": [
            {"key": "A", "text": "10111001"}, {"key": "B", "text": "11010001"},
            {"key": "C", "text": "00101110"}, {"key": "D", "text": "10110110"}
        ],
        "answer": "A",
        "explanation": "差分曼彻斯特：每个码元中间一定跳变；<b>码元起点边界有跳变记为 0，无跳变记为 1</b>（本题采用的约定）。第一个码元没有前一个码元的参考，单看起点无法判定；从第 2 位开始读，得到 0111001。四个选项里只有 A 的后 7 位是 0111001，因此完整位串为 10111001。",
        "trap": "不要拿第一个码元较真。差分编码第一位本来就需要一个初始参考；考试中常通过后 7 位锁定唯一选项。"
    },
    {
        "id": "m05", "number": 5, "chapter": "ch2", "original": "作业第8题",
        "source": "2017 全国联考 · 34", "point": "2.2.3 奈氏准则 × 香农公式", "difficulty": "拔高",
        "stem": "若信道在无噪声情况下的极限数据传输速率不小于信噪比为30dB条件下的极限数据传输速率，则信号状态数至少是（ ）。",
        "options": [
            {"key": "A", "text": "4"}, {"key": "B", "text": "8"},
            {"key": "C", "text": "16"}, {"key": "D", "text": "32"}
        ],
        "answer": "D",
        "explanation": "30 dB ⇒ S/N = 10^(30/10) = 1000。香农极限：C≈W log₂(1+1000) = W log₂1001。无噪声奈氏：C_N = 2W log₂M。要求 C_N ≥ C，即 2log₂M ≥ log₂1001≈9.97，所以 log₂M ≥ 4.98，M ≥ 2^4.98≈31.6。状态数取整数，至少 32。",
        "trap": "不要把 30 dB 直接当成 30 代入；dB 先换成功率比 1000。"
    },
    {
        "id": "m06", "number": 6, "chapter": "ch2", "original": "作业第10题",
        "source": "2015 全国联考 · 34", "point": "2.2.2 常用编码方式", "difficulty": "核心",
        "stem": "使用两种编码方案对比特流01100111进行编码的结果如图2.3所示，编码1和编码2分别是（ ）。",
        "image": "assets/images/questions/ch2-p036.png", "imageAlt": "NRZ 与曼彻斯特编码对比图",
        "options": [
            {"key": "A", "text": "NRZ 和曼彻斯特编码"},
            {"key": "B", "text": "NRZ 和差分曼彻斯特编码"},
            {"key": "C", "text": "NRZI 和曼彻斯特编码"},
            {"key": "D", "text": "NRZI 和差分曼彻斯特编码"}
        ],
        "answer": "A",
        "explanation": "编码1：0 为低、1 为高，码元内电平不归零，直接对应 NRZ。编码2：每个码元中间都有一次跳变，且跳变方向由比特值决定，是曼彻斯特编码。差分曼彻斯特虽然也“中间必跳”，但它用码元<b>起点边界是否跳变</b>来表示数据，编码2并不符合这一规则，故排除 B/D；NRZI 没有码元中间的固定跳变，也排除 C。",
        "trap": "曼彻斯特与差分曼彻斯特都“中间必跳”，区别在“信息放在中间跳变方向”还是“起点边界有无跳变”。"
    },
    {
        "id": "m07", "number": 7, "chapter": "ch3", "original": "作业第1题",
        "source": "2023 全国联考 · 36", "point": "3.3 截断二进制指数退避", "difficulty": "核心",
        "stem": "已知10Base-T以太网的争用时间片为51.2us。若网卡在发送某帧时发生了连续4次冲突，则基于二进制指数退避算法确定的再次尝试重发该帧前等待的最长时间是（ ）。",
        "options": [
            {"key": "A", "text": "51.2us"}, {"key": "B", "text": "204.8us"},
            {"key": "C", "text": "768us"}, {"key": "D", "text": "819.2us"}
        ],
        "answer": "C",
        "explanation": "第 n 次冲突后，k = min(n,10)，从 0 ~ 2^k−1 中随机取 r，等待 r 个争用期。连续 4 次冲突：k=4，r 最大 15，所以最长等待 15×51.2 μs = 768 μs。",
        "trap": "常见错法：用 2⁴×51.2=819.2。2^k 是可选整数个数，最大是 2^k−1，不是 2^k。"
    },
    {
        "id": "m08", "number": 8, "chapter": "ch3", "original": "作业第4题",
        "source": "2019 全国联考 · 36", "point": "3.3 争用期与最小帧长", "difficulty": "核心",
        "stem": "假设一个采用CSMA/CD协议的100Mb/s局域网，最小帧长是128B，则在一个冲突域内两个站点之间的单向传播时延最多是（ ）。",
        "options": [
            {"key": "A", "text": "2.56μs"}, {"key": "B", "text": "5.12μs"},
            {"key": "C", "text": "10.24μs"}, {"key": "D", "text": "20.48μs"}
        ],
        "answer": "B",
        "explanation": "最小帧必须在争用期内发送完毕：Lmin = 2τR。发送时间 = 128×8 / 100×10⁶ = 10.24 μs，即 2τ=10.24 μs，所以 τ=5.12 μs。",
        "trap": "单位别混：100 Mb/s = 100×10⁶ bit/s；128B 先乘 8 变 bit。"
    },
    {
        "id": "m09", "number": 9, "chapter": "ch3", "original": "作业第10题",
        "source": "2015 全国联考 · 37", "point": "3.4 交换机、网桥、冲突域/广播域", "difficulty": "基础",
        "stem": "下列关于交换机的叙述中，正确的是（ ）。",
        "options": [
            {"key": "A", "text": "以太网交换机本质上是一种多端口网桥"},
            {"key": "B", "text": "通过交换机互连的一组工作站构成一个冲突域"},
            {"key": "C", "text": "交换机每个端口所连网络构成一个独立的广播域"},
            {"key": "D", "text": "以太网交换机可实现采用不同网络层协议的网络互连"}
        ],
        "answer": "A",
        "explanation": "A 对：交换机本质上是多端口网桥。B 错：交换机每个端口是一个独立冲突域。C 错：默认情况下交换机所有端口属于同一个广播域，VLAN 才能划分广播域。D 错：交换机是二层设备，不负责不同网络层协议网络的互连，这是路由器的功能。",
        "trap": "“交换机隔离冲突域，路由器隔离广播域”要背成条件反射；交换机默认不隔离广播域。"
    },
    {
        "id": "m10", "number": 10, "chapter": "ch3", "original": "作业第11题",
        "source": "2014 全国联考 · 34", "point": "3.4.5 交换机自学习与转发", "difficulty": "核心",
        "stem": "某以太网拓扑及交换机当前转发表如图3.5所示。主机 00-e1-d5-00-23-a1 向主机 00-e1-d5-00-23-c1 发送1个数据帧，主机 00-e1-d5-00-23-c1 收到该帧后，向主机 00-e1-d5-00-23-a1 发送1个确认帧，交换机对这两个帧的转发端口分别是（ ）。",
        "image": "assets/images/questions/ch3-p042.png", "imageAlt": "交换机拓扑与初始转发表",
        "options": [
            {"key": "A", "text": "{3} 和 {1}"}, {"key": "B", "text": "{2,3} 和 {1}"},
            {"key": "C", "text": "{2,3} 和 {1,2}"}, {"key": "D", "text": "{1,2,3} 和 {1}"}
        ],
        "answer": "B",
        "explanation": "初始表里只有 b1→端口2。A（端口1）发给 C（端口3）：目的 C 未知，交换机<b>泛洪</b>到除入口1以外的 {2,3}，同时学习 A→1。C 收到帧后发确认给 A：目的 A 已知在端口1，<b>定向转发</b>到 {1}；同时学习 C→3。所以是 {2,3} 和 {1}。",
        "trap": "未知单播 = 泛洪；已知单播 = 定向；广播 = 泛洪。别忘了“先学习源 MAC，再转发”。"
    },
    {
        "id": "m11", "number": 11, "chapter": "ch3", "original": "作业第12题",
        "source": "2014 全国联考 · 37", "point": "2.4.3 码分复用 CDMA", "difficulty": "核心",
        "stem": "站点A、B、C通过CDMA共享链路，A、B、C的码片序列分别是(1,1,1,1)、(1,-1,1,-1)和(1,1,-1,-1)。若C从链路上收到的序列是(2,0,2,0,0,-2,0,-2,0,2,0,2)，则C收到A发送的数据是（ ）。",
        "options": [
            {"key": "A", "text": "000"}, {"key": "B", "text": "101"},
            {"key": "C", "text": "110"}, {"key": "D", "text": "111"}
        ],
        "answer": "B",
        "explanation": "每 4 个码片对应 1 bit。把收到的 12 个码片分成 3 组，分别与 A 的码片 (1,1,1,1) 做内积：<br>(2,0,2,0)·(1,1,1,1)=4 → +1 → 1；<br>(0,-2,0,-2)·A=-4 → -1 → 0；<br>(0,2,0,2)·A=4 → +1 → 1。<br>因此为 101。正交码让 B、C 的分量在相关运算中被消掉。",
        "trap": "内积结果要除以码片长度 4；正为 1，负为 0。"
    },
    {
        "id": "m12", "number": 12, "chapter": "ch4", "original": "作业第1题",
        "source": "2023 全国联考 · 38", "point": "4.8 NAT 地址转换", "difficulty": "基础",
        "stem": "某网络拓扑如下图所示，其中路由器 R2 实现 NAT 功能。若主机 H 向 Internet 发送一个 IP 分组，则经过 R2 转发后，该 IP 分组的源 IP 地址是（ ）。",
        "image": "assets/images/questions/ch4-p004.png", "imageAlt": "NAT 拓扑图",
        "options": [
            {"key": "A", "text": "192.168.0.33"}, {"key": "B", "text": "192.168.0.35"},
            {"key": "C", "text": "192.168.0.1"}, {"key": "D", "text": "192.168.0.3"}
        ],
        "answer": "A",
        "explanation": "主机 H 的 192.168.0.3 是内网地址，源 IP 出 R2 时要被 NAT 成 R2 的公网接口地址。图中 R1—R2 的 /30 链路是 192.168.0.32/30，R1 用 .34，R2 用 .33，所以转换后源 IP 为 192.168.0.33。",
        "trap": "NAT 改的是“源 IP”，不是目的 IP；别把内网网关 .1 或 H 的 .3 当公网地址。"
    },
    {
        "id": "m13", "number": 13, "chapter": "ch4", "original": "作业第2题",
        "source": "2023 全国联考 · 39", "point": "4.2 子网边界与可分配地址", "difficulty": "核心",
        "stem": "主机168.16.84.24/20所在子网的最小可分配地址和最大可分配地址分别是（ ）。",
        "options": [
            {"key": "A", "text": "168.16.80.1, 168.16.84.254"},
            {"key": "B", "text": "168.16.80.1, 168.16.95.254"},
            {"key": "C", "text": "168.16.84.1, 168.16.84.254"},
            {"key": "D", "text": "168.16.84.1, 168.16.95.254"}
        ],
        "answer": "B",
        "explanation": "/20 掩码 255.255.240.0。84 的二进制 0101 0100，保留高 4 位 0101=80，所以网络地址 168.16.80.0，广播地址 168.16.95.255，可用范围 .80.1~.95.254。故 B。",
        "trap": "不要用 84 直接当网络地址；子网边界要按 /20 的第三字节块（16 的倍数）对齐。"
    },
    {
        "id": "m14", "number": 14, "chapter": "ch4", "original": "作业第5题",
        "source": "2022 全国联考 · 35", "point": "4.2 子网掩码与默认网关", "difficulty": "核心",
        "stem": "下图所示网络中的主机 H 的子网掩码与默认网关分别是（ ）。",
        "image": "assets/images/questions/ch4-p022.png", "imageAlt": "主机 H 与路由器接口的 /27 拓扑",
        "options": [
            {"key": "A", "text": "255.255.255.192，192.168.1.1"},
            {"key": "B", "text": "255.255.255.192，192.168.1.62"},
            {"key": "C", "text": "255.255.255.224，192.168.1.1"},
            {"key": "D", "text": "255.255.255.224，192.168.1.62"}
        ],
        "answer": "D",
        "explanation": "路由器接口标了 192.168.1.62/27，/27 掩码为 255.255.255.224。H 的地址 192.168.1.60 与 .62 同属 192.168.1.32/27，所以 H 的网关就是直连路由器接口 .62。选 D。",
        "trap": "/27 的主机块 32 个；“网关 .1”是 /24 的习惯，不适用于这里。"
    },
    {
        "id": "m15", "number": 15, "chapter": "ch4", "original": "作业第7题",
        "source": "2021 全国联考 · 36", "point": "4.2.13 IP 分片", "difficulty": "拔高",
        "stem": "若路由器向 MTU=800B 的链路转发一个总长度为 1580B 的 IP 数据报（首部长度为 20B）时进行了分片，且每个分片尽可能大，则第 2 个分片的总长度字段和 MF 标志位的值分别是（ ）。",
        "options": [
            {"key": "A", "text": "796，0"}, {"key": "B", "text": "796，1"},
            {"key": "C", "text": "800，0"}, {"key": "D", "text": "800，1"}
        ],
        "answer": "B",
        "explanation": "数据部分 = 1580−20 = 1560B。每片数据必须是 8 的倍数，且 20 + 数据 ≤ 800，所以每片最多 776B（780 不是 8 的倍数）。分片：776 + 776 + 8，共 3 片。第 2 片总长 20+776 = 796B；后面还有第 3 片，因此 MF=1。",
        "trap": "总长度要加回首部 20B；MF 看“后面还有没有”，不是看“是不是最后一片数据为 8B”。"
    },
    {
        "id": "m16", "number": 16, "chapter": "ch4", "original": "作业第8题",
        "source": "2021 全国联考 · 37", "point": "4.6.3 距离向量路由算法", "difficulty": "拔高",
        "stem": "某网络中的所有路由器均采用距离向量路由算法计算路由。若路由器E与邻居路由器A、B、C和D之间的直接链路距离分别是8、10、12和6，且E收到邻居路由器的距离向量如表4-3所示，则路由器E更新后的到达目的网络Net1~Net4的距离分别是（ ）。",
        "image": "assets/images/questions/ch4-p037.png", "imageAlt": "邻居距离向量表",
        "options": [
            {"key": "A", "text": "9、10、12、6"}, {"key": "B", "text": "9、10、28、20"},
            {"key": "C", "text": "9、20、12、20"}, {"key": "D", "text": "9、20、28、20"}
        ],
        "answer": "D",
        "explanation": "距离向量更新：D_E(X)=min_{邻居Y}(d(E,Y)+D_Y(X))。<br>Net1：min(8+1,10+23,12+20,6+22)=9；<br>Net2：min(8+12,10+35,12+30,6+28)=20；<br>Net3：min(8+24,10+18,12+16,6+36)=28；<br>Net4：min(8+36,10+30,12+8,6+24)=20。答案 D（9、20、28、20）。",
        "trap": "是“直连 + 邻居向量”再取最小，不是只取邻居向量里的最小值；每一列都要算四个候选。"
    },
    {
        "id": "m17", "number": 17, "chapter": "ch4", "original": "作业第12题",
        "source": "2018 全国联考 · 38", "point": "4.2.5 路由聚合", "difficulty": "基础",
        "stem": "某路由表中有转发接口相同的4条路由表项，其目的网络地址分别为35.230.32.0/21、35.230.40.0/21、35.230.48.0/21和35.230.56.0/21，将这4条路由聚合后的目的网络地址为（ ）。",
        "options": [
            {"key": "A", "text": "35.230.0.0/19"}, {"key": "B", "text": "35.230.0.0/20"},
            {"key": "C", "text": "35.230.32.0/19"}, {"key": "D", "text": "35.230.32.0/20"}
        ],
        "answer": "C",
        "explanation": "四个 /21 的第三字节分别是 32、40、48、56，覆盖 32~63。共同前缀到第三字节前 3 位（32~63 的二进制前 3 位相同），因此聚合为 35.230.32.0/19（/19 的块大小 32）。",
        "trap": "聚合后的前缀长度可能比原来短；/19 的第三字节块是 32 的倍数，不是任意写 /18。"
    },
    {
        "id": "m18", "number": 18, "chapter": "ch5", "original": "作业第1题",
        "source": "2022 全国联考 · 38", "point": "5.8 超时后的慢开始与拥塞避免", "difficulty": "拔高",
        "stem": "假设主机甲和主机乙已建立一个TCP连接，最大段长MSS=1KB，甲一直有数据向乙发送，当甲的拥塞窗口为16KB时，计时器发生了超时，则甲的拥塞窗口再次增长到16KB所需要的时间至少是（ ）。",
        "options": [
            {"key": "A", "text": "4RTT"}, {"key": "B", "text": "5RTT"},
            {"key": "C", "text": "11RTT"}, {"key": "D", "text": "16RTT"}
        ],
        "answer": "C",
        "explanation": "超时：ssthresh = cwnd/2 = 8KB，cwnd = 1KB，慢开始。之后每个 RTT：1→2→4→8（3 个 RTT 到门限），再拥塞避免每 RTT +1KB：第 4~11 个 RTT 依次 9、10、11、12、13、14、15、16。共 11 个 RTT。",
        "trap": "到 8KB 后要切换为“每 RTT +1”，不是继续翻倍到 16。"
    },
    {
        "id": "m19", "number": 19, "chapter": "ch5", "original": "作业第3题",
        "source": "2021 全国联考 · 38", "point": "5.9 TCP 连接释放状态", "difficulty": "基础",
        "stem": "若客户端向服务器发送 FIN 段请求断开 TCP 连接，则当客户端收到服务器发送的 FIN 段并向服务器发 ACK 段后，客户端 TCP 状态转为（ ）。",
        "options": [
            {"key": "A", "text": "CLOSE_WAIT"}, {"key": "B", "text": "TIME_WAIT"},
            {"key": "C", "text": "FIN_WAIT_1"}, {"key": "D", "text": "FIN_WAIT_2"}
        ],
        "answer": "B",
        "explanation": "主动关闭方：发送 FIN 后进 FIN_WAIT_1；收到对方 ACK 进 FIN_WAIT_2；收到对方 FIN 并回 ACK 后进 TIME_WAIT，等待 2MSL 再进 CLOSED。题中“收到 FIN 并发出 ACK”正是从 FIN_WAIT_2 进入 TIME_WAIT。",
        "trap": "CLOSE_WAIT 是被动关闭方收到 FIN 后进入的状态，不要和 TIME_WAIT 混。"
    },
    {
        "id": "m20", "number": 20, "chapter": "ch5", "original": "作业第11题",
        "source": "2017 全国联考 · 39", "point": "5.8 慢开始与发送窗口", "difficulty": "核心",
        "stem": "若甲向乙发起一个TCP连接，最大段长MSS=1KB，RTT=5ms，乙开辟的接收缓存为64KB，则甲从连接建立成功至发送窗口达到32KB，需经过的时间至少是（ ）。",
        "options": [
            {"key": "A", "text": "25ms"}, {"key": "B", "text": "30ms"},
            {"key": "C", "text": "160ms"}, {"key": "D", "text": "165ms"}
        ],
        "answer": "A",
        "explanation": "未给 ssthresh，默认一直慢开始（或门限足够大）：每个 RTT 拥塞窗口翻倍，1→2→4→8→16→32 KB，需要 5 个 RTT；发送窗口 = min(cwnd, rwnd)=min(32,64)=32 KB。5×5ms=25ms。",
        "trap": "接收缓存 64KB 不限制；若接收窗口小于 32 才会成为瓶颈。"
    },
    {
        "id": "m21", "number": 21, "chapter": "ch5", "original": "作业第15题",
        "source": "2014 全国联考 · 39", "point": "5.2 UDP 协议特点", "difficulty": "基础",
        "stem": "下列关于UDP协议的叙述中，正确的是（ ）。",
        "context": "I. 提供无连接服务　　II. 提供复用/分用服务　　III. 通过差错校验，保障可靠数据传输",
        "options": [
            {"key": "A", "text": "仅 I"}, {"key": "B", "text": "仅 I、II"},
            {"key": "C", "text": "仅 II、III"}, {"key": "D", "text": "I、II、III"}
        ],
        "answer": "B",
        "explanation": "UDP 无连接、不可靠、面向报文，但通过端口号实现复用/分用，所以 I、II 对。UDP 的校验和只能发现部分比特差错，发现后通常直接丢弃，不重传、不保证可靠，故 III 错。",
        "trap": "有校验和 ≠ 可靠传输。可靠需要确认、重传、排序等机制。"
    },
    {
        "id": "m22", "number": 22, "chapter": "ch5", "original": "作业第21题",
        "source": "2009 全国联考 · 39", "point": "5.8 超时后的 4 个 RTT", "difficulty": "核心",
        "stem": "一个TCP连接总是以1KB的最大段发送TCP段，发送方有足够多的数据要发送。当拥塞窗口为16KB时发生了超时，如果接下来的4个RTT（往返时间）内的TCP段的传输都是成功的，那么当第4个RTT内发送的所有TCP段都得到肯定应答时，拥塞窗口大小是（ ）。",
        "options": [
            {"key": "A", "text": "7KB"}, {"key": "B", "text": "8KB"},
            {"key": "C", "text": "9KB"}, {"key": "D", "text": "16KB"}
        ],
        "answer": "C",
        "explanation": "超时后：ssthresh=8KB，cwnd=1KB。随后 4 个 RTT：第1个→2，第2个→4，第3个→8（到门限），第4个进入拥塞避免只加 1，→9 KB。",
        "trap": "第3个 RTT 到 8KB 后要立即切换算法，第4个 RTT 不能翻倍成 16。"
    },
    {
        "id": "m23", "number": 23, "chapter": "ch6", "original": "作业第4题",
        "source": "2018 全国联考 · 40", "point": "6.3 SMTP 的传输内容", "difficulty": "基础",
        "stem": "无须转换即可由SMTP协议直接传输的内容是（ ）。",
        "options": [
            {"key": "A", "text": "JPEG图像"}, {"key": "B", "text": "MPEG视频"},
            {"key": "C", "text": "EXE文件"}, {"key": "D", "text": "ASCII文本"}
        ],
        "answer": "D",
        "explanation": "原始 SMTP 面向 7 位 ASCII 文本，图像/视频/可执行文件等二进制内容必须先经 MIME 等机制编码。因此无须转换可直接传的是 ASCII 文本。",
        "trap": "SMTP 不是“什么都能直接传”；二进制附件需要编码。"
    },
    {
        "id": "m24", "number": 24, "chapter": "ch6", "original": "作业第9题",
        "source": "2014 全国联考 · 40", "point": "6.1 应用层协议与底层协议", "difficulty": "基础",
        "stem": "使用浏览器访问某大学Web网站主页时，不可能使用到的协议是（ ）。",
        "options": [
            {"key": "A", "text": "PPP"}, {"key": "B", "text": "ARP"},
            {"key": "C", "text": "UDP"}, {"key": "D", "text": "SMTP"}
        ],
        "answer": "D",
        "explanation": "访问网页可用 PPP 拨号接入、用 ARP 解析网关 MAC、用 UDP 做 DNS 查询；SMTP 是发邮件协议，单纯浏览网页不需要它。",
        "trap": "“不可能使用”要区分：网页访问通常不用 SMTP，但 DNS 的 UDP 会用到。"
    },
    {
        "id": "m25", "number": 25, "chapter": "ch6", "original": "作业第11题",
        "source": "2012 全国联考 · 40", "point": "6.3 电子邮件协议流程", "difficulty": "核心",
        "stem": "若用户1与用户2之间发送和接收电子邮件的过程如图6.3所示，则图中①、②、③阶段分别使用的应用层协议可以是（ ）。",
        "image": "assets/images/questions/ch6-p073.png", "imageAlt": "电子邮件发送与接收三阶段图",
        "options": [
            {"key": "A", "text": "SMTP、SMTP、SMTP"},
            {"key": "B", "text": "POP3、SMTP、POP3"},
            {"key": "C", "text": "POP3、SNTP、SMTP"},
            {"key": "D", "text": "SMTP、SMTP、POP3"}
        ],
        "answer": "D",
        "explanation": "① 用户1的邮件客户端→发送方邮件服务器：SMTP；② 发送方邮件服务器→接收方邮件服务器：SMTP；③ 接收方邮件服务器→用户2的邮件客户端：POP3（也可用 IMAP）。因此 D。",
        "trap": "SMTP 负责“发送/服务器之间”，POP3/IMAP 负责“收”；不要看到“接收”就把它放到第一阶段。"
    }
]

bigs = [
    {
        "id": "big1", "number": 1, "chapter": "ch3", "source": "全国联考 2010 · 47（9分）", "origin": "作业原题",
        "title": "CSMA/CD：冲突检测时间与有效数据传输速率",
        "tags": ["CSMA/CD", "冲突检测", "最小帧长", "有效速率"],
        "summary": "把“同时发”与“临界发”两种冲突画清楚，再算发送周期。",
        "stem": "某局域网采用CSMA/CD协议实现介质访问控制，数据传输速率为10Mb/s，主机甲和主机乙之间的距离是2km，信号传播速率是200000km/s。请回答下列问题，要求说明理由或写出计算过程。",
        "parts": [
            {"label": "（1）", "text": "若主机甲和主机乙发送数据时发生冲突，则从开始发送数据的时刻起，到两台主机均检测到冲突为止，最短需要经过多长时间？最长需要经过多长时间（假设主机甲和主机乙在发送数据的过程中，其他主机不发送数据）？"},
            {"label": "（2）", "text": "若网络不存在任何冲突与差错，主机甲总是以标准的最长以太网数据帧（1518B）向主机乙发送数据，主机乙每成功收到一个数据帧后立即向主机甲发送一个64B的确认帧，主机甲收到确认帧后方可发送下一个数据帧。此时主机甲的有效数据传输速率是多少（不考虑以太网的前导码）？"}
        ],
        "answer": [
            {
                "heading": "标准答案",
                "html": "<ul><li>（1）最短 <b>0.01 ms</b>，最长 <b>0.02 ms</b>。</li><li>（2）发送周期 <b>1.2856 ms</b>，有效数据传输速率约为 <b>9.33 Mb/s</b>（约 9.334 Mb/s）。</li></ul>"
            },
            {
                "heading": "推理过程",
                "html": "<p>单程传播时延：τ = 2 km ÷ 200000 km/s = 1×10⁻⁵ s = 0.01 ms。</p><p><b>（1）</b>若甲、乙同时发送，信号在中点相遇，冲突信号再各自返回，双方都在 t=τ 时检测到冲突，所以最短为 τ=0.01 ms。若乙在甲的信号即将到达前才开始发送，乙几乎立即检测到冲突，而甲要等冲突信号传回，最晚约为 2τ=0.02 ms，所以最长 0.02 ms。</p><p><b>（2）</b>帧的发送时延：t₁ = 1518×8 ÷ 10×10⁶ = 1.2144 ms；确认帧发送时延：t₂ = 64×8 ÷ 10×10⁶ = 0.0512 ms；确认帧往返传播时延 = 2×0.01=0.02 ms。发送周期 T = t₁+t₂+2τ = 1.2856 ms。有效数据为 1500B（1518B 帧减去 18B 首部/尾部），有效速率 = 1500×8 / (1.2856×10⁻³) ≈ 9.334×10⁶ bit/s ≈ 9.33 Mb/s。</p>"
            },
            {
                "heading": "踩分点与易错点",
                "html": "<ul><li>“最短”不是中点时间 τ/2，而是信号撞上后还要传回两端，双方检测到共 τ。</li><li>“最长”取 2τ；不要漏掉确认帧的传播时延。</li><li>有效数据是 1500B，不是 1518B；1518B 只是发送周期里的“占用时间”。</li><li>公式：Lmin=2τR；本题虽未直接问最小帧，但 10 Mb/s 以太网最小帧 64B 对应 51.2 μs 争用期。</li></ul>"
            }
        ]
    },
    {
        "id": "big2", "number": 2, "chapter": "ch4", "source": "全国联考 2018 · 47（9分）", "origin": "作业原题",
        "title": "子网划分 + IP 分片：一张图吃透网络层计算",
        "tags": ["子网划分", "广播地址", "IP 分片", "MTU"],
        "summary": "先定 /25，再做地址盘点，最后按“数据长度是 8 的倍数”分片。",
        "image": "assets/images/questions/ch4-p063.png",
        "imageAlt": "销售部、技术部与路由器 MTU 拓扑",
        "stem": "某公司网络拓扑如图4.5所示。IP地址空间192.168.1.0/24被均分给销售部和技术部两个子网，并已分别为部分主机和路由器接口分配了IP地址，销售部子网的MTU=1500B，技术部子网的MTU=800B。",
        "parts": [
            {"label": "（1）", "text": "销售部子网的广播地址是什么？技术部子网的子网地址是什么？若每台主机仅分配一个IP地址，则技术部子网还可以连接多少台主机？"},
            {"label": "（2）", "text": "假设主机192.168.1.1向主机192.168.1.208发送一个总长度为1500B的IP分组，IP分组的首部长度为20B，路由器在通过接口F1转发该分组时进行了分片。若分片时尽可能分为最大片，则一个最大IP分片封装数据的字节数是多少？至少需要分为几个分片？每个分片的片偏移量是多少？"}
        ],
        "answer": [
            {
                "heading": "标准答案",
                "html": "<ul><li>（1）销售部广播地址：<b>192.168.1.127</b>；技术部子网地址：<b>192.168.1.128</b>；技术部还可以连接 <b>45</b> 台主机。</li><li>（2）最大分片数据：<b>776B</b>；至少 <b>2</b> 个分片；片偏移量分别为 <b>0</b> 和 <b>97</b>。</li></ul>"
            },
            {
                "heading": "推理过程",
                "html": "<p><b>（1）地址盘点：</b>/24 均分为两个 /25，每块 128 个地址。销售部 192.168.1.0/25，主机位 7 位，广播地址是主机位全 1：192.168.1.127。技术部 192.168.1.128/25，网络地址 192.168.1.128，广播地址 192.168.1.255。</p><p>技术部可用主机地址 = 2⁷−2 = 126 个（.129~.254）。已给主机 .129~.208 共 80 个，路由器 F1 接口 .254 又占 1 个，因此还能接 126−80−1 = <b>45</b> 台。</p><p><b>（2）分片：</b>数据部分 = 1500−20 = 1480B。MTU=800B，每片 IP 首部 20B，数据上限 780B；数据长度必须是 8 的倍数，最大取 776B（780÷8 余 4）。第一片 776B，剩余 704B，第二片即可装完；共 2 片。偏移量以 8B 为单位：第一片 0，第二片 776÷8=97。</p>"
            },
            {
                "heading": "踩分点与易错点",
                "html": "<ul><li>技术部要扣掉广播、网络地址和路由器接口 .254，答案 45 而不是 46。</li><li>“总长度”含 IP 首部；“分片数据”不含首部。</li><li>最大数据 776 不是 780；片偏移按 8B 为单位，所以是 97 不是 776。</li><li>2 个分片的 MF：第 1 片 MF=1，第 2 片 MF=0。</li></ul>"
            }
        ]
    },
    {
        "id": "big3", "number": 3, "chapter": "ch4", "source": "全国联考 2024 · 47（9分）", "origin": "补充真题（作业未收录）",
        "title": "路由协议综合：RIP 距离向量 + OSPF/BGP",
        "tags": ["RIP", "距离向量", "OSPF", "BGP", "TTL"],
        "summary": "第（3）问是纯距离向量收敛；其余部分把选型、TTL、eBGP/iBGP、BGP 选路串起来。",
        "image": "assets/images/supplement/route-big.svg",
        "imageAlt": "2024 年 408 第 47 题四自治系统拓扑示意图",
        "imageNote": "拓扑示意图依据题干重绘；原题图为黑白印刷图。",
        "stem": "假设现有互联网中的4个自治系统互连拓扑示意图如题47图所示。其中，AS1运行内部网关协议RIP；AS3规模较小，自治系统内任意两个主机间通信，经过路由器数不超过15个；AS4规模较大，自治系统内任意两个主机间通信，经过路由器数量可能超过20个。",
        "parts": [
            {"label": "（1）", "text": "若仅有RIP和OSPF内部网关协议供选择，则AS4应选择哪个协议？"},
            {"label": "（2）", "text": "若AS3中的某主机向本自治系统另一主机发送1个IP分组，为确保该IP分组能正常接收，则该IP分组的初始TTL值应至少设置为多少？"},
            {"label": "（3）", "text": "设AS1中的路由器同一时刻启动，启动后立即构建并交换初始距离向量，之后每隔30s交换一次最新的距离向量。则从交换初始距离向量时刻算起，R11～R16路由器均获到达网络210.2.4.0/24的正确路由，至少需多长时间？"},
            {"label": "（4）", "text": "R44向R13通告到达网络136.5.16.0/20路由时，由BGP协议哪类会话完成？通过哪个BGP报文通告？R13通过BGP协议的哪类会话将该网络可达性信息通告给R14和R15？"},
            {"label": "（5）", "text": "若R14和R15均收到分别由R11、R12、R13通告的到达网络136.5.16.0/20的可达性信息为：经R11：AS路径 AS2 AS8 AS19；经R12：AS路径 AS3 AS7 AS11 AS19；经R13：AS路径 AS4 AS10 AS19。则在无策略约束情况下，R14和R15更新路由表后，各自路由表中到达网络136.5.16.0/20路由的下一跳分别是什么？"}
        ],
        "answer": [
            {
                "heading": "标准答案",
                "html": "<ul><li>（1）<b>OSPF</b>。AS4 内经过路由器数可能超过 20，超过 RIP 的 15 跳上限。</li><li>（2）<b>16</b>。</li><li>（3）至少 <b>60 s</b>。</li><li>（4）R44→R13：<b>eBGP</b>，使用 <b>BGP Update</b> 报文；R13→R14/R15：<b>iBGP</b>。</li><li>（5）R14 下一跳 <b>R11</b>；R15 下一跳 <b>R13</b>。</li></ul>"
            },
            {
                "heading": "推理过程",
                "html": "<p><b>（1）</b>RIP 最大可用跳数 15，16 表示不可达；AS4 内可能超过 20 个路由器，必须选 OSPF（链路状态，不受 15 跳限制）。</p><p><b>（2）</b>每经过一个路由器 TTL 减 1。AS3 内最多经过 15 个路由器，要保证到达时 TTL 仍 ≥1，初始 TTL≥15+1=16。</p><p><b>（3）</b>210.2.4.0/24 直连 R16。t=0 第一次交换，R16 的邻居得到路由；t=30s 这些路由器再向邻居传播；t=60s 距离 3 跳的 R11 也得到。因此 R11~R16 全部获得至少 60s（R11 是 3 跳，需要第 3 次交换）。</p><p><b>（4）</b>R44（AS4）与 R13（AS1）属于不同自治系统，使用 eBGP 会话；BGP 用 Update 报文通告可达性。R13 在 AS1 内部向 R14、R15 转发，使用 iBGP 会话。</p><p><b>（5）</b>三条 AS 路径长度分别为 3、4、3。无策略约束时 BGP 优先最短 AS_PATH，所以排除经 R12；R11 与 R13 同为 3。随后比较到下一跳的 IGP 代价：R14 到 R11 更近，选 R11；R15 到 R13 更近，选 R13。</p>"
            },
            {
                "heading": "踩分点与易错点",
                "html": "<ul><li>RIP 的 15/16 是高频陷阱：15 是最大可用跳数，16 是“不可达”。</li><li>TTL 初值不是 15，路由器数 n 时至少 n+1。</li><li>距离向量收敛题不要把“30s 后”写成 30s；保证全部 3 跳路由器收到要 60s（初始交换 + 两轮后续交换）。</li><li>“R13 向 R14/R15”是 AS 内部，所以 iBGP，不是 eBGP。</li><li>BGP 选路先看 AS_PATH 长度，再看本地优先级/IGP 代价等；本题“无策略约束”是关键。</li></ul>"
            }
        ]
    },
    {
        "id": "big4", "number": 4, "chapter": "ch5", "source": "全国联考 2023 · 47（9分）", "origin": "补充真题（作业未收录）",
        "title": "TCP 拥塞控制：慢开始、拥塞避免与 6 个 RTT",
        "tags": ["拥塞窗口", "慢开始", "拥塞避免", "FTP", "RTT"],
        "summary": "把 18 个 MSS 按 RTT 列表发送；同时照顾 FTP 控制/数据连接与序号。",
        "stem": "如图，主机H登录到FTP服务器后，向服务器上传一个大小为18000B的文件F，假设H传输F建立数据连接时，选择的初始序号为100，MSS=1000B，拥塞控制的初始阈值ssthresh=4MSS，RTT=10ms，忽略TCP的传输时延，在F的传送过程中，H以MSS段向服务器发送数据，且始终没有错误、丢包和乱序。",
        "parts": [
            {"label": "（1）", "text": "FTP的控制连接是持久的还是非持久的？FTP的数据连接是持久的还是非持久的？H登录服务器时，建立的FTP连接是数据连接还是控制连接？"},
            {"label": "（2）", "text": "H通过数据连接发送F时，F的第一个字节序号是多少？在断开数据连接的过程中，FTP发送的第二次挥手的ACK序号是多少？"},
            {"label": "（3）", "text": "F发送过程中，当H收到确认序号为2101的确认段时，H的拥塞窗口调整为多少？收到确认序号为7101的确认段时，H的拥塞窗口调整为多少？"},
            {"label": "（4）", "text": "H从请求建立数据连接开始，到确认F已被服务器全部接收为止，至少要多长时间？期间应用层数据平均发送速率是多少？"}
        ],
        "answer": [
            {
                "heading": "标准答案",
                "html": "<ul><li>（1）控制连接<b>持久</b>；数据连接<b>非持久</b>；登录时建立的是<b>控制连接</b>。</li><li>（2）第一个字节序号 <b>101</b>；第二次挥手的 ACK 序号 <b>18102</b>。</li><li>（3）收到 ack=2101 时 cwnd=<b>3 MSS</b>；收到 ack=7101 时 cwnd=<b>5 MSS</b>。</li><li>（4）至少 <b>60 ms（6 RTT）</b>；平均发送速率 <b>2.4 Mb/s</b>（=0.3 MB/s）。</li></ul>"
            },
            {
                "heading": "推理过程",
                "html": "<p><b>（1）</b>FTP 的控制连接在整次会话期间保持，数据连接每次传输文件时单独建立、传完即关；登录、输入用户名口令走控制连接。</p><p><b>（2）</b>数据连接 SYN 的初始序号为 100，SYN 占 1 个序号，所以文件第一个字节是 101。18000B 占 101~18100，最后发送 FIN 的序号为 18101；服务器第二次挥手回 ACK，确认到 FIN，ACK=18102。</p><p><b>（3）</b>数据段序号：第1段 101~1100，第2段 1101~2100，第3段 2101~3100，……。收到 ack=2101（已确认 2 段）时，处于慢开始，cwnd 1→2→3，所以为 3 MSS。ssthresh=4 MSS，cwnd 到 4 后转拥塞避免；收到 ack=7101 时已确认 7 个段，4 个 RTT 的累积确认使窗口从 4 线性增到 5 MSS。</p><p><b>（4）</b>文件共 18000÷1000=18 个 MSS。1 RTT 建立数据连接；之后：</p><table class='mini-table'><thead><tr><th>数据 RTT</th><th>cwnd</th><th>本 RTT 发送</th><th>累计</th></tr></thead><tbody><tr><td>1</td><td>1</td><td>1</td><td>1</td></tr><tr><td>2</td><td>2</td><td>2</td><td>3</td></tr><tr><td>3</td><td>4</td><td>4</td><td>7</td></tr><tr><td>4</td><td>5</td><td>5</td><td>12</td></tr><tr><td>5</td><td>6</td><td>6</td><td>18</td></tr></tbody></table><p>共 1+5=6 个 RTT = 60ms。平均速率 = 18000×8 ÷ 0.06s = 2.4×10⁶ bit/s = 2.4 Mb/s。</p>"
            },
            {
                "heading": "踩分点与易错点",
                "html": "<ul><li>FTP：控制连接持久、数据连接非持久；登录走控制连接。</li><li>SYN 占 1 个序号：初始序号 100 不是数据第一字节；数据第一字节 101。</li><li>FIN 也占 1 个序号，所以最后 FIN 的序号是 18101，ACK 是 18102。</li><li>ssthresh=4 时，cwnd=4 之后是拥塞避免，不是继续翻倍；这是 4→5 而不是 4→8 的关键。</li><li>6 RTT 中别忘了建立连接的 1 RTT。</li></ul>"
            }
        ]
    },
    {
        "id": "big5", "number": 5, "chapter": "ch6", "source": "全国联考 2021 · 47（9分）", "origin": "作业原题",
        "title": "实验综合：一次 Web 访问的 ARP、交换表与 DNS",
        "tags": ["ARP", "交换机自学习", "DNS", "HTTP", "封装"],
        "summary": "从 ARP 表与交换表为空开始，追踪 H1 访问 www.abc.com 的帧。",
        "image": "assets/images/questions/ch6-p004.png",
        "imageAlt": "H1、H2、DNS、R 与交换机 S 的拓扑",
        "stem": "某网络拓扑如图6.1所示。以太网交换机S通过路由器R与互联网互连。路由器部分接口、本地域名服务器、H1、H2的IP地址和MAC地址如图6.1中所示。在t₀时刻H1的ARP表和S的交换表均为空，H1在此刻利用浏览器通过域名www.abc.com请求访问Web服务器，在t₂时刻（t₂>t₀）S第一次收到了封装HTTP请求报文的以太网帧。假设从t₀到t₂期间网络未发生任何与此次Web访问无关的网络通信。",
        "parts": [
            {"label": "（1）", "text": "从t₀到t₂期间，H1除了HTTP之外还运行了哪个应用层协议？从应用层到数据链路层，该应用层协议报文是通过哪些协议进行逐层封装的？"},
            {"label": "（2）", "text": "若S的交换表结构为〈MAC地址，端口〉，则t₂时刻S交换表的内容是什么？"},
            {"label": "（3）", "text": "从t₀到t₂期间，H2至少会接收到几个与此次Web访问相关的帧？接收到的是什么帧？帧的目的MAC地址是什么？"}
        ],
        "answer": [
            {
                "heading": "标准答案",
                "html": "<ul><li>（1）还运行了 <b>DNS</b>。DNS 报文封装为：<b>DNS → UDP → IP → 以太网帧</b>。（HTTP 则是 HTTP→TCP→IP→以太网。）</li><li>（2）交换表有 3 项：<b>00-11-22-33-44-cc → 端口4</b>（H1）；<b>00-11-22-33-44-bb → 端口1</b>（本地域名服务器）；<b>00-11-22-33-44-aa → 端口2</b>（路由器 R）。</li><li>（3）至少 <b>2 个帧</b>；都是 <b>ARP 请求帧</b>（H1 先找本地 DNS 的 MAC，再找默认网关 R 的 MAC），目的 MAC 都是 <b>FF-FF-FF-FF-FF-FF</b>。</li></ul>"
            },
            {
                "heading": "推理过程",
                "html": "<p><b>（1）</b>浏览器要先解析 www.abc.com，必然使用 DNS。DNS 是应用层协议，通常承载在 UDP 上；UDP 交给 IP，IP 再封装成以太网帧。</p><p><b>（2）</b>t₀ 时 ARP 表、交换表为空。H1 首先广播 ARP 请求本地 DNS 的 MAC，交换表学习 H1→端口4；DNS 单播回复，交换表学习 DNS→端口1。随后 H1 获得域名对应 IP，需要把 HTTP 交给默认网关 R，于是广播 ARP 请求 R 的 MAC，R 单播回复，交换表学习 R→端口2。t₂ 时 HTTP 帧到达 S，表里就是这三项；H2 从未发送帧，因此没有 H2 的表项。</p><p><b>（3）</b>H2 没有参与通信，但 H1 的两次 ARP 请求都是广播帧，交换机向除入口外的所有端口泛洪，H2 会收到；H2 不会收到单播的 DNS 查询/响应，也不会收到 H1→R 的 HTTP 单播。因此至少 2 个 ARP 请求，目的 MAC 均为广播地址 FF-FF-FF-FF-FF-FF。</p>"
            },
            {
                "heading": "踩分点与易错点",
                "html": "<ul><li>“ARP 表为空，交换表为空”是题眼：先 ARP 本地 DNS，再 ARP 默认网关；交换表从这两个过程学习。</li><li>交换表项是“MAC→端口”，不是“IP→MAC”；不要写成 ARP 表。</li><li>H2 只收广播 ARP 请求；它不会收到 DNS 应答，也不会收到 HTTP 请求。</li><li>若问“DNS 查询过程”要能继续展开：本地 DNS 未命中时递归/迭代查询；本题 t₂ 前只需解析到 IP。</li></ul>"
            }
        ]
    }
]

mindmaps = [
    {
        "id": "overview", "chapter": "ch1", "title": "第一章 概述",
        "image": "assets/images/mindmap-overview.webp", "pdf": "assets/docs/01-overview-mindmap.pdf",
        "desc": "性能指标、体系结构、协议三要素与交换方式。",
        "must": ["五层/TCP-IP 体系", "协议三要素", "发送/传播时延", "吞吐量"]
    },
    {
        "id": "physical", "chapter": "ch2", "title": "第二章 物理层",
        "image": "assets/images/mindmap-physical.webp", "pdf": "assets/docs/02-physical-mindmap.pdf",
        "desc": "四特性、数据通信、编码、调制、极限容量、复用。",
        "must": ["奈氏准则", "香农公式", "曼彻斯特/差分曼彻斯特", "CDMA"]
    },
    {
        "id": "datalink", "chapter": "ch3", "title": "第三章 数据链路层",
        "image": "assets/images/mindmap-datalink.png", "pdf": "assets/docs/03-datalink-mindmap.pdf",
        "desc": "封装成帧、透明传输、差错控制、CSMA/CD、交换机。",
        "must": ["三个基本问题", "CSMA/CD", "退避算法", "碰撞域/广播域"]
    },
    {
        "id": "network", "chapter": "ch4", "title": "第四章 网络层",
        "image": "assets/images/mindmap-network.png", "pdf": "assets/docs/04-network-mindmap.pdf",
        "desc": "IP、CIDR、ARP、ICMP、IPv6、RIP/OSPF/BGP、NAT。",
        "must": ["子网与最长前缀", "IP 分片", "RIP 距离向量", "NAT/NAPT"]
    },
    {
        "id": "transport", "chapter": "ch5", "title": "第五章 运输层",
        "image": "assets/images/mindmap-transport.png", "pdf": "assets/docs/05-transport-mindmap.pdf",
        "desc": "UDP/TCP、可靠传输、滑动窗口、流量控制、拥塞控制、连接管理。",
        "must": ["TCP 首部", "三次握手/四次挥手", "发送窗口", "拥塞控制四件事"]
    },
    {
        "id": "application", "chapter": "ch6", "title": "第六章 应用层（自绘速查）",
        "app": True, "desc": "课程没有提供第六章思维导图 PDF；这里用协议关系图补齐。",
        "must": ["DNS", "HTTP", "FTP", "SMTP/POP3/IMAP", "DHCP"]
    }
]

labs = [
    {
        "id": "wireshark", "title": "Wireshark 抓包与过滤", "tag": "基础",
        "goal": "会抓包、会过滤、会看 Frame/Ethernet/IP/TCP 四层。",
        "steps": ["选择网卡，开始抓包；复现一次 ping 或 curl。", "在显示过滤器输入 ip.addr == 目标IP。", "展开 IP 首部看源/目的 IP、TTL、协议号。", "展开 TCP/UDP 看端口、Seq/Ack、Flags。"],
        "exam": "抓包大题的第一步：先写过滤器，再逐层读字段。"
    },
    {
        "id": "devices", "title": "Hub / Switch / Router 与冲突域", "tag": "必考",
        "goal": "分清集线器、交换机、路由器的层次与域。",
        "steps": ["Hub：一层设备，所有端口共享一个冲突域。", "Switch：二层设备，每个端口一个冲突域，默认一个广播域。", "Router：三层设备，每个接口一个广播域与冲突域。", "在 Packet Tracer 中分别用 Hub/交换机/路由器搭建并观察冲突。"],
        "exam": "“三个设备区别”“碰撞域/广播域”选择题与简答都可能考。"
    },
    {
        "id": "arp", "title": "ARP 协议抓包", "tag": "必考",
        "goal": "能解释 ARP 请求/应答中源 MAC、目的 MAC、Sender/Target IP。",
        "steps": ["清空 ARP 缓存，ping 同网段主机。", "抓 ARP：request 的 Opcode=1，reply 的 Opcode=2。", "请求中 Target MAC 全 0，目标 MAC 是广播。", "应答是单播，Sender 是被请求方。"],
        "exam": "与 2021·47 实验大题直接对应；注意“IP→MAC”方向。"
    },
    {
        "id": "subnet", "title": "子网划分实验", "tag": "必考",
        "goal": "把题目中的网段拆成部门子网并配置网关。",
        "steps": ["先写掩码，求网络地址和广播地址。", "列出可用主机范围。", "给路由器接口、主机配置 IP/掩码/默认网关。", "用 ping 验证同网段与跨网段通信。"],
        "exam": "对应网络层大题（2018·47）；“最小/最大地址”是基础。"
    },
    {
        "id": "icmp", "title": "ICMP 询问与差错报文", "tag": "常考",
        "goal": "分清 Type 8/0 与 Type 3/11。",
        "steps": ["ping：Echo request Type 8，Echo reply Type 0。", "tracert：TTL 过期 Type 11。", "端口不可达：Destination unreachable Type 3，Code 3。", "ICMP 报文被封装在 IP 中，协议号 1。"],
        "exam": "如果抓包问 TTL 超时/目的不可达，先看 Type 与 Code。"
    },
    {
        "id": "route", "title": "RIP / 静态路由实验", "tag": "常考",
        "goal": "会读路由表、理解 RIP 每 30s 交换距离向量。",
        "steps": ["静态路由：ip route 目的网络 掩码 下一跳。", "RIP：router rip / network 直连网段。", "查看 show ip route，R 表示 RIP，C 表示直连。", "观察 TTL、下一跳、度量值变化。"],
        "exam": "与路由协议大题（2024·47 第3问）相连；RIP 16 不可达。"
    },
    {
        "id": "napt", "title": "NAT / NAPT 实验", "tag": "常考",
        "goal": "理解内网主机如何共享公网地址。",
        "steps": ["配置 inside/outside 接口。", "配置公网地址池和 ACL。", "ip nat inside source list ... overload 做端口复用。", "查看 NAT 映射表，观察源 IP/端口变化。"],
        "exam": "选择题问“经过 R2 后源 IP 变谁”；答案通常是 R2 的公网接口。"
    },
    {
        "id": "tcp", "title": "TCP 三次握手 / 四次挥手", "tag": "必考",
        "goal": "在 Wireshark 里识别 SYN、SYN/ACK、ACK 与 FIN。",
        "steps": ["过滤 tcp.port == 80。", "看 Flags：SYN、ACK、FIN、RST。", "看相对 Seq/Ack：SYN 占 1，FIN 占 1。", "看 Window 与 MSS 选项。"],
        "exam": "连接管理、序号计算、TIME_WAIT 都是选择题常客。"
    },
    {
        "id": "dns", "title": "DNS / DHCP 实验", "tag": "了解",
        "goal": "会区分递归/迭代查询与 DHCP 四步。",
        "steps": ["DNS：查询→响应；看 A 记录和 TTL。", "递归：本地 DNS 帮客户端跑完全程。", "迭代：根/TLD/权威逐级给下一跳。", "DHCP：Discover/Offer/Request/ACK。"],
        "exam": "应用层选择题会考协议、端口和查询方式；DNS 也常出现在 Web 访问大题。"
    }
]

cheats = [
    {
        "title": "性能与物理层", "icon": "01", "items": [
            ("奈氏准则", "C = 2W log₂M", "无噪声；码元速率上限 2W Baud；bit/s = Baud×log₂M"),
            ("香农公式", "C = W log₂(1+S/N)", "有噪声；S/N 是功率比，30dB=1000"),
            ("分贝换算", "SNR_dB = 10 log₁₀(S/N)", "20dB=100，30dB=1000，40dB=10000"),
            ("发送时延", "L / R", "L 是帧长(bit)，R 是发送速率(bit/s)"),
            ("传播时延", "d / v", "d 是链路长度，v 是信号传播速度"),
            ("时延带宽积", "传播时延 × 带宽", "管道中能容纳的比特数"),
            ("吞吐量", "路径瓶颈链路的带宽", "多路径时先看有没有共享瓶颈")
        ]
    },
    {
        "title": "链路层", "icon": "02", "items": [
            ("最小帧长", "Lmin = 2τR", "10Mb/s 以太网争用期 51.2μs，最小帧 64B"),
            ("二进制指数退避", "k=min(n,10)，r∈[0,2^k−1]", "等待 r×争用期；n 是连续冲突次数"),
            ("CSMA/CD", "先听后发、边发边听、冲突停发、随机重发", "超过 16 次重传则丢弃"),
            ("以太网 MAC", "无连接、不可靠", "差错帧直接丢弃，不出确认"),
            ("MAC 地址三类", "单播 / 组播 / 广播", "48 位；第 1 字节最低位 I/G 为 0/1；广播全 1，只能作目的"),
            ("设备隔离", "Hub 不隔离；Switch 隔冲突域；Router 隔广播域", "默认交换机不隔广播域，VLAN 才隔"),
            ("以太网命名", "速率 + BASE + 媒体", "T=双绞线；5/2=同轴；BASE=基带"),
            ("以太网 V2 帧", "6+6+2+46~1500+4", "最小 64B，最大 1518B；前导码不算在帧内"),
            ("全双工与高速", "全双工不用 CSMA/CD", "100BASE-TX/T4/FX；千兆半双工才用载波延伸")
        ]
    },
    {
        "title": "网络层与路由", "icon": "03", "items": [
            ("/n 地址块", "2^(32−n) 个地址", "可用主机 2^(32−n)−2"),
            ("网络地址", "IP AND 掩码", "主机位全 0"),
            ("广播地址", "网络地址 + 主机位全 1", "最小可分配=网络+1；最大=广播−1"),
            ("IP 分片", "数据长度是 8 的倍数", "片偏移 = 数据起点/8；MF 看后面还有没有"),
            ("RIP", "距离向量；最大 15，16 不可达", "每 30s 交换；UDP 520"),
            ("OSPF", "链路状态；IP 协议号 89", "不受 15 跳限制"),
            ("BGP", "路径向量；TCP 179", "eBGP：AS 间；iBGP：AS 内"),
            ("ARP", "IP → MAC", "广播请求、单播应答；路由器不转发 ARP；ARP 表记录 IP-MAC"),
            ("IP/MAC 变化", "路由器转发：IP 通常不变，MAC 逐跳改变", "NAT 才改 IP；注意别和 MAC 混"),
            ("NAT / NAPT", "改源/目的 IP；NAPT 再改端口", "内网主机出公网通常改源 IP")
        ]
    },
    {
        "title": "运输层", "icon": "04", "items": [
            ("TCP 首部", "最小 20B", "MSS 是数据部分最大长度"),
            ("序号 / 确认号", "ACK=期望收到的下一个字节", "SYN、FIN 各占 1 个序号"),
            ("三次握手", "SYN → SYN+ACK → ACK", "建立连接需要 1 RTT"),
            ("四次挥手", "FIN → ACK → FIN → ACK", "主动关闭方最后进 TIME_WAIT，等 2MSL"),
            ("发送窗口", "min(cwnd, rwnd)", "拥塞窗口与接收窗口取小"),
            ("超时", "ssthresh = cwnd/2；cwnd=1 MSS", "回到慢开始"),
            ("快重传", "收到 3 个重复 ACK 立即重传", "ssthresh=cwnd/2；cwnd=ssthresh；快恢复后拥塞避免（本课程教材）"),
            ("慢开始", "每 RTT 翻倍，直到 ssthresh", "每个 ACK +1 MSS"),
            ("拥塞避免", "每 RTT +1 MSS", "达到 ssthresh 后线性增长")
        ]
    },
    {
        "title": "应用层", "icon": "05", "items": [
            ("DNS", "UDP 53；递归/迭代；缓存", "本地域名服务器是递归入口"),
            ("HTTP", "TCP 80；非持续 2RTT；持续 1RTT", "请求行/状态行/首部"),
            ("FTP", "控制 TCP 21（持久），数据 20/临时（非持久）", "登录走控制连接"),
            ("SMTP", "TCP 25；用户→服务器、服务器→服务器", "原始只传 7bit ASCII；二进制需 MIME"),
            ("POP3 / IMAP", "TCP 110 / 143", "从邮件服务器收信"),
            ("DHCP", "UDP 67/68；Discover-Offer-Request-ACK", "动态获取 IP/掩码/网关/DNS"),
            ("C/S 与 P2P", "服务请求/提供；节点对等", "P2P 分发大文件通常更快")
        ]
    }
]

teacher_quotes = [
    ("核心结论", "大题核心集中在 CSMA/CD、子网划分、拥塞控制三个模块；实验掌握子网划分与数据包分析。"),
    ("第一章", "选择题为主；1.6 性能指标是重点。"),
    ("物理层", "奈氏、香农、调制、常用编码、码分复用、信道极限容量。"),
    ("链路层", "3.3 广播信道；三个基本问题；CSMA/CD、设备差异、MAC 三类、碰撞域/广播域、交换机自学习。"),
    ("网络层", "最小/最大地址；子网划分一个大题；IP 分片；4.3 转发；4.6 路由；NAT/NAPT。"),
    ("运输层", "5.6 可靠传输、5.8 拥塞控制（四个细分考点）、5.9 连接管理；TCP/UDP 特性。"),
    ("应用层", "题量大、以选择题为主；各类应用层协议 + 实验。")
]

lectures = [
    {
        "no": 1, "date": "09-15", "chapter": "ch1", "title": "第1章 概述",
        "topics": "网络作用与组成、交换方式、性能指标、体系结构",
        "exam": "第一章选择题；1.6 性能指标"
    },
    {
        "no": 2, "date": "09-22", "chapter": "ch2", "title": "第2章 物理层",
        "topics": "通信模型、编码与调制、奈氏/香农、传输媒体、信道复用",
        "exam": "奈氏、香农、编码、CDMA"
    },
    {
        "no": 3, "date": "09-29", "chapter": "ch3", "title": "第3章 数据链路层（上）",
        "topics": "点对点信道、PPP、CSMA/CD、争用期与退避",
        "exam": "CSMA/CD 大题基础"
    },
    {
        "no": 4, "date": "10-13", "chapter": "ch3", "title": "第3章 数据链路层（下）",
        "topics": "MAC 地址与帧、交换机/VLAN、高速以太网",
        "exam": "MAC 三类、设备差异、以太网类型"
    },
    {
        "no": 5, "date": "10-20", "chapter": "ch4", "title": "第4章 网络层（上）",
        "topics": "网络层服务、IPv4 地址与 CIDR、地址特点",
        "exam": "子网、网络/广播地址"
    },
    {
        "no": 6, "date": "11-03", "chapter": "ch4", "title": "第4章 网络层（中）",
        "topics": "IP 与 MAC、ARP、IP 数据报、分片",
        "exam": "ARP、分片、IP/MAC 变化"
    },
    {
        "no": 7, "date": "11-06", "chapter": "ch4", "title": "第4章 网络层（下）",
        "topics": "ICMP 报文、ping 与 traceroute",
        "exam": "ICMP 类型/差错"
    },
    {
        "no": 8, "date": "11-24", "chapter": "ch5", "title": "第5章 运输层（上）",
        "topics": "端口、UDP、TCP 特点、可靠传输原理、首部",
        "exam": "UDP/TCP、序号/确认"
    },
    {
        "no": 9, "date": "11-27", "chapter": "ch5", "title": "第5章 运输层（连接管理）",
        "topics": "三次握手、四次挥手、有限状态机",
        "exam": "状态、SYN/FIN、seq/ack"
    },
    {
        "no": 10, "date": "12-01", "chapter": "ch5", "title": "第5章 运输层（窗口）",
        "topics": "滑动窗口、超时重传、SACK、流量控制",
        "exam": "窗口计算、RTO、流量控制"
    },
    {
        "no": 11, "date": "12-04", "chapter": "ch5", "title": "第5章 运输层（拥塞）",
        "topics": "慢开始、拥塞避免、快重传、快恢复、AQM",
        "exam": "拥塞控制大题"
    },
    {
        "no": 12, "date": "12-08", "chapter": "ch6", "title": "第6章 应用层（上）",
        "topics": "DNS、FTP/TFTP、TELNET",
        "exam": "应用层协议选择、DNS 查询"
    },
    {
        "no": 13, "date": "12-18", "chapter": "ch6", "title": "第6章 应用层（下）",
        "topics": "DHCP 动态配置",
        "exam": "DHCP 四步、UDP 67/68"
    }
]

courseware = [
    {
        "chapter": "ch1", "title": "沙漏模型与性能指标", "source": "第1章 · 09-15",
        "intro": "课件把 TCP/IP 协议族画成一个沙漏：IP 是窄腰，上面能跑很多应用，下面能接很多网络。",
        "points": [
            ("沙漏模型", "Everything over IP / IP over Everything：IP 层可以支持多种运输层协议，IP 协议也可以在多种网络上运行。"),
            ("协议 vs 服务", "协议是水平方向的对等实体规则；服务是垂直方向的下层为紧邻上层提供的功能。相邻层通过接口交互。"),
            ("性能公式", "发送时延 = L/R，传播时延 = d/v；提高带宽只缩短发送时延，不会让电磁波跑得更快。"),
            ("交换方式", "电路交换先建立通路；报文交换按整个报文存储转发；分组交换把报文切成分组后存储转发。"),
            ("五层体系", "OSI 七层、TCP/IP 四层、教学五层；每层功能明确，第 N 层为第 N+1 层提供服务。")
        ],
        "exam": "选择题常问“哪一层完成什么”“时延/吞吐量怎么算”“协议和服务有什么区别”。"
    },
    {
        "chapter": "ch2", "title": "编码、调制与极限容量", "source": "第2章 · 09-22",
        "intro": "课件明确提醒：奈氏准则和香农公式的意义不同，不能混着用。",
        "points": [
            ("奈氏 vs 香农", "奈氏：W Hz 低通信道最高 2W 码元/秒；香农：C=W log₂(1+S/N) 是信息速率的绝对极限。前者鼓励更优编码，后者提醒噪声下不能无限提速。"),
            ("码元/波特/比特", "码元速率单位 Baud，信息速率 bit/s = Baud × log₂M；QAM-16 每码元 4 bit。"),
            ("四种编码", "NRZ、RZ、曼彻斯特、差分曼彻斯特；曼彻斯特码元中间必跳，差分曼彻斯特看码元起点边界有无跳变。"),
            ("四个特性", "机械（形状尺寸）、电气（电压范围）、功能（电平意义）、过程（事件顺序）。"),
            ("码分复用", "每个站点用正交码片序列；接收方做内积，除以码片长度，正为 1、负为 0。"),
            ("复用/媒体", "FDM、TDM、STDM、WDM、CDMA；双绞线、同轴电缆、光纤；无线多径效应。")
        ],
        "exam": "选择题的主战场：QAM 状态数、码元/比特换算、波形判断编码、SNR 换 dB。"
    },
    {
        "chapter": "ch3", "title": "MAC 地址、帧与交换机", "source": "第3章 · 09-29 / 10-13",
        "intro": "课件把“冲突域”和“广播域”放在交换机/VLAN 一起讲，这是最容易出选择题的一块。",
        "points": [
            ("MAC 地址", "48 位，前 24 位 OUI + 后 24 位扩展标识符；第 1 字节最低位 I/G：0 单站、1 组地址；全 1 广播只能作目的地址。另有 G/L 位区分全球/本地管理。"),
            ("适配器过滤", "收到帧先查目的 MAC：单播、广播、多播属于“发往本站”的帧；混杂方式下才全部接收。"),
            ("以太网 V2 帧", "6B 目的 + 6B 源 + 2B 类型 + 46~1500B 数据 + 4B FCS；最小 64B、最大 1518B；8B 前导码/定界符不在帧内。"),
            ("CSMA/CD", "争用期 2τ；10Mb/s 以太网争用期 51.2μs，最小帧 64B；二进制指数退避 k=min(n,10)，16 次失败丢帧。"),
            ("交换机", "先学源 MAC + 入口端口；目的已知定向转发，未知/广播泛洪；每个端口一个冲突域，默认仍是一个广播域。"),
            ("VLAN", "802.1Q 插入 4B 标记，VLAN ID 12 位；一个 VLAN 是一个广播域；带标记帧最大 1522B。"),
            ("高速以太网", "100BASE-TX/T4/FX；全双工方式不使用 CSMA/CD；千兆半双工用载波延伸，全双工不用。")
        ],
        "exam": "MAC 三类、帧长、交换机自学习、冲突域/广播域、全双工与 CSMA/CD 的关系，都是选择题高频。"
    },
    {
        "chapter": "ch4", "title": "IP/MAC、ARP、分片与 ICMP", "source": "第4章 · 10-20 / 11-03 / 11-06",
        "intro": "课件反复问：数据报中的 IP 地址变不变？帧中的 MAC 地址变不变？这是理解路由器转发的关键。",
        "points": [
            ("IP 与 MAC 变化", "路由器转发时，源/目的 IP 地址保持不变（NAT 才改 IP）；每一跳的源/目的 MAC 地址都会改变。"),
            ("ARP", "同一局域网内广播 ARP 请求，目标主机单播响应；ARP 请求路由器不转发；ARP 高速缓存动态更新。跨网段时主机 ARP 的是默认网关。"),
            ("IP 数据报", "首部最小 20B；总长度含首部；分片时数据长度是 8 的倍数；片偏移 = 数据起点 / 8；MF 看后面还有没有分片。"),
            ("CIDR 与转发", "网络地址 = IP AND 掩码；最长前缀匹配；路由聚合取共同前缀；默认路由 0.0.0.0/0 兜底。"),
            ("ICMP", "ICMP 报文封装在 IP 数据报中，协议号 1；ping 用回送请求/回答（Type 8/0），traceroute 用 TTL 超时（Type 11）。"),
            ("ICMP 差错", "终点不可达 Type 3；源点抑制 Type 4；重定向 Type 5；超时 Type 11。")
        ],
        "exam": "ARP 流程与交换表、IP 分片、NAT 源 IP、ICMP 类型是选择题和大题的常用素材。"
    },
    {
        "chapter": "ch5", "title": "窗口、流量控制与拥塞控制", "source": "第5章 · 11-24 / 11-27 / 12-01 / 12-04",
        "intro": "课件把“快重传 + 快恢复”写成一组：收到 3 个重复 ACK 时，ssthresh=cwnd/2，cwnd=ssthresh，然后进入拥塞避免。",
        "points": [
            ("TCP 窗口", "发送窗口 = min(拥塞窗口 cwnd, 接收窗口 rwnd)；窗口以字节为单位，MSS 是数据部分最大长度。"),
            ("可靠传输", "序号、累计确认、超时重传；SYN 和 FIN 各占 1 个序号；确认号 = 期望收到的下一个字节序号。"),
            ("流量控制", "接收方通过 rwnd 限制发送方；接收缓存只进不出会逐步压缩窗口；零窗口探测定时发送。"),
            ("慢开始", "cwnd 从 1 MSS 开始，每收到一个新确认 +1 MSS，通常每 RTT 翻倍；到 ssthresh 后转拥塞避免。"),
            ("拥塞避免", "每 RTT 只 +1 MSS；超时：ssthresh=cwnd/2，cwnd=1，重新慢开始。"),
            ("快重传/快恢复", "收到 3 个重复 ACK 立即重传；ssthresh=cwnd/2，cwnd=ssthresh，之后拥塞避免。注意和“超时”处理不同。"),
            ("连接管理", "三次握手：SYN → SYN+ACK → ACK；四次挥手：FIN → ACK → FIN → ACK；主动关闭方最后进 TIME_WAIT，等 2MSL。")
        ],
        "exam": "拥塞窗口按 RTT 列表计算、两次挥手/四次挥手状态、序号与确认号，是大题和选择题的核心。"
    },
    {
        "chapter": "ch6", "title": "DNS、FTP、DHCP 与协议缺口", "source": "第6章 · 12-08 / 12-18",
        "intro": "两份课件实际讲到 DNS、FTP/TFTP、Telnet 和 DHCP；WWW/电子邮件只在大纲出现，网站用作业真题补齐。",
        "points": [
            ("DNS", "层次化域名空间；本地域名服务器、根、顶级、权威域名服务器；递归查询/迭代查询；高速缓存减少查询次数。"),
            ("FTP / TFTP", "FTP 控制连接（TCP 21，持久）+ 数据连接（20/临时，非持久）；TFTP 用 UDP 69，512B 数据块，类似停止等待。"),
            ("Telnet / SNMP", "Telnet 用 TCP 23 和 NVT 格式；SNMP 用 UDP 161/162（了解）。"),
            ("WWW / HTTP", "URL 定位资源；HTTP 非持续连接约 2RTT、持续连接约 1RTT；请求行/状态行/首部。"),
            ("电子邮件", "SMTP 25 负责发送和服务器之间；POP3 110 / IMAP 143 收信；MIME 处理二进制附件。"),
            ("DHCP", "Discover → Offer → Request → ACK；UDP 67/68；客户端广播发现，服务器分配 IP/掩码/网关/DNS。")
        ],
        "exam": "协议与端口、DNS 查询方式、HTTP 连接时间、电子邮件三阶段、DHCP 四步是应用层选择题的常客。"
    }
]

courseware_gaps = [
    {
        "title": "第4章：路由与 NAT 没有出现在课件里",
        "text": "10-20 讲到 IP 地址特点，11-03 讲 ARP 与 IP 数据报，11-06 讲 ICMP；这 3 份课件没有展开 4.6 路由选择协议和 4.8 NAT/NAPT。网站按老师重点、思维导图和真题补齐了这两块。"
    },
    {
        "title": "第6章：WWW 与电子邮件缺正文",
        "text": "12-08、12-18 两份课件实际讲到 DNS、FTP/TFTP、Telnet、DHCP；WWW/HTTP 与电子邮件只出现在目录中。网站用作业原题和补充真题补了这部分。"
    },
    {
        "title": "第3章：信道利用率未展开",
        "text": "3.3.4 以太网信道利用率在课件大纲中出现，但正文没有公式讲解；网站速查表里补了 Lmin=2τR、争用期与退避算法。"
    }
]

data = {
    "meta": {
        "title": "计算机网络 · 期末复习站",
        "subtitle": "老师划重点 × 作业原题 × 5 道大题",
        "exam": {"mc": 25, "big": 5, "minutes": 150},
        "note": "25 道选择题全部取自你提供的作业文档；5 道大题中 3 道为作业原题，2 道为近年 408 真题原题（作业未收录），已在卡片上单独标注。"
    },
    "chapters": chapters,
    "mc": mc,
    "bigs": bigs,
    "mindmaps": mindmaps,
    "labs": labs,
    "cheats": cheats,
    "teacher_quotes": teacher_quotes,
    "lectures": lectures,
    "courseware": courseware,
    "courseware_gaps": courseware_gaps
}

OUT = ROOT / "data.js"
OUT.write_text("window.REVIEW_DATA = " + json.dumps(data, ensure_ascii=False, indent=2) + ";\n", encoding="utf-8")
(ROOT / "data.json").write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"wrote {OUT} ({OUT.stat().st_size} bytes), {len(mc)} MC, {len(bigs)} bigs")
