# 规则来源核对

GitHub 来源固定到上游提交；其他来源保存本次原文快照与 SHA-256，不代表可变地址始终提供相同内容。新增与独有数量按完全相同的规范化规则统计，不代表新增域名覆盖范围。

Mihomo 移除 50 条被已有后缀覆盖的冗余规则；原文归属保存在 rules.jsonl.gz，覆盖关系见 decisions.json。

## AWAvenue 秋风广告规则（Clash Classical）

- 项目：https://github.com/TG-Twilight/AWAvenue-Ads-Rule
- 实际下载：https://raw.githubusercontent.com/TG-Twilight/AWAvenue-Ads-Rule/b70d71b65b83e0c152641bb6bb4dcf5375e286b7/Filters/AWAvenue-Ads-Rule-Clash-Classical.yaml
- 原始快照：[sources/awa-clash.txt](sources/awa-clash.txt)
- 上游提交：`b70d71b65b83e0c152641bb6bb4dcf5375e286b7`
- SHA-256：`eadaa338c709ccc89ede120e36fd330a4f8cc9f4e1ac3f3a4dd981159fdbff52`
- Git Blob SHA-1：`06a2bba2627b7f997e7c6cebe15ef8fd0f3edc3a`
- 解析结果：拦截 997 条，放行 0 条。
- 收录策略：all；选入 997 条，未收录 0 条；原生放行例外全部保留。
- clash：按来源顺序新增 997 条；与之前来源重复 0 条；最终保留 948 条；该来源独有 948 条。

独有规则示例：

```text
DOMAIN,1500020991.vodplayer.wxamedia.com
DOMAIN,1500022744.vodplayer.wxamedia.com
DOMAIN,1500026601.vodplayer.wxamedia.com
DOMAIN,8le8le.com
DOMAIN,8rn1y79f02-1.algolianet.com
DOMAIN,a0.app.xiaomi.com
DOMAIN,aaid.umeng.com
DOMAIN,abtest-ch.snssdk.com
DOMAIN,ad-api.4pyun.com
DOMAIN,ad-cdn.qingting.fm
```


## AWAvenue 秋风广告规则（AdGuard DNS）

- 项目：https://github.com/TG-Twilight/AWAvenue-Ads-Rule
- 实际下载：https://raw.githubusercontent.com/TG-Twilight/AWAvenue-Ads-Rule/b70d71b65b83e0c152641bb6bb4dcf5375e286b7/AWAvenue-Ads-Rule.txt
- 原始快照：[sources/awa-dns.txt](sources/awa-dns.txt)
- 上游提交：`b70d71b65b83e0c152641bb6bb4dcf5375e286b7`
- SHA-256：`a49cc55c3f4e446b0cbb486914c231317261b93be3d8f1b38bb45d3a85f3ee5c`
- Git Blob SHA-1：`b1bcc77e0c3e3e718e68558abdce383a941229a9`
- 解析结果：拦截 981 条，放行 0 条。
- 收录策略：all；选入 981 条，未收录 0 条；原生放行例外全部保留。
- adguard：按来源顺序新增 981 条；与之前来源重复 0 条；最终保留 980 条；该来源独有 964 条。

独有规则示例：

```text
*-ad.sm.cn*
*-ad.video.yximgs.com*
*-ad.wtzw.com*
*-be-pack-sign.pglstatp-toutiao.com*
||1500020991.vodplayer.wxamedia.com^
||1500022744.vodplayer.wxamedia.com^
||1500026601.vodplayer.wxamedia.com^
||1rtb.com^
||8le8le.com^
||8rn1y79f02-1.algolianet.com^
```


## abclq Home DNS Adblock（自维护精选）

