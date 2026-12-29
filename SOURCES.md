# 规则来源核对

GitHub 来源固定到上游提交；其他来源保存本次原文快照与 SHA-256，不代表可变地址始终提供相同内容。新增与独有数量按完全相同的规范化规则统计，不代表新增域名覆盖范围。

Mihomo 移除 58 条被已有后缀覆盖的冗余规则；原文归属保存在 rules.jsonl.gz，覆盖关系见 decisions.json。

## AWAvenue 秋风广告规则（Clash Classical）

- 项目：https://github.com/TG-Twilight/AWAvenue-Ads-Rule
- 实际下载：https://raw.githubusercontent.com/TG-Twilight/AWAvenue-Ads-Rule/cc846df896d0760d5a4fa47579f6166cf03a3076/Filters/AWAvenue-Ads-Rule-Clash-Classical.yaml
- 原始快照：[sources/awa-clash.txt](sources/awa-clash.txt)
- 上游提交：`cc846df896d0760d5a4fa47579f6166cf03a3076`
- SHA-256：`f8e30d5a388cf529a2cfe411486688b16e8705b3042013e1804625eb2135a0cf`
- Git Blob SHA-1：`76205f99afa44227fbb30aea82ce5e858208a122`
- 解析结果：拦截 1031 条，放行 0 条。
- 收录策略：all；选入 1031 条，未收录 0 条；原生放行例外全部保留。
- clash：按来源顺序新增 1031 条；与之前来源重复 0 条；最终保留 974 条；该来源独有 973 条。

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
- 实际下载：https://raw.githubusercontent.com/TG-Twilight/AWAvenue-Ads-Rule/cc846df896d0760d5a4fa47579f6166cf03a3076/AWAvenue-Ads-Rule.txt
- 原始快照：[sources/awa-dns.txt](sources/awa-dns.txt)
- 上游提交：`cc846df896d0760d5a4fa47579f6166cf03a3076`
- SHA-256：`1dcdc6138bf7705f76f62767030780ed7e6ebfc2627f0b8c6f284ff90d17df41`
- Git Blob SHA-1：`1289321c50299c659bfb0e6cf864d45d224ab353`
- 解析结果：拦截 1013 条，放行 0 条。
- 收录策略：all；选入 1013 条，未收录 0 条；原生放行例外全部保留。
- adguard：按来源顺序新增 1013 条；与之前来源重复 0 条；最终保留 1012 条；该来源独有 996 条。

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
- 实际下载：https://raw.githubusercontent.com/abclq/home-dns-adblock/f5eb065ae763fc86e40e8410dccb8db088b07b47/dist/adguard-dns.txt
- 原始快照：[sources/home-dns.txt](sources/home-dns.txt)
- 上游提交：`f5eb065ae763fc86e40e8410dccb8db088b07b47`
- SHA-256：`8e81e96548a64fda891fd24061ebdf8595629a158e5a55dacb4700c4fc225a21`
- Git Blob SHA-1：`2097672073d3ab067f51862fb6bf6b09294a2244`
- 解析结果：拦截 75 条，放行 0 条。
- 收录策略：all；选入 75 条，未收录 0 条；原生放行例外全部保留。
- clash：按来源顺序新增 74 条；与之前来源重复 1 条；最终保留 73 条；该来源独有 72 条。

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
- 实际下载：https://raw.githubusercontent.com/hagezi/dns-blocklists/c80e2fac15f442e0f00a69a5eb7b41187561d7f3/adblock/pro.mini.txt
- 原始快照：[sources/hagezi-dns.txt](sources/hagezi-dns.txt)
- 上游提交：`c80e2fac15f442e0f00a69a5eb7b41187561d7f3`
- SHA-256：`08ae2c65dea573cabf3de0dd8c3875931f41b2a775c536035a346ef293e9ad8d`
- Git Blob SHA-1：`7de8e7aef4d9dd1180bcfff827712eaeca6efd62`
- 解析结果：拦截 122277 条，放行 0 条。
- 收录策略：reviewed；选入 0 条，未收录 122277 条；原生放行例外全部保留。
- clash：按来源顺序新增 0 条；与之前来源重复 0 条；最终保留 0 条；该来源独有 0 条。
- adguard：按来源顺序新增 0 条；与之前来源重复 0 条；最终保留 0 条；该来源独有 0 条。

## OISD small（Basic 地址）

- 项目：https://oisd.nl
- 实际下载：https://abp.oisd.nl/basic/
- 原始快照：[sources/oisd-dns.txt](sources/oisd-dns.txt)
- 上游提交：`未固定：离线输入或非 GitHub 来源`
- SHA-256：`f5efb2374c79fe0ae0a79347a543b987f5e02ce9434dc4e3946234dc3ee5fbdd`
- Git Blob SHA-1：`4e565b5c40ced98c381dd6cdfd415a1e1af729d0`
- 解析结果：拦截 70895 条，放行 0 条。
- 收录策略：reviewed；选入 0 条，未收录 70895 条；原生放行例外全部保留。
- clash：按来源顺序新增 0 条；与之前来源重复 0 条；最终保留 0 条；该来源独有 0 条。
- adguard：按来源顺序新增 0 条；与之前来源重复 0 条；最终保留 0 条；该来源独有 0 条。

