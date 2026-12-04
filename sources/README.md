# Home-Adblock-Rules

面向家庭网络的广告过滤规则，重点覆盖红果、抖音、番茄小说等国内 App。按过滤内核选择订阅，同一内核可以在手机、电脑或路由器上使用。

## 免责声明

> 本项目供个人及家庭使用，规则按现状提供。维护者不保证持续更新、过滤效果或软件兼容性。广告与正片共用同一域名、广告已经缓存，或流量绕过过滤时，拦截效果会受限。规则可能漏拦或误拦，影响登录、图片加载、播放等功能。使用前请备份配置，发现异常时可先停用规则并对照确认。
>
> 在适用法律允许的范围内，维护者不对因使用或无法使用本项目所产生的损失承担责任。使用、修改或再分发时，请遵守各上游适用的许可条款。

## 订阅

| 内核  | 地址 |
| --- | --- |
| Mihomo / Clash Meta | <https://raw.githubusercontent.com/MaoLikeQvQ/Home-Adblock-Rules/candidate/clash.yaml> |
| AdGuard Home  | <https://raw.githubusercontent.com/MaoLikeQvQ/Home-Adblock-Rules/dist/adguard.txt> |

### Mihomo / Clash Meta

将 [配置片段](https://raw.githubusercontent.com/MaoLikeQvQ/Home-Adblock-Rules/candidate/mihomo.pinned.yaml) 合并到已有 Mihomo 配置。自行配置时，将订阅添加为 `behavior: classical`、`format: yaml` 的规则提供者，并将 `RULE-SET,home-adblock,REJECT` 放在宽泛分流规则和 `MATCH` 之前。

候选规则已经处理放行例外，只需添加一个规则提供者。放行流量继续按现有配置分流。使用旧版双提供者配置时，请保留原配套白名单，直到切换到新版配置片段。

### AdGuard Home

打开「过滤器 → DNS 封锁清单」，将订阅地址添加为自定义列表。拦截和放行例外在同一个文件中。

## 规则来源与许可

| 上游 | 当前源码配置 | 许可原文 |
| --- | --- | --- |
| [AWAvenue 秋风](https://github.com/TG-Twilight/AWAvenue-Ads-Rule) | 分别读取 Mihomo 和 AdGuard 原生规则，提供基础覆盖 | [GPLv3](licenses/AWAvenue-LICENSE) |
| [Home DNS Adblock](https://github.com/abclq/home-dns-adblock) | 读取 `dist/adguard-dns.txt` 精选，按原有后缀范围匹配 | [MIT，Copyright (c) 2026 abclq](licenses/home-dns-adblock-LICENSE) |
| [HaGeZi PRO mini](https://github.com/hagezi/dns-blocklists) | 补充来源，拦截条目逐条审核后收录 | [GPLv3](licenses/HaGeZi-LICENSE) |
| [OISD small](https://oisd.nl/) | 通过 Basic 地址读取 small 列表，拦截条目逐条审核后收录 | [GPLv3](licenses/OISD-LICENSE) |

构建脚本采用 MIT 许可，合并规则按 GPL-3.0-only 发布，并保留上游版权、署名及原有许可声明。第三方贡献按各自许可使用和再分发。源码许可见 [LICENSE](LICENSE)。

本项目维护订阅的合并、去重和格式转换。各版本的实际收录范围以发布产物为准，随版的 `SOURCES.md` 记录实际来源与快照。`sources/` 保存上游原文和许可。
