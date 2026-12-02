# 规则来源核对

每个文件固定到构建时的上游提交。SHA-256 对原始字节计算，可自行下载复核。新增与独有数量按完全相同的规范化规则统计，不代表新增域名覆盖范围。

## AWAvenue 秋风广告规则（Clash Classical）

- 项目：https://github.com/TG-Twilight/AWAvenue-Ads-Rule
- 实际下载：https://raw.githubusercontent.com/TG-Twilight/AWAvenue-Ads-Rule/b70d71b65b83e0c152641bb6bb4dcf5375e286b7/Filters/AWAvenue-Ads-Rule-Clash-Classical.yaml
- 原始快照：[sources/awa-clash.txt](sources/awa-clash.txt)
- 上游提交：`b70d71b65b83e0c152641bb6bb4dcf5375e286b7`
- SHA-256：`eadaa338c709ccc89ede120e36fd330a4f8cc9f4e1ac3f3a4dd981159fdbff52`
- Git Blob SHA-1：`06a2bba2627b7f997e7c6cebe15ef8fd0f3edc3a`
- 解析结果：拦截 997 条，放行 0 条。
- clash：按来源顺序新增 997 条；与之前来源重复 0 条；最终保留 996 条；该来源独有 984 条。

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
- adguard：按来源顺序新增 981 条；与之前来源重复 0 条；最终保留 980 条；该来源独有 5 条。

独有规则示例：

```text
*-ad.sm.cn*
*-ad.video.yximgs.com*
*-ad.wtzw.com*
*-be-pack-sign.pglstatp-toutiao.com*
||proxy.advp.apple.com^
```


## 217heidai AdBlock DNS Filters

- 项目：https://github.com/217heidai/adblockfilters
- 实际下载：https://raw.githubusercontent.com/217heidai/adblockfilters/d33ace72b065141ce805d4f52dc9604800c1edca/adblockdns.txt
- 原始快照：[sources/heidai-dns.txt](sources/heidai-dns.txt)
- 上游提交：`d33ace72b065141ce805d4f52dc9604800c1edca`
- SHA-256：`cc4e16027d6bea97a37b5e15176770ddca01d5b4120ec2e113a7170cf37b523d`
- Git Blob SHA-1：`7ac9a8afffaed1a8870341a6be9c26e33f932257`
- 解析结果：拦截 258437 条，放行 199 条。
- clash：按来源顺序新增 258428 条；与之前来源重复 9 条；最终保留 258403 条；该来源独有 257774 条。

独有规则示例：

```text
DOMAIN-SUFFIX,0--d.com
DOMAIN-SUFFIX,0-0.fr
DOMAIN-SUFFIX,0-02.net
DOMAIN-SUFFIX,0-btc.com
DOMAIN-SUFFIX,0-energy.com
DOMAIN-SUFFIX,0-tox.com
DOMAIN-SUFFIX,0.avmarket.rs
DOMAIN-SUFFIX,0.myikas.com
DOMAIN-SUFFIX,0.net.easyjet.com
DOMAIN-SUFFIX,0.nextyourcontent.com
```

- adguard：按来源顺序新增 257825 条；与之前来源重复 612 条；最终保留 258404 条；该来源独有 257759 条。

独有规则示例：

```text
||0--d.com^
||0-0.fr^
||0-02.net^
||0-btc.com^
||0-energy.com^
||0-tox.com^
||0.avmarket.rs^
||0.myikas.com^
||0.net.easyjet.com^
||0.nextyourcontent.com^
```


## abclq Home DNS Adblock（精确规则 + 上游全量）

- 项目：https://github.com/abclq/home-dns-adblock
- 实际下载：https://raw.githubusercontent.com/abclq/home-dns-adblock/cc42b4638aeb72be18f9f84eee48327dd12d2c03/dist/adguard-dns-full.txt
- 原始快照：[sources/home-dns.txt](sources/home-dns.txt)
- 上游提交：`cc42b4638aeb72be18f9f84eee48327dd12d2c03`
- SHA-256：`2de281f86a2c977dec3169d59ae2c2764311f184426038d10a4941d0b0d823f3`
- Git Blob SHA-1：`98bde2862bf79d75b69e3a52b302b923940f9363`
- 解析结果：拦截 1019 条，放行 0 条。
- clash：按来源顺序新增 387 条；与之前来源重复 632 条；最终保留 1019 条；该来源独有 387 条。

独有规则示例：

```text
DOMAIN-SUFFIX,a0.app.xiaomi.com
DOMAIN-SUFFIX,aaid.umeng.com
DOMAIN-SUFFIX,activity-ag.awemeughun.com
DOMAIN-SUFFIX,ad.doubleclick.net
DOMAIN-SUFFIX,ad.hpplay.cn
DOMAIN-SUFFIX,ad.player.baidu.com
DOMAIN-SUFFIX,ad.shenshiads.com
DOMAIN-SUFFIX,adc.hpplay.cn
DOMAIN-SUFFIX,adcdn.hpplay.cn
DOMAIN-SUFFIX,adclick.g.doubleclick.net
```

- adguard：按来源顺序新增 26 条；与之前来源重复 993 条；最终保留 1019 条；该来源独有 26 条。

独有规则示例：

```text
||activity-ag.awemeughun.com^
||aeventlog.beacon.qq.com^
||api.iegadp.qq.com^
||comfylink.com^
||dig.bdurl.net^
||dns.alidns.com^
||doh.pub^
||jomoxc.com^
||l2-toutiao-quic-ipv6-ml.gslb.ksyuncdn.com^
||log5-applog-lf.fqnovel.com^
```