- 项目：https://github.com/abclq/home-dns-adblock
- 实际下载：https://raw.githubusercontent.com/abclq/home-dns-adblock/b98dc5ca9fb38c325dee9f9817d038489783375b/dist/adguard-dns.txt
- 原始快照：[sources/home-dns.txt](sources/home-dns.txt)
- 上游提交：`b98dc5ca9fb38c325dee9f9817d038489783375b`
- SHA-256：`8e81e96548a64fda891fd24061ebdf8595629a158e5a55dacb4700c4fc225a21`
- Git Blob SHA-1：`2097672073d3ab067f51862fb6bf6b09294a2244`
- 解析结果：拦截 75 条，放行 0 条。
- 收录策略：all；选入 75 条，未收录 0 条；原生放行例外全部保留。
- clash：按来源顺序新增 75 条；与之前来源重复 0 条；最终保留 73 条；该来源独有 73 条。

独有规则示例：

```text
DOMAIN-SUFFIX,activity-ag.awemeughun.com
DOMAIN-SUFFIX,ad.toutiao.com
DOMAIN-SUFFIX,ads-vp5.xhscdn.com
DOMAIN-SUFFIX,ads3-normal-hl.zijieapi.com
DOMAIN-SUFFIX,ads3-normal-lf.zijieapi.com
DOMAIN-SUFFIX,ads3-normal-lq.zijieapi.com
DOMAIN-SUFFIX,ads5-normal-hl.zijieapi.com
DOMAIN-SUFFIX,ads5-normal-lf.zijieapi.com
DOMAIN-SUFFIX,ads5-normal-lq.zijieapi.com
DOMAIN-SUFFIX,aeventlog.beacon.qq.com
```

- adguard：按来源顺序新增 59 条；与之前来源重复 16 条；最终保留 75 条；该来源独有 59 条。

独有规则示例：

```text
||activity-ag.awemeughun.com^
||aeventlog.beacon.qq.com^
||api.iegadp.qq.com^
||apm-native.xiaohongshu.com^
||comfylink.com^
||dig.bdurl.net^
||dns.alidns.com^
||doh.pub^
||jomoxc.com^
||l2-toutiao-quic-ipv6-ml.gslb.ksyuncdn.com^
```


## HaGeZi Multi PRO mini

- 项目：https://github.com/hagezi/dns-blocklists
- 实际下载：https://raw.githubusercontent.com/hagezi/dns-blocklists/ca79c6016624f93f7e813b0afa4c3328e8f34664/adblock/pro.mini.txt
- 原始快照：[sources/hagezi-dns.txt](sources/hagezi-dns.txt)
- 上游提交：`ca79c6016624f93f7e813b0afa4c3328e8f34664`
- SHA-256：`8ff2db4b1d373379bfea7e8cbc7db8ac902fb2e12bcdd57e8582151e254c0b8e`
- Git Blob SHA-1：`c35363327649789589c46fe8a4a116eaabb43ad4`
- 解析结果：拦截 122630 条，放行 0 条。
- 收录策略：reviewed；选入 0 条，未收录 122630 条；原生放行例外全部保留。
- clash：按来源顺序新增 0 条；与之前来源重复 0 条；最终保留 0 条；该来源独有 0 条。
- adguard：按来源顺序新增 0 条；与之前来源重复 0 条；最终保留 0 条；该来源独有 0 条。

## OISD small（Basic 地址）

- 项目：https://oisd.nl
- 实际下载：https://abp.oisd.nl/basic/
- 原始快照：[sources/oisd-dns.txt](sources/oisd-dns.txt)
- 上游提交：`未固定：离线输入或非 GitHub 来源`
- SHA-256：`f66daea33c12cec176c8cbf0e70cf726c19b7e1325bf93817b600a937a340a39`
- Git Blob SHA-1：`828346285eb6700d38dfa1d38c723b5987107114`
- 解析结果：拦截 65412 条，放行 0 条。
- 收录策略：reviewed；选入 0 条，未收录 65412 条；原生放行例外全部保留。
- clash：按来源顺序新增 0 条；与之前来源重复 0 条；最终保留 0 条；该来源独有 0 条。
- adguard：按来源顺序新增 0 条；与之前来源重复 0 条；最终保留 0 条；该来源独有 0 条。

