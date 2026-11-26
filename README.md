# Home-Adblock-Rules

> **自用声明与免责说明**
>
> 本项目为个人维护、供家庭网络使用的去广告规则，按现状提供，不承诺持续维护、拦截效果或兼容所有软件。规则可能漏拦、误拦或影响正常服务，请自行判断、备份配置并承担使用风险。维护者在适用法律允许的范围内不对使用本项目造成的损失负责。
>
> 本项目不是上游官方订阅，合并规则的来源、版权及许可归原作者所有，使用和再分发须遵守对应许可。

面向家庭网络，重点维护红果、抖音、番茄小说等常用 App 场景。以秋风和 Home DNS 为基础，结合明确依据筛选补充规则，保留来源、白名单和版本记录，输出 Mihomo 与 AdGuard DNS 格式。**按内核选择订阅，同一内核不区分设备型号。**

当前调整仍在本地：线上地址继续提供此前的全量合集，尚未切换为下述精选策略。真实 App 效果待验证；自动内核测试只证明规则匹配，不保证广告消失或所有业务正常。

## 订阅地址

| 内核 / 过滤引擎 | 内容 | 地址 |
| --- | --- | --- |
| Mihomo / Clash Meta | 单订阅候选，Classical YAML，已处理白名单 | https://raw.githubusercontent.com/MaoLikeQvQ/Home-Adblock-Rules/candidate/clash.yaml |
| AdGuard Home / AdGuard DNS 过滤引擎 | DNS 过滤规则，已含放行例外 | https://raw.githubusercontent.com/MaoLikeQvQ/Home-Adblock-Rules/dist/adguard.txt |

**Mihomo / Clash Meta：**只添加一个提供者，选择 `behavior: classical`、`format: yaml`，使用 `RULE-SET,home-adblock,REJECT`。参考 [候选配置片段](https://raw.githubusercontent.com/MaoLikeQvQ/Home-Adblock-Rules/candidate/mihomo.pinned.yaml)，放在广泛匹配规则和 `MATCH` 前面。白名单已在构建时处理，无需另配白名单订阅；放行流量继续走原有分流。

**AdGuard：**将 `adguard.txt` 地址添加到自定义 DNS 封锁清单，只需这一条订阅。

这些是规则订阅，不含代理节点。未验证其他内核的兼容性。Mihomo 单订阅新版目前在 `candidate` 待审核；`dist` 尚未迁移，已有稳定版仍需原配套白名单，不能只删除旧配置中的白名单提供者。每 8 小时自动构建候选，审核后再更新稳定版，构建状态见 [GitHub Actions](https://github.com/MaoLikeQvQ/Home-Adblock-Rules/actions/workflows/update.yml)。

## 规则来源

- [AWAvenue 秋风](https://github.com/TG-Twilight/AWAvenue-Ads-Rule)：Clash Classical 与 AdGuard DNS 原生文件。[官网订阅页](https://awavenue.top/Sub.html?tool=clashClassical) 属于同一来源。
- [217heidai/adblockfilters](https://github.com/217heidai/adblockfilters)：`dist` 分支的 `adblockdns.txt`，作为补充候选来源；拦截条目经审核清单选入，原生放行例外保留。
- [abclq/home-dns-adblock](https://github.com/abclq/home-dns-adblock)：`main` 分支的 `dist/adguard-dns-full.txt`。

构建固定上游版本、保留放行例外、按原有匹配范围合并去重，并保存来源快照及哈希。完整配置见 `config/sources.json`。

默认结果不追求收录数量：秋风与 Home DNS 提供基础覆盖；217heidai 的补充拦截必须在 `config/reviewed-rules.json` 中记录适用 App、原因、依据和审核日期。当前清单为空，没有预先批准的补充条目。缩小范围可能减少通用广告与追踪拦截，不宣称效果等同全量版。

项目与上游的差异通过同一组固定域名、相同内核的对比记录，不以来源数量或条数证明更有效。真实登录、播放、直播和广告场景仍需单独验证。

## 项目维护

[维护说明](docs/maintenance.md) · [开发说明](docs/development.md) · [保护策略](docs/protection.md)

源码采用 [MIT](LICENSE)；合并规则按 GPL-3.0-only 发布，并保留 Home DNS 的 MIT 版权声明。详见 [NOTICE.md](NOTICE.md) 和 `licenses/`。
