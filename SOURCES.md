# 规则来源核对

GitHub 来源固定到上游提交；其他来源保存本次原文快照与 SHA-256，不代表可变地址始终提供相同内容。新增与独有数量按完全相同的规范化规则统计，不代表新增域名覆盖范围。

Mihomo 移除 58 条被已有后缀覆盖的冗余规则；原文归属保存在 rules.jsonl.gz，覆盖关系见 decisions.json。

## AWAvenue 秋风广告规则（Clash Classical）

- 项目：https://github.com/TG-Twilight/AWAvenue-Ads-Rule
- 实际下载：https://raw.githubusercontent.com/TG-Twilight/AWAvenue-Ads-Rule/affa8a51bdbddd5e5a33083bc50e4425461ff851/Filters/AWAvenue-Ads-Rule-Clash-Classical.yaml
- 原始快照：[sources/awa-clash.txt](sources/awa-clash.txt)
- 上游提交：`affa8a51bdbddd5e5a33083bc50e4425461ff851`
- SHA-256：`66457bc49f12aaa87d2c4229a4fcc1aa9d8202f1418905cb26cf3c1db35fd818`
- Git Blob SHA-1：`94c2935ebe54c12fc39903fcc29713ecd34c6d85`
- 解析结果：拦截 1013 条，放行 0 条。
- 收录策略：all；选入 1013 条，未收录 0 条；原生放行例外全部保留。
- clash：按来源顺序新增 1013 条；与之前来源重复 0 条；最终保留 956 条；该来源独有 955 条。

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
- 实际下载：https://raw.githubusercontent.com/TG-Twilight/AWAvenue-Ads-Rule/affa8a51bdbddd5e5a33083bc50e4425461ff851/AWAvenue-Ads-Rule.txt
- 原始快照：[sources/awa-dns.txt](sources/awa-dns.txt)
- 上游提交：`affa8a51bdbddd5e5a33083bc50e4425461ff851`
- SHA-256：`71d54c48fa247c54bf187ff1ed3c947194aac01d9bef22888d33eeb5459ebacc`
- Git Blob SHA-1：`820f3f2f9484901d490eb7ba136d660f68f9adfa`
- 解析结果：拦截 995 条，放行 0 条。
- 收录策略：all；选入 995 条，未收录 0 条；原生放行例外全部保留。
- adguard：按来源顺序新增 995 条；与之前来源重复 0 条；最终保留 994 条；该来源独有 978 条。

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
- 实际下载：https://raw.githubusercontent.com/abclq/home-dns-adblock/cae6c86923490a02e4b1c2593b61b856d9b4b3ce/dist/adguard-dns.txt
- 原始快照：[sources/home-dns.txt](sources/home-dns.txt)
- 上游提交：`cae6c86923490a02e4b1c2593b61b856d9b4b3ce`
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
- 实际下载：https://raw.githubusercontent.com/hagezi/dns-blocklists/4609d089e0f1cededfbc2ed13cb20ff4a851774d/adblock/pro.mini.txt
- 原始快照：[sources/hagezi-dns.txt](sources/hagezi-dns.txt)
- 上游提交：`4609d089e0f1cededfbc2ed13cb20ff4a851774d`
- SHA-256：`3b368aee2b325de4254de822d8f3c8553783ad6cc226a3b0142fe1fd5f62cb2c`
- Git Blob SHA-1：`a3fa9ae170143f41585035388600c0fb8a9414fc`
- 解析结果：拦截 124110 条，放行 0 条。
- 收录策略：reviewed；选入 0 条，未收录 124110 条；原生放行例外全部保留。
- clash：按来源顺序新增 0 条；与之前来源重复 0 条；最终保留 0 条；该来源独有 0 条。
- adguard：按来源顺序新增 0 条；与之前来源重复 0 条；最终保留 0 条；该来源独有 0 条。

## OISD small（Basic 地址）

- 项目：https://oisd.nl
- 实际下载：https://abp.oisd.nl/basic/
- 原始快照：[sources/oisd-dns.txt](sources/oisd-dns.txt)
- 上游提交：`未固定：离线输入或非 GitHub 来源`
- SHA-256：`d89662d7b2fe0b5dd2c1f9780e819a76a61ff81a8ae18edcf9a344a32c6b3559`
- Git Blob SHA-1：`1cd4643e9427711b9704da91689443df13a60051`
- 解析结果：拦截 70086 条，放行 0 条。
- 收录策略：reviewed；选入 0 条，未收录 70086 条；原生放行例外全部保留。
- clash：按来源顺序新增 0 条；与之前来源重复 0 条；最终保留 0 条；该来源独有 0 条。
- adguard：按来源顺序新增 0 条；与之前来源重复 0 条；最终保留 0 条；该来源独有 0 条。

