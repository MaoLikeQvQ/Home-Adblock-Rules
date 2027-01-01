# 规则来源核对

GitHub 来源固定到上游提交；其他来源保存本次原文快照与 SHA-256，不代表可变地址始终提供相同内容。新增与独有数量按完全相同的规范化规则统计，不代表新增域名覆盖范围。

Mihomo 移除 58 条被已有后缀覆盖的冗余规则；原文归属保存在 rules.jsonl.gz，覆盖关系见 decisions.json。

## AWAvenue 秋风广告规则（Clash Classical）

- 项目：https://github.com/TG-Twilight/AWAvenue-Ads-Rule
- 实际下载：https://raw.githubusercontent.com/TG-Twilight/AWAvenue-Ads-Rule/0fa882e1479d6482d3311d8913de878e018585f0/Filters/AWAvenue-Ads-Rule-Clash-Classical.yaml
- 原始快照：[sources/awa-clash.txt](sources/awa-clash.txt)
- 上游提交：`0fa882e1479d6482d3311d8913de878e018585f0`
- SHA-256：`126a8ebed8469d5a435fd1ee5081880802a0e528bbcfb9bbd2eef530c1261991`
- Git Blob SHA-1：`9f473933d89865bd831dba5a59af3b5ba25fdc61`
- 解析结果：拦截 1042 条，放行 0 条。
- 收录策略：all；选入 1042 条，未收录 0 条；原生放行例外全部保留。
- clash：按来源顺序新增 1042 条；与之前来源重复 0 条；最终保留 985 条；该来源独有 984 条。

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
- 实际下载：https://raw.githubusercontent.com/TG-Twilight/AWAvenue-Ads-Rule/0fa882e1479d6482d3311d8913de878e018585f0/AWAvenue-Ads-Rule.txt
- 原始快照：[sources/awa-dns.txt](sources/awa-dns.txt)
- 上游提交：`0fa882e1479d6482d3311d8913de878e018585f0`
- SHA-256：`bc1fc66f9eedd31f008726b245994ea6d93257eb73788742c8839622baee399a`
- Git Blob SHA-1：`5037e6a38789e856e7f31a68e129ae18696ac54b`
- 解析结果：拦截 1024 条，放行 0 条。
- 收录策略：all；选入 1024 条，未收录 0 条；原生放行例外全部保留。
- adguard：按来源顺序新增 1024 条；与之前来源重复 0 条；最终保留 1023 条；该来源独有 1007 条。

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
- 实际下载：https://raw.githubusercontent.com/abclq/home-dns-adblock/e7b0d7ae1f21dad1fc0df39e34497294a8910fc9/dist/adguard-dns.txt
- 原始快照：[sources/home-dns.txt](sources/home-dns.txt)
- 上游提交：`e7b0d7ae1f21dad1fc0df39e34497294a8910fc9`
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
- 实际下载：https://raw.githubusercontent.com/hagezi/dns-blocklists/3e2fd9ed3dc031b3ab4e91beae4a8d26010bc97b/adblock/pro.mini.txt
- 原始快照：[sources/hagezi-dns.txt](sources/hagezi-dns.txt)
- 上游提交：`3e2fd9ed3dc031b3ab4e91beae4a8d26010bc97b`
- SHA-256：`7eb45b29e826d4de9122c6e3c4f465e297d480a1400e4ddb2a4bca2463d7c559`
- Git Blob SHA-1：`8eb9d92467e38667d2e3bf89545c3b7e7c1c3666`
- 解析结果：拦截 123470 条，放行 0 条。
- 收录策略：reviewed；选入 0 条，未收录 123470 条；原生放行例外全部保留。
- clash：按来源顺序新增 0 条；与之前来源重复 0 条；最终保留 0 条；该来源独有 0 条。
- adguard：按来源顺序新增 0 条；与之前来源重复 0 条；最终保留 0 条；该来源独有 0 条。

## OISD small（Basic 地址）

- 项目：https://oisd.nl
- 实际下载：https://abp.oisd.nl/basic/
- 原始快照：[sources/oisd-dns.txt](sources/oisd-dns.txt)
- 上游提交：`未固定：离线输入或非 GitHub 来源`
- SHA-256：`6263573ba1cf286d83aeab93672d32f945611c3e544c6cb335c8e68a21bc9d29`
- Git Blob SHA-1：`f26abf99bdf1c48ee3642393c9df08613f2011ee`
- 解析结果：拦截 70773 条，放行 0 条。
- 收录策略：reviewed；选入 0 条，未收录 70773 条；原生放行例外全部保留。
- clash：按来源顺序新增 0 条；与之前来源重复 0 条；最终保留 0 条；该来源独有 0 条。
- adguard：按来源顺序新增 0 条；与之前来源重复 0 条；最终保留 0 条；该来源独有 0 条。

