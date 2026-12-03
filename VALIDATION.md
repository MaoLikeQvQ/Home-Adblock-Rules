# 候选验证报告

状态：review-required

设备验收：未完成。实际内核结果见 engines.json。

## 审核项

### broad-6f9a21f78c625926

New pattern, IP or compiled exception rule

- 目标：clash_block
- 规则：`AND,((DOMAIN-KEYWORD,-ad.sm.cn),(NOT,((OR,((DOMAIN-SUFFIX,5471782.fls.doubleclick.net),(DOMAIN-SUFFIX,79423.analytics.edgekey.net),(DOMAIN-SUFFIX,a.sellpoint.net),(DOMAIN-SUFFIX,aax-fe.amazon.co.jp),(DOMAIN-SUFFIX,ac.ebis.ne.jp),(DOMAIN-SUFFIX,acs-m.daraz.com.bd),(DOMAIN-SUFFIX,acs-m.daraz.pk),(DOMAIN-SUFFIX,action.metaffiliation.com),(DOMAIN-SUFFIX,ad.kazakinfo.com),(DOMAIN-SUFFIX,ad.ourgame.com),(DOMAIN-SUFFIX,adblock.adguard.com),(DOMAIN-SUFFIX,admin.dable.io),(DOMAIN-SUFFIX,admin.mailchimp.com),(DOMAIN-SUFFIX,adv.bloop.info),(DOMAIN-SUFFIX,advert.kf5.com),(DOMAIN-SUFFIX,afi-b.com),(DOMAIN-SUFFIX,alllaw.112.2o7.net),(DOMAIN-SUFFIX,analytics.amplitude.com),(DOMAIN-SUFFIX,analytics.cibc.com),(DOMAIN-SUFFIX,anwb.webpower.eu),(DOMAIN-SUFFIX,ap01.records.in.treasuredata.com),(DOMAIN-SUFFIX,api.ads.tvb.com),(DOMAIN-SUFFIX,api.docodoco.jp),(DOMAIN-SUFFIX,api.karte.io),(DOMAIN-SUFFIX,app-advertise.zhihuishu.com),(DOMAIN-SUFFIX,app.adjust.com),(DOMAIN-SUFFIX,app.appsflyer.com),(DOMAIN-SUFFIX,artifactory.appodeal.com),(DOMAIN-SUFFIX,awin1.com),(DOMAIN-SUFFIX,banner.dna.fi),(DOMAIN-SUFFIX,belgium.wolterskluwer.com),(DOMAIN-SUFFIX,c.office.com),(DOMAIN-SUFFIX,captcha.su.baidu.com),(DOMAIN-SUFFIX,catchup.thisisdax.com),(DOMAIN-SUFFIX,cbsi.map.fastly.net),(DOMAIN-SUFFIX,cdn.atmedia.hu),(DOMAIN-SUFFIX,cdn.datatables.net),(DOMAIN-SUFFIX,cdn.duurzaam.greenchoice.nl),(DOMAIN-SUFFIX,cdn.rozetka.com.ua),(DOMAIN-SUFFIX,chaturbate.com),(DOMAIN-SUFFIX,cindyholbrook.lpages.co),(DOMAIN-SUFFIX,citiintl.122.2o7.net),(DOMAIN-SUFFIX,cj.dotomi.com),(DOMAIN-SUFFIX,cl.link-ag.net),(DOMAIN-SUFFIX,classliving.lpages.co),(DOMAIN-SUFFIX,click.appcast.io),(DOMAIN-SUFFIX,click.avs.io),(DOMAIN-SUFFIX,click.cptrack.de),(DOMAIN-SUFFIX,click.simba.taobao.com),(DOMAIN-SUFFIX,click.trafficguard.ai),(DOMAIN-SUFFIX,click.virt.exacttarget.com),(DOMAIN-SUFFIX,clickattr.wayup.com),(DOMAIN-SUFFIX,cm-beacon.nakanohito.jp),(DOMAIN-SUFFIX,cm-widget.nakanohito.jp),(DOMAIN-SUFFIX,cmp.inmobi.com),(DOMAIN-SUFFIX,cmp.osano.com),(DOMAIN-SUFFIX,content.ingbank.pl),(DOMAIN-SUFFIX,content.viralize.tv),(DOMAIN-SUFFIX,crm-cdn.peek-cloppenburg.com),(DOMAIN-SUFFIX,cs.silverpop.com),(DOMAIN-SUFFIX,cutcaptcha.com),(DOMAIN-SUFFIX,daikoku.ebis.ne.jp),(DOMAIN-SUFFIX,data.digital.costco.ca),(DOMAIN-SUFFIX,data.digital.costco.com),(DOMAIN-SUFFIX,data.email.premierleague.com),(DOMAIN-SUFFIX,data.notify.macys.com),(DOMAIN-SUFFIX,data.orders.costco.ca),(DOMAIN-SUFFIX,data.orders.costco.com),(DOMAIN-SUFFIX,data.promo.timhortons.ca),(DOMAIN-SUFFIX,developers.google.com),(DOMAIN-SUFFIX,download.adguard.com),(DOMAIN-SUFFIX,e.customeriomail.com),(DOMAIN-SUFFIX,email.awscloud.com),(DOMAIN-SUFFIX,email.elitedangerous.com),(DOMAIN-SUFFIX,emails.educause.edu),(DOMAIN-SUFFIX,f-gear.ec-optimizer.com),(DOMAIN-SUFFIX,feed.adrelayer.com),(DOMAIN-SUFFIX,forum.notebookreview.com),(DOMAIN-SUFFIX,gate.first-id.fr),(DOMAIN-SUFFIX,get.neofinancial.com),(DOMAIN-SUFFIX,go.adjust.com),(DOMAIN-SUFFIX,go.redirectingat.com),(DOMAIN-SUFFIX,go.scorptec.com.au),(DOMAIN-SUFFIX,goto.target.com),(DOMAIN-SUFFIX,goto.walmart.com),(DOMAIN-SUFFIX,grp07.ias.rakuten.co.jp),(DOMAIN-SUFFIX,gs.statcounter.com),(DOMAIN-SUFFIX,hb.afl.rakuten.co.jp),(DOMAIN-SUFFIX,health.halodoc.com),(DOMAIN-SUFFIX,hidive.com),(DOMAIN-SUFFIX,home.focusatwill.com),(DOMAIN-SUFFIX,href.li),(DOMAIN-SUFFIX,ia.hit.interia.pl),(DOMAIN-SUFFIX,id.i2i.jp),(DOMAIN-SUFFIX,img.ads.tvb.com),(DOMAIN-SUFFIX,infra-api.newrelic.com),(DOMAIN-SUFFIX,injections.adguard.org),(DOMAIN-SUFFIX,intersport.peerius.com),(DOMAIN-SUFFIX,itoya.ec-optimizer.com),(DOMAIN-SUFFIX,js.monitor.azure.com),(DOMAIN-SUFFIX,learn.khanacademy.org),(DOMAIN-SUFFIX,link.meet5.net),(DOMAIN-SUFFIX,link.morningbrew.com),(DOMAIN-SUFFIX,link.sylikes.com),(DOMAIN-SUFFIX,linka.page),(DOMAIN-SUFFIX,links.e.theatlantic.com),(DOMAIN-SUFFIX,links.getblueshift.com),(DOMAIN-SUFFIX,local.adguard.org),(DOMAIN-SUFFIX,log.mmstat.com),(DOMAIN-SUFFIX,logentries.com),(DOMAIN-SUFFIX,login.gaijin.net),(DOMAIN-SUFFIX,login.sendpulse.com),(DOMAIN-SUFFIX,ma135-r.analytics.edgekey.net),(DOMAIN-SUFFIX,manwa.me),(DOMAIN-SUFFIX,marketing.net.idealo-partner.com),(DOMAIN-SUFFIX,media-consumer365.desigual.com),(DOMAIN-SUFFIX,my.tealiumiq.com),(DOMAIN-SUFFIX,netatmo.commander1.com),(DOMAIN-SUFFIX,news.warhammer.com),(DOMAIN-SUFFIX,nineto5mac-d.openx.net),(DOMAIN-SUFFIX,oa.tr.line.me),(DOMAIN-SUFFIX,obituaries.startribune.com),(DOMAIN-SUFFIX,obituaries.therecord.com),(DOMAIN-SUFFIX,obituaries.thestar.com),(DOMAIN-SUFFIX,obituaries.toacorn.com),(DOMAIN-SUFFIX,official.paymaya.com),(DOMAIN-SUFFIX,om-ssl.consorsbank.de),(DOMAIN-SUFFIX,omniture.walmart.com),(DOMAIN-SUFFIX,omsc.kpn.com),(DOMAIN-SUFFIX,oneline.nextday.media),(DOMAIN-SUFFIX,onl.bz),(DOMAIN-SUFFIX,pagead.l.doubleclick.net),(DOMAIN-SUFFIX,partner.everydays.de),(DOMAIN-SUFFIX,partner.o2online.de),(DOMAIN-SUFFIX,pgpartner.com),(DOMAIN-SUFFIX,pics.porn300.com),(DOMAIN-SUFFIX,prod.impartner.live),(DOMAIN-SUFFIX,promo.gramedia.com),(DOMAIN-SUFFIX,proto2ad.durasite.net),(DOMAIN-SUFFIX,pt.afl.rakuten.co.jp),(DOMAIN-SUFFIX,public-cis.exponea.com),(DOMAIN-SUFFIX,puma.112.2o7.net),(DOMAIN-SUFFIX,puzzles-games-api.gp-prod.conde.digital),(DOMAIN-SUFFIX,px.a8.net),(DOMAIN-SUFFIX,radiofrance.targetspot.com),(DOMAIN-SUFFIX,rd.bizrate.com),(DOMAIN-SUFFIX,recommender.scarabresearch.com),(DOMAIN-SUFFIX,redir.ownpage.fr),(DOMAIN-SUFFIX,redirect.appmetrica.yandex.com),(DOMAIN-SUFFIX,redirect.disqus.com),(DOMAIN-SUFFIX,ref.rbauction.com),(DOMAIN-SUFFIX,refer.discover.com),(DOMAIN-SUFFIX,remembering.ca),(DOMAIN-SUFFIX,reports.adguard.com),(DOMAIN-SUFFIX,res.ads.nicovideo.jp),(DOMAIN-SUFFIX,s.bluecore.com),(DOMAIN-SUFFIX,s.optnx.com),(DOMAIN-SUFFIX,s1.wp.com),(DOMAIN-SUFFIX,sax.sina.com.cn),(DOMAIN-SUFFIX,sbs.demdex.net),(DOMAIN-SUFFIX,secureimage.securedataimages.com),(DOMAIN-SUFFIX,sedge.nfl.com),(DOMAIN-SUFFIX,sgqcvfjvr.onet.pl),(DOMAIN-SUFFIX,smtp.focusgroupresearch.com),(DOMAIN-SUFFIX,sobot.com),(DOMAIN-SUFFIX,spartaindependent.com),(DOMAIN-SUFFIX,ssai.aniview.com),(DOMAIN-SUFFIX,stash.roistat.com),(DOMAIN-SUFFIX,stats.britishbaseball.org.uk),(DOMAIN-SUFFIX,str.hit.gemius.pl),(DOMAIN-SUFFIX,support-beacon.nakanohito.jp),(DOMAIN-SUFFIX,support-widget.nakanohito.jp),(DOMAIN-SUFFIX,surveymyopinion.researchnow.com),(DOMAIN-SUFFIX,swasc.homedepot.com),(DOMAIN-SUFFIX,tags.crwdcntrl.net),(DOMAIN-SUFFIX,taiga.maven.io),(DOMAIN-SUFFIX,tlh.gedidigital.it),(DOMAIN-SUFFIX,tms.capitalone.com),(DOMAIN-SUFFIX,torimochi.line-apps.com),(DOMAIN-SUFFIX,tr.rdrtr.com),(DOMAIN-SUFFIX,track.rutarget.ru),(DOMAIN-SUFFIX,track.webgains.com),(DOMAIN-SUFFIX,trk.ecomm.lenovo.com),(DOMAIN-SUFFIX,unsubscribe.email.premierleague.com),(DOMAIN-SUFFIX,unsubscribe.lhinsights.com),(DOMAIN-SUFFIX,used.ca),(DOMAIN-SUFFIX,validate.perfdrive.com),(DOMAIN-SUFFIX,vcentry2.valuecommerce.ne.jp),(DOMAIN-SUFFIX,vcentry3.valuecommerce.ne.jp),(DOMAIN-SUFFIX,vitacost.122.2o7.net),(DOMAIN-SUFFIX,wan.douyu.com),(DOMAIN-SUFFIX,webstatic.nero.com),(DOMAIN-SUFFIX,www.datadoghq-browser-agent.com),(DOMAIN-SUFFIX,www.dogpile.com),(DOMAIN-SUFFIX,www.googleadservices.com),(DOMAIN-SUFFIX,www.jdoqocy.com),(DOMAIN-SUFFIX,www.statcounter.com),(DOMAIN-SUFFIX,wwwimage-tve.cbsstatic.com),(DOMAIN-SUFFIX,x2.ifengimg.com))))))`

### broad-b7d2a65bd8ea463f

New pattern, IP or compiled exception rule

- 目标：clash_block
- 规则：`AND,((DOMAIN-KEYWORD,-ad.video.yximgs.com),(NOT,((OR,((DOMAIN-SUFFIX,5471782.fls.doubleclick.net),(DOMAIN-SUFFIX,79423.analytics.edgekey.net),(DOMAIN-SUFFIX,a.sellpoint.net),(DOMAIN-SUFFIX,aax-fe.amazon.co.jp),(DOMAIN-SUFFIX,ac.ebis.ne.jp),(DOMAIN-SUFFIX,acs-m.daraz.com.bd),(DOMAIN-SUFFIX,acs-m.daraz.pk),(DOMAIN-SUFFIX,action.metaffiliation.com),(DOMAIN-SUFFIX,ad.kazakinfo.com),(DOMAIN-SUFFIX,ad.ourgame.com),(DOMAIN-SUFFIX,adblock.adguard.com),(DOMAIN-SUFFIX,admin.dable.io),(DOMAIN-SUFFIX,admin.mailchimp.com),(DOMAIN-SUFFIX,adv.bloop.info),(DOMAIN-SUFFIX,advert.kf5.com),(DOMAIN-SUFFIX,afi-b.com),(DOMAIN-SUFFIX,alllaw.112.2o7.net),(DOMAIN-SUFFIX,analytics.amplitude.com),(DOMAIN-SUFFIX,analytics.cibc.com),(DOMAIN-SUFFIX,anwb.webpower.eu),(DOMAIN-SUFFIX,ap01.records.in.treasuredata.com),(DOMAIN-SUFFIX,api.ads.tvb.com),(DOMAIN-SUFFIX,api.docodoco.jp),(DOMAIN-SUFFIX,api.karte.io),(DOMAIN-SUFFIX,app-advertise.zhihuishu.com),(DOMAIN-SUFFIX,app.adjust.com),(DOMAIN-SUFFIX,app.appsflyer.com),(DOMAIN-SUFFIX,artifactory.appodeal.com),(DOMAIN-SUFFIX,awin1.com),(DOMAIN-SUFFIX,banner.dna.fi),(DOMAIN-SUFFIX,belgium.wolterskluwer.com),(DOMAIN-SUFFIX,c.office.com),(DOMAIN-SUFFIX,captcha.su.baidu.com),(DOMAIN-SUFFIX,catchup.thisisdax.com),(DOMAIN-SUFFIX,cbsi.map.fastly.net),(DOMAIN-SUFFIX,cdn.atmedia.hu),(DOMAIN-SUFFIX,cdn.datatables.net),(DOMAIN-SUFFIX,cdn.duurzaam.greenchoice.nl),(DOMAIN-SUFFIX,cdn.rozetka.com.ua),(DOMAIN-SUFFIX,chaturbate.com),(DOMAIN-SUFFIX,cindyholbrook.lpages.co),(DOMAIN-SUFFIX,citiintl.122.2o7.net),(DOMAIN-SUFFIX,cj.dotomi.com),(DOMAIN-SUFFIX,cl.link-ag.net),(DOMAIN-SUFFIX,classliving.lpages.co),(DOMAIN-SUFFIX,click.appcast.io),(DOMAIN-SUFFIX,click.avs.io),(DOMAIN-SUFFIX,click.cptrack.de),(DOMAIN-SUFFIX,click.simba.taobao.com),(DOMAIN-SUFFIX,click.trafficguard.ai),(DOMAIN-SUFFIX,click.virt.exacttarget.com),(DOMAIN-SUFFIX,clickattr.wayup.com),(DOMAIN-SUFFIX,cm-beacon.nakanohito.jp),(DOMAIN-SUFFIX,cm-widget.nakanohito.jp),(DOMAIN-SUFFIX,cmp.inmobi.com),(DOMAIN-SUFFIX,cmp.osano.com),(DOMAIN-SUFFIX,content.ingbank.pl),(DOMAIN-SUFFIX,content.viralize.tv),(DOMAIN-SUFFIX,crm-cdn.peek-cloppenburg.com),(DOMAIN-SUFFIX,cs.silverpop.com),(DOMAIN-SUFFIX,cutcaptcha.com),(DOMAIN-SUFFIX,daikoku.ebis.ne.jp),(DOMAIN-SUFFIX,data.digital.costco.ca),(DOMAIN-SUFFIX,data.digital.costco.com),(DOMAIN-SUFFIX,data.email.premierleague.com),(DOMAIN-SUFFIX,data.notify.macys.com),(DOMAIN-SUFFIX,data.orders.costco.ca),(DOMAIN-SUFFIX,data.orders.costco.com),(DOMAIN-SUFFIX,data.promo.timhortons.ca),(DOMAIN-SUFFIX,developers.google.com),(DOMAIN-SUFFIX,download.adguard.com),(DOMAIN-SUFFIX,e.customeriomail.com),(DOMAIN-SUFFIX,email.awscloud.com),(DOMAIN-SUFFIX,email.elitedangerous.com),(DOMAIN-SUFFIX,emails.educause.edu),(DOMAIN-SUFFIX,f-gear.ec-optimizer.com),(DOMAIN-SUFFIX,feed.adrelayer.com),(DOMAIN-SUFFIX,forum.notebookreview.com),(DOMAIN-SUFFIX,gate.first-id.fr),(DOMAIN-SUFFIX,get.neofinancial.com),(DOMAIN-SUFFIX,go.adjust.com),(DOMAIN-SUFFIX,go.redirectingat.com),(DOMAIN-SUFFIX,go.scorptec.com.au),(DOMAIN-SUFFIX,goto.target.com),(DOMAIN-SUFFIX,goto.walmart.com),(DOMAIN-SUFFIX,grp07.ias.rakuten.co.jp),(DOMAIN-SUFFIX,gs.statcounter.com),(DOMAIN-SUFFIX,hb.afl.rakuten.co.jp),(DOMAIN-SUFFIX,health.halodoc.com),(DOMAIN-SUFFIX,hidive.com),(DOMAIN-SUFFIX,home.focusatwill.com),(DOMAIN-SUFFIX,href.li),(DOMAIN-SUFFIX,ia.hit.interia.pl),(DOMAIN-SUFFIX,id.i2i.jp),(DOMAIN-SUFFIX,img.ads.tvb.com),(DOMAIN-SUFFIX,infra-api.newrelic.com),(DOMAIN-SUFFIX,injections.adguard.org),(DOMAIN-SUFFIX,intersport.peerius.com),(DOMAIN-SUFFIX,itoya.ec-optimizer.com),(DOMAIN-SUFFIX,js.monitor.azure.com),(DOMAIN-SUFFIX,learn.khanacademy.org),(DOMAIN-SUFFIX,link.meet5.net),(DOMAIN-SUFFIX,link.morningbrew.com),(DOMAIN-SUFFIX,link.sylikes.com),(DOMAIN-SUFFIX,linka.page),(DOMAIN-SUFFIX,links.e.theatlantic.com),(DOMAIN-SUFFIX,links.getblueshift.com),(DOMAIN-SUFFIX,local.adguard.org),(DOMAIN-SUFFIX,log.mmstat.com),(DOMAIN-SUFFIX,logentries.com),(DOMAIN-SUFFIX,login.gaijin.net),(DOMAIN-SUFFIX,login.sendpulse.com),(DOMAIN-SUFFIX,ma135-r.analytics.edgekey.net),(DOMAIN-SUFFIX,manwa.me),(DOMAIN-SUFFIX,marketing.net.idealo-partner.com),(DOMAIN-SUFFIX,media-consumer365.desigual.com),(DOMAIN-SUFFIX,my.tealiumiq.com),(DOMAIN-SUFFIX,netatmo.commander1.com),(DOMAIN-SUFFIX,news.warhammer.com),(DOMAIN-SUFFIX,nineto5mac-d.openx.net),(DOMAIN-SUFFIX,oa.tr.line.me),(DOMAIN-SUFFIX,obituaries.startribune.com),(DOMAIN-SUFFIX,obituaries.therecord.com),(DOMAIN-SUFFIX,obituaries.thestar.com),(DOMAIN-SUFFIX,obituaries.toacorn.com),(DOMAIN-SUFFIX,official.paymaya.com),(DOMAIN-SUFFIX,om-ssl.consorsbank.de),(DOMAIN-SUFFIX,omniture.walmart.com),(DOMAIN-SUFFIX,omsc.kpn.com),(DOMAIN-SUFFIX,oneline.nextday.media),(DOMAIN-SUFFIX,onl.bz),(DOMAIN-SUFFIX,pagead.l.doubleclick.net),(DOMAIN-SUFFIX,partner.everydays.de),(DOMAIN-SUFFIX,partner.o2online.de),(DOMAIN-SUFFIX,pgpartner.com),(DOMAIN-SUFFIX,pics.porn300.com),(DOMAIN-SUFFIX,prod.impartner.live),(DOMAIN-SUFFIX,promo.gramedia.com),(DOMAIN-SUFFIX,proto2ad.durasite.net),(DOMAIN-SUFFIX,pt.afl.rakuten.co.jp),(DOMAIN-SUFFIX,public-cis.exponea.com),(DOMAIN-SUFFIX,puma.112.2o7.net),(DOMAIN-SUFFIX,puzzles-games-api.gp-prod.conde.digital),(DOMAIN-SUFFIX,px.a8.net),(DOMAIN-SUFFIX,radiofrance.targetspot.com),(DOMAIN-SUFFIX,rd.bizrate.com),(DOMAIN-SUFFIX,recommender.scarabresearch.com),(DOMAIN-SUFFIX,redir.ownpage.fr),(DOMAIN-SUFFIX,redirect.appmetrica.yandex.com),(DOMAIN-SUFFIX,redirect.disqus.com),(DOMAIN-SUFFIX,ref.rbauction.com),(DOMAIN-SUFFIX,refer.discover.com),(DOMAIN-SUFFIX,remembering.ca),(DOMAIN-SUFFIX,reports.adguard.com),(DOMAIN-SUFFIX,res.ads.nicovideo.jp),(DOMAIN-SUFFIX,s.bluecore.com),(DOMAIN-SUFFIX,s.optnx.com),(DOMAIN-SUFFIX,s1.wp.com),(DOMAIN-SUFFIX,sax.sina.com.cn),(DOMAIN-SUFFIX,sbs.demdex.net),(DOMAIN-SUFFIX,secureimage.securedataimages.com),(DOMAIN-SUFFIX,sedge.nfl.com),(DOMAIN-SUFFIX,sgqcvfjvr.onet.pl),(DOMAIN-SUFFIX,smtp.focusgroupresearch.com),(DOMAIN-SUFFIX,sobot.com),(DOMAIN-SUFFIX,spartaindependent.com),(DOMAIN-SUFFIX,ssai.aniview.com),(DOMAIN-SUFFIX,stash.roistat.com),(DOMAIN-SUFFIX,stats.britishbaseball.org.uk),(DOMAIN-SUFFIX,str.hit.gemius.pl),(DOMAIN-SUFFIX,support-beacon.nakanohito.jp),(DOMAIN-SUFFIX,support-widget.nakanohito.jp),(DOMAIN-SUFFIX,surveymyopinion.researchnow.com),(DOMAIN-SUFFIX,swasc.homedepot.com),(DOMAIN-SUFFIX,tags.crwdcntrl.net),(DOMAIN-SUFFIX,taiga.maven.io),(DOMAIN-SUFFIX,tlh.gedidigital.it),(DOMAIN-SUFFIX,tms.capitalone.com),(DOMAIN-SUFFIX,torimochi.line-apps.com),(DOMAIN-SUFFIX,tr.rdrtr.com),(DOMAIN-SUFFIX,track.rutarget.ru),(DOMAIN-SUFFIX,track.webgains.com),(DOMAIN-SUFFIX,trk.ecomm.lenovo.com),(DOMAIN-SUFFIX,unsubscribe.email.premierleague.com),(DOMAIN-SUFFIX,unsubscribe.lhinsights.com),(DOMAIN-SUFFIX,used.ca),(DOMAIN-SUFFIX,validate.perfdrive.com),(DOMAIN-SUFFIX,vcentry2.valuecommerce.ne.jp),(DOMAIN-SUFFIX,vcentry3.valuecommerce.ne.jp),(DOMAIN-SUFFIX,vitacost.122.2o7.net),(DOMAIN-SUFFIX,wan.douyu.com),(DOMAIN-SUFFIX,webstatic.nero.com),(DOMAIN-SUFFIX,www.datadoghq-browser-agent.com),(DOMAIN-SUFFIX,www.dogpile.com),(DOMAIN-SUFFIX,www.googleadservices.com),(DOMAIN-SUFFIX,www.jdoqocy.com),(DOMAIN-SUFFIX,www.statcounter.com),(DOMAIN-SUFFIX,wwwimage-tve.cbsstatic.com),(DOMAIN-SUFFIX,x2.ifengimg.com))))))`

### broad-c877f6e249c7f644

New pattern, IP or compiled exception rule

- 目标：clash_block
- 规则：`AND,((DOMAIN-KEYWORD,-ad.wtzw.com),(NOT,((OR,((DOMAIN-SUFFIX,5471782.fls.doubleclick.net),(DOMAIN-SUFFIX,79423.analytics.edgekey.net),(DOMAIN-SUFFIX,a.sellpoint.net),(DOMAIN-SUFFIX,aax-fe.amazon.co.jp),(DOMAIN-SUFFIX,ac.ebis.ne.jp),(DOMAIN-SUFFIX,acs-m.daraz.com.bd),(DOMAIN-SUFFIX,acs-m.daraz.pk),(DOMAIN-SUFFIX,action.metaffiliation.com),(DOMAIN-SUFFIX,ad.kazakinfo.com),(DOMAIN-SUFFIX,ad.ourgame.com),(DOMAIN-SUFFIX,adblock.adguard.com),(DOMAIN-SUFFIX,admin.dable.io),(DOMAIN-SUFFIX,admin.mailchimp.com),(DOMAIN-SUFFIX,adv.bloop.info),(DOMAIN-SUFFIX,advert.kf5.com),(DOMAIN-SUFFIX,afi-b.com),(DOMAIN-SUFFIX,alllaw.112.2o7.net),(DOMAIN-SUFFIX,analytics.amplitude.com),(DOMAIN-SUFFIX,analytics.cibc.com),(DOMAIN-SUFFIX,anwb.webpower.eu),(DOMAIN-SUFFIX,ap01.records.in.treasuredata.com),(DOMAIN-SUFFIX,api.ads.tvb.com),(DOMAIN-SUFFIX,api.docodoco.jp),(DOMAIN-SUFFIX,api.karte.io),(DOMAIN-SUFFIX,app-advertise.zhihuishu.com),(DOMAIN-SUFFIX,app.adjust.com),(DOMAIN-SUFFIX,app.appsflyer.com),(DOMAIN-SUFFIX,artifactory.appodeal.com),(DOMAIN-SUFFIX,awin1.com),(DOMAIN-SUFFIX,banner.dna.fi),(DOMAIN-SUFFIX,belgium.wolterskluwer.com),(DOMAIN-SUFFIX,c.office.com),(DOMAIN-SUFFIX,captcha.su.baidu.com),(DOMAIN-SUFFIX,catchup.thisisdax.com),(DOMAIN-SUFFIX,cbsi.map.fastly.net),(DOMAIN-SUFFIX,cdn.atmedia.hu),(DOMAIN-SUFFIX,cdn.datatables.net),(DOMAIN-SUFFIX,cdn.duurzaam.greenchoice.nl),(DOMAIN-SUFFIX,cdn.rozetka.com.ua),(DOMAIN-SUFFIX,chaturbate.com),(DOMAIN-SUFFIX,cindyholbrook.lpages.co),(DOMAIN-SUFFIX,citiintl.122.2o7.net),(DOMAIN-SUFFIX,cj.dotomi.com),(DOMAIN-SUFFIX,cl.link-ag.net),(DOMAIN-SUFFIX,classliving.lpages.co),(DOMAIN-SUFFIX,click.appcast.io),(DOMAIN-SUFFIX,click.avs.io),(DOMAIN-SUFFIX,click.cptrack.de),(DOMAIN-SUFFIX,click.simba.taobao.com),(DOMAIN-SUFFIX,click.trafficguard.ai),(DOMAIN-SUFFIX,click.virt.exacttarget.com),(DOMAIN-SUFFIX,clickattr.wayup.com),(DOMAIN-SUFFIX,cm-beacon.nakanohito.jp),(DOMAIN-SUFFIX,cm-widget.nakanohito.jp),(DOMAIN-SUFFIX,cmp.inmobi.com),(DOMAIN-SUFFIX,cmp.osano.com),(DOMAIN-SUFFIX,content.ingbank.pl),(DOMAIN-SUFFIX,content.viralize.tv),(DOMAIN-SUFFIX,crm-cdn.peek-cloppenburg.com),(DOMAIN-SUFFIX,cs.silverpop.com),(DOMAIN-SUFFIX,cutcaptcha.com),(DOMAIN-SUFFIX,daikoku.ebis.ne.jp),(DOMAIN-SUFFIX,data.digital.costco.ca),(DOMAIN-SUFFIX,data.digital.costco.com),(DOMAIN-SUFFIX,data.email.premierleague.com),(DOMAIN-SUFFIX,data.notify.macys.com),(DOMAIN-SUFFIX,data.orders.costco.ca),(DOMAIN-SUFFIX,data.orders.costco.com),(DOMAIN-SUFFIX,data.promo.timhortons.ca),(DOMAIN-SUFFIX,developers.google.com),(DOMAIN-SUFFIX,download.adguard.com),(DOMAIN-SUFFIX,e.customeriomail.com),(DOMAIN-SUFFIX,email.awscloud.com),(DOMAIN-SUFFIX,email.elitedangerous.com),(DOMAIN-SUFFIX,emails.educause.edu),(DOMAIN-SUFFIX,f-gear.ec-optimizer.com),(DOMAIN-SUFFIX,feed.adrelayer.com),(DOMAIN-SUFFIX,forum.notebookreview.com),(DOMAIN-SUFFIX,gate.first-id.fr),(DOMAIN-SUFFIX,get.neofinancial.com),(DOMAIN-SUFFIX,go.adjust.com),(DOMAIN-SUFFIX,go.redirectingat.com),(DOMAIN-SUFFIX,go.scorptec.com.au),(DOMAIN-SUFFIX,goto.target.com),(DOMAIN-SUFFIX,goto.walmart.com),(DOMAIN-SUFFIX,grp07.ias.rakuten.co.jp),(DOMAIN-SUFFIX,gs.statcounter.com),(DOMAIN-SUFFIX,hb.afl.rakuten.co.jp),(DOMAIN-SUFFIX,health.halodoc.com),(DOMAIN-SUFFIX,hidive.com),(DOMAIN-SUFFIX,home.focusatwill.com),(DOMAIN-SUFFIX,href.li),(DOMAIN-SUFFIX,ia.hit.interia.pl),(DOMAIN-SUFFIX,id.i2i.jp),(DOMAIN-SUFFIX,img.ads.tvb.com),(DOMAIN-SUFFIX,infra-api.newrelic.com),(DOMAIN-SUFFIX,injections.adguard.org),(DOMAIN-SUFFIX,intersport.peerius.com),(DOMAIN-SUFFIX,itoya.ec-optimizer.com),(DOMAIN-SUFFIX,js.monitor.azure.com),(DOMAIN-SUFFIX,learn.khanacademy.org),(DOMAIN-SUFFIX,link.meet5.net),(DOMAIN-SUFFIX,link.morningbrew.com),(DOMAIN-SUFFIX,link.sylikes.com),(DOMAIN-SUFFIX,linka.page),(DOMAIN-SUFFIX,links.e.theatlantic.com),(DOMAIN-SUFFIX,links.getblueshift.com),(DOMAIN-SUFFIX,local.adguard.org),(DOMAIN-SUFFIX,log.mmstat.com),(DOMAIN-SUFFIX,logentries.com),(DOMAIN-SUFFIX,login.gaijin.net),(DOMAIN-SUFFIX,login.sendpulse.com),(DOMAIN-SUFFIX,ma135-r.analytics.edgekey.net),(DOMAIN-SUFFIX,manwa.me),(DOMAIN-SUFFIX,marketing.net.idealo-partner.com),(DOMAIN-SUFFIX,media-consumer365.desigual.com),(DOMAIN-SUFFIX,my.tealiumiq.com),(DOMAIN-SUFFIX,netatmo.commander1.com),(DOMAIN-SUFFIX,news.warhammer.com),(DOMAIN-SUFFIX,nineto5mac-d.openx.net),(DOMAIN-SUFFIX,oa.tr.line.me),(DOMAIN-SUFFIX,obituaries.startribune.com),(DOMAIN-SUFFIX,obituaries.therecord.com),(DOMAIN-SUFFIX,obituaries.thestar.com),(DOMAIN-SUFFIX,obituaries.toacorn.com),(DOMAIN-SUFFIX,official.paymaya.com),(DOMAIN-SUFFIX,om-ssl.consorsbank.de),(DOMAIN-SUFFIX,omniture.walmart.com),(DOMAIN-SUFFIX,omsc.kpn.com),(DOMAIN-SUFFIX,oneline.nextday.media),(DOMAIN-SUFFIX,onl.bz),(DOMAIN-SUFFIX,pagead.l.doubleclick.net),(DOMAIN-SUFFIX,partner.everydays.de),(DOMAIN-SUFFIX,partner.o2online.de),(DOMAIN-SUFFIX,pgpartner.com),(DOMAIN-SUFFIX,pics.porn300.com),(DOMAIN-SUFFIX,prod.impartner.live),(DOMAIN-SUFFIX,promo.gramedia.com),(DOMAIN-SUFFIX,proto2ad.durasite.net),(DOMAIN-SUFFIX,pt.afl.rakuten.co.jp),(DOMAIN-SUFFIX,public-cis.exponea.com),(DOMAIN-SUFFIX,puma.112.2o7.net),(DOMAIN-SUFFIX,puzzles-games-api.gp-prod.conde.digital),(DOMAIN-SUFFIX,px.a8.net),(DOMAIN-SUFFIX,radiofrance.targetspot.com),(DOMAIN-SUFFIX,rd.bizrate.com),(DOMAIN-SUFFIX,recommender.scarabresearch.com),(DOMAIN-SUFFIX,redir.ownpage.fr),(DOMAIN-SUFFIX,redirect.appmetrica.yandex.com),(DOMAIN-SUFFIX,redirect.disqus.com),(DOMAIN-SUFFIX,ref.rbauction.com),(DOMAIN-SUFFIX,refer.discover.com),(DOMAIN-SUFFIX,remembering.ca),(DOMAIN-SUFFIX,reports.adguard.com),(DOMAIN-SUFFIX,res.ads.nicovideo.jp),(DOMAIN-SUFFIX,s.bluecore.com),(DOMAIN-SUFFIX,s.optnx.com),(DOMAIN-SUFFIX,s1.wp.com),(DOMAIN-SUFFIX,sax.sina.com.cn),(DOMAIN-SUFFIX,sbs.demdex.net),(DOMAIN-SUFFIX,secureimage.securedataimages.com),(DOMAIN-SUFFIX,sedge.nfl.com),(DOMAIN-SUFFIX,sgqcvfjvr.onet.pl),(DOMAIN-SUFFIX,smtp.focusgroupresearch.com),(DOMAIN-SUFFIX,sobot.com),(DOMAIN-SUFFIX,spartaindependent.com),(DOMAIN-SUFFIX,ssai.aniview.com),(DOMAIN-SUFFIX,stash.roistat.com),(DOMAIN-SUFFIX,stats.britishbaseball.org.uk),(DOMAIN-SUFFIX,str.hit.gemius.pl),(DOMAIN-SUFFIX,support-beacon.nakanohito.jp),(DOMAIN-SUFFIX,support-widget.nakanohito.jp),(DOMAIN-SUFFIX,surveymyopinion.researchnow.com),(DOMAIN-SUFFIX,swasc.homedepot.com),(DOMAIN-SUFFIX,tags.crwdcntrl.net),(DOMAIN-SUFFIX,taiga.maven.io),(DOMAIN-SUFFIX,tlh.gedidigital.it),(DOMAIN-SUFFIX,tms.capitalone.com),(DOMAIN-SUFFIX,torimochi.line-apps.com),(DOMAIN-SUFFIX,tr.rdrtr.com),(DOMAIN-SUFFIX,track.rutarget.ru),(DOMAIN-SUFFIX,track.webgains.com),(DOMAIN-SUFFIX,trk.ecomm.lenovo.com),(DOMAIN-SUFFIX,unsubscribe.email.premierleague.com),(DOMAIN-SUFFIX,unsubscribe.lhinsights.com),(DOMAIN-SUFFIX,used.ca),(DOMAIN-SUFFIX,validate.perfdrive.com),(DOMAIN-SUFFIX,vcentry2.valuecommerce.ne.jp),(DOMAIN-SUFFIX,vcentry3.valuecommerce.ne.jp),(DOMAIN-SUFFIX,vitacost.122.2o7.net),(DOMAIN-SUFFIX,wan.douyu.com),(DOMAIN-SUFFIX,webstatic.nero.com),(DOMAIN-SUFFIX,www.datadoghq-browser-agent.com),(DOMAIN-SUFFIX,www.dogpile.com),(DOMAIN-SUFFIX,www.googleadservices.com),(DOMAIN-SUFFIX,www.jdoqocy.com),(DOMAIN-SUFFIX,www.statcounter.com),(DOMAIN-SUFFIX,wwwimage-tve.cbsstatic.com),(DOMAIN-SUFFIX,x2.ifengimg.com))))))`

### broad-41d9f10c77b36a05

New pattern, IP or compiled exception rule

- 目标：clash_block
- 规则：`AND,((DOMAIN-KEYWORD,-be-pack-sign.pglstatp-toutiao.com),(NOT,((OR,((DOMAIN-SUFFIX,5471782.fls.doubleclick.net),(DOMAIN-SUFFIX,79423.analytics.edgekey.net),(DOMAIN-SUFFIX,a.sellpoint.net),(DOMAIN-SUFFIX,aax-fe.amazon.co.jp),(DOMAIN-SUFFIX,ac.ebis.ne.jp),(DOMAIN-SUFFIX,acs-m.daraz.com.bd),(DOMAIN-SUFFIX,acs-m.daraz.pk),(DOMAIN-SUFFIX,action.metaffiliation.com),(DOMAIN-SUFFIX,ad.kazakinfo.com),(DOMAIN-SUFFIX,ad.ourgame.com),(DOMAIN-SUFFIX,adblock.adguard.com),(DOMAIN-SUFFIX,admin.dable.io),(DOMAIN-SUFFIX,admin.mailchimp.com),(DOMAIN-SUFFIX,adv.bloop.info),(DOMAIN-SUFFIX,advert.kf5.com),(DOMAIN-SUFFIX,afi-b.com),(DOMAIN-SUFFIX,alllaw.112.2o7.net),(DOMAIN-SUFFIX,analytics.amplitude.com),(DOMAIN-SUFFIX,analytics.cibc.com),(DOMAIN-SUFFIX,anwb.webpower.eu),(DOMAIN-SUFFIX,ap01.records.in.treasuredata.com),(DOMAIN-SUFFIX,api.ads.tvb.com),(DOMAIN-SUFFIX,api.docodoco.jp),(DOMAIN-SUFFIX,api.karte.io),(DOMAIN-SUFFIX,app-advertise.zhihuishu.com),(DOMAIN-SUFFIX,app.adjust.com),(DOMAIN-SUFFIX,app.appsflyer.com),(DOMAIN-SUFFIX,artifactory.appodeal.com),(DOMAIN-SUFFIX,awin1.com),(DOMAIN-SUFFIX,banner.dna.fi),(DOMAIN-SUFFIX,belgium.wolterskluwer.com),(DOMAIN-SUFFIX,c.office.com),(DOMAIN-SUFFIX,captcha.su.baidu.com),(DOMAIN-SUFFIX,catchup.thisisdax.com),(DOMAIN-SUFFIX,cbsi.map.fastly.net),(DOMAIN-SUFFIX,cdn.atmedia.hu),(DOMAIN-SUFFIX,cdn.datatables.net),(DOMAIN-SUFFIX,cdn.duurzaam.greenchoice.nl),(DOMAIN-SUFFIX,cdn.rozetka.com.ua),(DOMAIN-SUFFIX,chaturbate.com),(DOMAIN-SUFFIX,cindyholbrook.lpages.co),(DOMAIN-SUFFIX,citiintl.122.2o7.net),(DOMAIN-SUFFIX,cj.dotomi.com),(DOMAIN-SUFFIX,cl.link-ag.net),(DOMAIN-SUFFIX,classliving.lpages.co),(DOMAIN-SUFFIX,click.appcast.io),(DOMAIN-SUFFIX,click.avs.io),(DOMAIN-SUFFIX,click.cptrack.de),(DOMAIN-SUFFIX,click.simba.taobao.com),(DOMAIN-SUFFIX,click.trafficguard.ai),(DOMAIN-SUFFIX,click.virt.exacttarget.com),(DOMAIN-SUFFIX,clickattr.wayup.com),(DOMAIN-SUFFIX,cm-beacon.nakanohito.jp),(DOMAIN-SUFFIX,cm-widget.nakanohito.jp),(DOMAIN-SUFFIX,cmp.inmobi.com),(DOMAIN-SUFFIX,cmp.osano.com),(DOMAIN-SUFFIX,content.ingbank.pl),(DOMAIN-SUFFIX,content.viralize.tv),(DOMAIN-SUFFIX,crm-cdn.peek-cloppenburg.com),(DOMAIN-SUFFIX,cs.silverpop.com),(DOMAIN-SUFFIX,cutcaptcha.com),(DOMAIN-SUFFIX,daikoku.ebis.ne.jp),(DOMAIN-SUFFIX,data.digital.costco.ca),(DOMAIN-SUFFIX,data.digital.costco.com),(DOMAIN-SUFFIX,data.email.premierleague.com),(DOMAIN-SUFFIX,data.notify.macys.com),(DOMAIN-SUFFIX,data.orders.costco.ca),(DOMAIN-SUFFIX,data.orders.costco.com),(DOMAIN-SUFFIX,data.promo.timhortons.ca),(DOMAIN-SUFFIX,developers.google.com),(DOMAIN-SUFFIX,download.adguard.com),(DOMAIN-SUFFIX,e.customeriomail.com),(DOMAIN-SUFFIX,email.awscloud.com),(DOMAIN-SUFFIX,email.elitedangerous.com),(DOMAIN-SUFFIX,emails.educause.edu),(DOMAIN-SUFFIX,f-gear.ec-optimizer.com),(DOMAIN-SUFFIX,feed.adrelayer.com),(DOMAIN-SUFFIX,forum.notebookreview.com),(DOMAIN-SUFFIX,gate.first-id.fr),(DOMAIN-SUFFIX,get.neofinancial.com),(DOMAIN-SUFFIX,go.adjust.com),(DOMAIN-SUFFIX,go.redirectingat.com),(DOMAIN-SUFFIX,go.scorptec.com.au),(DOMAIN-SUFFIX,goto.target.com),(DOMAIN-SUFFIX,goto.walmart.com),(DOMAIN-SUFFIX,grp07.ias.rakuten.co.jp),(DOMAIN-SUFFIX,gs.statcounter.com),(DOMAIN-SUFFIX,hb.afl.rakuten.co.jp),(DOMAIN-SUFFIX,health.halodoc.com),(DOMAIN-SUFFIX,hidive.com),(DOMAIN-SUFFIX,home.focusatwill.com),(DOMAIN-SUFFIX,href.li),(DOMAIN-SUFFIX,ia.hit.interia.pl),(DOMAIN-SUFFIX,id.i2i.jp),(DOMAIN-SUFFIX,img.ads.tvb.com),(DOMAIN-SUFFIX,infra-api.newrelic.com),(DOMAIN-SUFFIX,injections.adguard.org),(DOMAIN-SUFFIX,intersport.peerius.com),(DOMAIN-SUFFIX,itoya.ec-optimizer.com),(DOMAIN-SUFFIX,js.monitor.azure.com),(DOMAIN-SUFFIX,learn.khanacademy.org),(DOMAIN-SUFFIX,link.meet5.net),(DOMAIN-SUFFIX,link.morningbrew.com),(DOMAIN-SUFFIX,link.sylikes.com),(DOMAIN-SUFFIX,linka.page),(DOMAIN-SUFFIX,links.e.theatlantic.com),(DOMAIN-SUFFIX,links.getblueshift.com),(DOMAIN-SUFFIX,local.adguard.org),(DOMAIN-SUFFIX,log.mmstat.com),(DOMAIN-SUFFIX,logentries.com),(DOMAIN-SUFFIX,login.gaijin.net),(DOMAIN-SUFFIX,login.sendpulse.com),(DOMAIN-SUFFIX,ma135-r.analytics.edgekey.net),(DOMAIN-SUFFIX,manwa.me),(DOMAIN-SUFFIX,marketing.net.idealo-partner.com),(DOMAIN-SUFFIX,media-consumer365.desigual.com),(DOMAIN-SUFFIX,my.tealiumiq.com),(DOMAIN-SUFFIX,netatmo.commander1.com),(DOMAIN-SUFFIX,news.warhammer.com),(DOMAIN-SUFFIX,nineto5mac-d.openx.net),(DOMAIN-SUFFIX,oa.tr.line.me),(DOMAIN-SUFFIX,obituaries.startribune.com),(DOMAIN-SUFFIX,obituaries.therecord.com),(DOMAIN-SUFFIX,obituaries.thestar.com),(DOMAIN-SUFFIX,obituaries.toacorn.com),(DOMAIN-SUFFIX,official.paymaya.com),(DOMAIN-SUFFIX,om-ssl.consorsbank.de),(DOMAIN-SUFFIX,omniture.walmart.com),(DOMAIN-SUFFIX,omsc.kpn.com),(DOMAIN-SUFFIX,oneline.nextday.media),(DOMAIN-SUFFIX,onl.bz),(DOMAIN-SUFFIX,pagead.l.doubleclick.net),(DOMAIN-SUFFIX,partner.everydays.de),(DOMAIN-SUFFIX,partner.o2online.de),(DOMAIN-SUFFIX,pgpartner.com),(DOMAIN-SUFFIX,pics.porn300.com),(DOMAIN-SUFFIX,prod.impartner.live),(DOMAIN-SUFFIX,promo.gramedia.com),(DOMAIN-SUFFIX,proto2ad.durasite.net),(DOMAIN-SUFFIX,pt.afl.rakuten.co.jp),(DOMAIN-SUFFIX,public-cis.exponea.com),(DOMAIN-SUFFIX,puma.112.2o7.net),(DOMAIN-SUFFIX,puzzles-games-api.gp-prod.conde.digital),(DOMAIN-SUFFIX,px.a8.net),(DOMAIN-SUFFIX,radiofrance.targetspot.com),(DOMAIN-SUFFIX,rd.bizrate.com),(DOMAIN-SUFFIX,recommender.scarabresearch.com),(DOMAIN-SUFFIX,redir.ownpage.fr),(DOMAIN-SUFFIX,redirect.appmetrica.yandex.com),(DOMAIN-SUFFIX,redirect.disqus.com),(DOMAIN-SUFFIX,ref.rbauction.com),(DOMAIN-SUFFIX,refer.discover.com),(DOMAIN-SUFFIX,remembering.ca),(DOMAIN-SUFFIX,reports.adguard.com),(DOMAIN-SUFFIX,res.ads.nicovideo.jp),(DOMAIN-SUFFIX,s.bluecore.com),(DOMAIN-SUFFIX,s.optnx.com),(DOMAIN-SUFFIX,s1.wp.com),(DOMAIN-SUFFIX,sax.sina.com.cn),(DOMAIN-SUFFIX,sbs.demdex.net),(DOMAIN-SUFFIX,secureimage.securedataimages.com),(DOMAIN-SUFFIX,sedge.nfl.com),(DOMAIN-SUFFIX,sgqcvfjvr.onet.pl),(DOMAIN-SUFFIX,smtp.focusgroupresearch.com),(DOMAIN-SUFFIX,sobot.com),(DOMAIN-SUFFIX,spartaindependent.com),(DOMAIN-SUFFIX,ssai.aniview.com),(DOMAIN-SUFFIX,stash.roistat.com),(DOMAIN-SUFFIX,stats.britishbaseball.org.uk),(DOMAIN-SUFFIX,str.hit.gemius.pl),(DOMAIN-SUFFIX,support-beacon.nakanohito.jp),(DOMAIN-SUFFIX,support-widget.nakanohito.jp),(DOMAIN-SUFFIX,surveymyopinion.researchnow.com),(DOMAIN-SUFFIX,swasc.homedepot.com),(DOMAIN-SUFFIX,tags.crwdcntrl.net),(DOMAIN-SUFFIX,taiga.maven.io),(DOMAIN-SUFFIX,tlh.gedidigital.it),(DOMAIN-SUFFIX,tms.capitalone.com),(DOMAIN-SUFFIX,torimochi.line-apps.com),(DOMAIN-SUFFIX,tr.rdrtr.com),(DOMAIN-SUFFIX,track.rutarget.ru),(DOMAIN-SUFFIX,track.webgains.com),(DOMAIN-SUFFIX,trk.ecomm.lenovo.com),(DOMAIN-SUFFIX,unsubscribe.email.premierleague.com),(DOMAIN-SUFFIX,unsubscribe.lhinsights.com),(DOMAIN-SUFFIX,used.ca),(DOMAIN-SUFFIX,validate.perfdrive.com),(DOMAIN-SUFFIX,vcentry2.valuecommerce.ne.jp),(DOMAIN-SUFFIX,vcentry3.valuecommerce.ne.jp),(DOMAIN-SUFFIX,vitacost.122.2o7.net),(DOMAIN-SUFFIX,wan.douyu.com),(DOMAIN-SUFFIX,webstatic.nero.com),(DOMAIN-SUFFIX,www.datadoghq-browser-agent.com),(DOMAIN-SUFFIX,www.dogpile.com),(DOMAIN-SUFFIX,www.googleadservices.com),(DOMAIN-SUFFIX,www.jdoqocy.com),(DOMAIN-SUFFIX,www.statcounter.com),(DOMAIN-SUFFIX,wwwimage-tve.cbsstatic.com),(DOMAIN-SUFFIX,x2.ifengimg.com))))))`

### broad-af94376741575809

New pattern, IP or compiled exception rule

- 目标：clash_block
- 规则：`AND,((DOMAIN-SUFFIX,2o7.net),(NOT,((OR,((DOMAIN-SUFFIX,alllaw.112.2o7.net),(DOMAIN-SUFFIX,citiintl.122.2o7.net),(DOMAIN-SUFFIX,puma.112.2o7.net),(DOMAIN-SUFFIX,vitacost.122.2o7.net))))))`

### broad-212469dffa6bc1d6

New pattern, IP or compiled exception rule

- 目标：clash_block
- 规则：`AND,((DOMAIN-SUFFIX,a8.net),(NOT,((DOMAIN-SUFFIX,px.a8.net))))`

### broad-022fdefb755dc7bf

New pattern, IP or compiled exception rule

- 目标：clash_block
- 规则：`AND,((DOMAIN-SUFFIX,adjust.com),(NOT,((OR,((DOMAIN-SUFFIX,app.adjust.com),(DOMAIN-SUFFIX,go.adjust.com))))))`

### broad-e630ba002c277af3

New pattern, IP or compiled exception rule

- 目标：clash_block
- 规则：`AND,((DOMAIN-SUFFIX,ads.nicovideo.jp),(NOT,((DOMAIN-SUFFIX,res.ads.nicovideo.jp))))`

### broad-6d1786a8d113068a

New pattern, IP or compiled exception rule

- 目标：clash_block
- 规则：`AND,((DOMAIN-SUFFIX,ads.tvb.com),(NOT,((OR,((DOMAIN-SUFFIX,api.ads.tvb.com),(DOMAIN-SUFFIX,img.ads.tvb.com))))))`

### broad-7560b59d89301742

New pattern, IP or compiled exception rule

- 目标：clash_block
- 规则：`AND,((DOMAIN-SUFFIX,amplitude.com),(NOT,((DOMAIN-SUFFIX,analytics.amplitude.com))))`

### broad-3dfc0c517584b091

New pattern, IP or compiled exception rule

- 目标：clash_block
- 规则：`AND,((DOMAIN-SUFFIX,analytics.edgekey.net),(NOT,((OR,((DOMAIN-SUFFIX,79423.analytics.edgekey.net),(DOMAIN-SUFFIX,ma135-r.analytics.edgekey.net))))))`

### broad-6289aa298b9c37a0

New pattern, IP or compiled exception rule

- 目标：clash_block
- 规则：`AND,((DOMAIN-SUFFIX,aniview.com),(NOT,((DOMAIN-SUFFIX,ssai.aniview.com))))`

### broad-45af90400f02c7ee

New pattern, IP or compiled exception rule

- 目标：clash_block
- 规则：`AND,((DOMAIN-SUFFIX,appcast.io),(NOT,((DOMAIN-SUFFIX,click.appcast.io))))`

### broad-636d51f9c177bfab

New pattern, IP or compiled exception rule

- 目标：clash_block
- 规则：`AND,((DOMAIN-SUFFIX,appmetrica.yandex.com),(NOT,((DOMAIN-SUFFIX,redirect.appmetrica.yandex.com))))`

### broad-241bd42c844ddf64

New pattern, IP or compiled exception rule

- 目标：clash_block
- 规则：`AND,((DOMAIN-SUFFIX,appodeal.com),(NOT,((DOMAIN-SUFFIX,artifactory.appodeal.com))))`

### broad-7e8a684024952d81

New pattern, IP or compiled exception rule

- 目标：clash_block
- 规则：`AND,((DOMAIN-SUFFIX,appsflyer.com),(NOT,((DOMAIN-SUFFIX,app.appsflyer.com))))`

### broad-fe38355063d18c40

New pattern, IP or compiled exception rule

- 目标：clash_block
- 规则：`AND,((DOMAIN-SUFFIX,bizrate.com),(NOT,((DOMAIN-SUFFIX,rd.bizrate.com))))`

### broad-20ac0ee88cb1754f

New pattern, IP or compiled exception rule

- 目标：clash_block
- 规则：`AND,((DOMAIN-SUFFIX,bluecore.com),(NOT,((DOMAIN-SUFFIX,s.bluecore.com))))`

### broad-54ae81d5cdcc11df

New pattern, IP or compiled exception rule

- 目标：clash_block
- 规则：`AND,((DOMAIN-SUFFIX,commander1.com),(NOT,((DOMAIN-SUFFIX,netatmo.commander1.com))))`

### broad-218679c8520a44de

New pattern, IP or compiled exception rule

- 目标：clash_block
- 规则：`AND,((DOMAIN-SUFFIX,conde.digital),(NOT,((DOMAIN-SUFFIX,puzzles-games-api.gp-prod.conde.digital))))`

### broad-8103943feeb6307b

New pattern, IP or compiled exception rule

- 目标：clash_block
- 规则：`AND,((DOMAIN-SUFFIX,cptrack.de),(NOT,((DOMAIN-SUFFIX,click.cptrack.de))))`

### broad-db203da547087147

New pattern, IP or compiled exception rule

- 目标：clash_block
- 规则：`AND,((DOMAIN-SUFFIX,crwdcntrl.net),(NOT,((DOMAIN-SUFFIX,tags.crwdcntrl.net))))`

### broad-ddf9fed1d3a6d0c3

New pattern, IP or compiled exception rule

- 目标：clash_block
- 规则：`AND,((DOMAIN-SUFFIX,dable.io),(NOT,((DOMAIN-SUFFIX,admin.dable.io))))`

### broad-0daa3ebaaac930f3

New pattern, IP or compiled exception rule

- 目标：clash_block
- 规则：`AND,((DOMAIN-SUFFIX,datadoghq-browser-agent.com),(NOT,((DOMAIN-SUFFIX,www.datadoghq-browser-agent.com))))`

### broad-a2c1fdaf53ab7378

New pattern, IP or compiled exception rule

- 目标：clash_block
- 规则：`AND,((DOMAIN-SUFFIX,demdex.net),(NOT,((DOMAIN-SUFFIX,sbs.demdex.net))))`

### broad-bd76e2f875ab9833

New pattern, IP or compiled exception rule

- 目标：clash_block
- 规则：`AND,((DOMAIN-SUFFIX,dotomi.com),(NOT,((DOMAIN-SUFFIX,cj.dotomi.com))))`

### broad-7604b415fd45d59a

New pattern, IP or compiled exception rule

- 目标：clash_block
- 规则：`AND,((DOMAIN-SUFFIX,doubleclick.net),(NOT,((OR,((DOMAIN-SUFFIX,5471782.fls.doubleclick.net),(DOMAIN-SUFFIX,pagead.l.doubleclick.net))))))`

### broad-b274e75019df1c8a

New pattern, IP or compiled exception rule

- 目标：clash_block
- 规则：`AND,((DOMAIN-SUFFIX,ebis.ne.jp),(NOT,((OR,((DOMAIN-SUFFIX,ac.ebis.ne.jp),(DOMAIN-SUFFIX,daikoku.ebis.ne.jp))))))`

### broad-6c523422fab73f9b

New pattern, IP or compiled exception rule

- 目标：clash_block
- 规则：`AND,((DOMAIN-SUFFIX,ec-optimizer.com),(NOT,((OR,((DOMAIN-SUFFIX,f-gear.ec-optimizer.com),(DOMAIN-SUFFIX,itoya.ec-optimizer.com))))))`

### broad-73f4833efb623a0d

New pattern, IP or compiled exception rule

- 目标：clash_block
- 规则：`AND,((DOMAIN-SUFFIX,exponea.com),(NOT,((DOMAIN-SUFFIX,public-cis.exponea.com))))`

### broad-e1db30acc1e3fd72

New pattern, IP or compiled exception rule

- 目标：clash_block
- 规则：`AND,((DOMAIN-SUFFIX,first-id.fr),(NOT,((DOMAIN-SUFFIX,gate.first-id.fr))))`

### broad-8841399f5d80aac0

New pattern, IP or compiled exception rule

- 目标：clash_block
- 规则：`AND,((DOMAIN-SUFFIX,gemius.pl),(NOT,((DOMAIN-SUFFIX,str.hit.gemius.pl))))`

### broad-e0598e192eb26a94

New pattern, IP or compiled exception rule

- 目标：clash_block
- 规则：`AND,((DOMAIN-SUFFIX,googleadservices.com),(NOT,((DOMAIN-SUFFIX,www.googleadservices.com))))`

### broad-b8693a084f2a3b03

New pattern, IP or compiled exception rule

- 目标：clash_block
- 规则：`AND,((DOMAIN-SUFFIX,hit.interia.pl),(NOT,((DOMAIN-SUFFIX,ia.hit.interia.pl))))`

### broad-142aa3eb5207738b

New pattern, IP or compiled exception rule

- 目标：clash_block
- 规则：`AND,((DOMAIN-SUFFIX,i2i.jp),(NOT,((DOMAIN-SUFFIX,id.i2i.jp))))`

### broad-0829857953779c41

New pattern, IP or compiled exception rule

- 目标：clash_block
- 规则：`AND,((DOMAIN-SUFFIX,in.treasuredata.com),(NOT,((DOMAIN-SUFFIX,ap01.records.in.treasuredata.com))))`

### broad-cd702354ab05f772

New pattern, IP or compiled exception rule

- 目标：clash_block
- 规则：`AND,((DOMAIN-SUFFIX,inmobi.com),(NOT,((DOMAIN-SUFFIX,cmp.inmobi.com))))`

### broad-104def1d525ddca0

New pattern, IP or compiled exception rule

- 目标：clash_block
- 规则：`AND,((DOMAIN-SUFFIX,jdoqocy.com),(NOT,((DOMAIN-SUFFIX,www.jdoqocy.com))))`

### broad-60ae25d58a379f58

New pattern, IP or compiled exception rule

- 目标：clash_block
- 规则：`AND,((DOMAIN-SUFFIX,link-ag.net),(NOT,((DOMAIN-SUFFIX,cl.link-ag.net))))`

### broad-f15f0dbb8746604d

New pattern, IP or compiled exception rule

- 目标：clash_block
- 规则：`AND,((DOMAIN-SUFFIX,metaffiliation.com),(NOT,((DOMAIN-SUFFIX,action.metaffiliation.com))))`

### broad-e0c9c9e81af625ef

New pattern, IP or compiled exception rule

- 目标：clash_block
- 规则：`AND,((DOMAIN-SUFFIX,mmstat.com),(NOT,((DOMAIN-SUFFIX,log.mmstat.com))))`

### broad-32835fc2cedd03ad

New pattern, IP or compiled exception rule

- 目标：clash_block
- 规则：`AND,((DOMAIN-SUFFIX,nakanohito.jp),(NOT,((OR,((DOMAIN-SUFFIX,cm-beacon.nakanohito.jp),(DOMAIN-SUFFIX,cm-widget.nakanohito.jp),(DOMAIN-SUFFIX,support-beacon.nakanohito.jp),(DOMAIN-SUFFIX,support-widget.nakanohito.jp))))))`

### broad-eb81b7579a2091bd

New pattern, IP or compiled exception rule

- 目标：clash_block
- 规则：`AND,((DOMAIN-SUFFIX,newrelic.com),(NOT,((DOMAIN-SUFFIX,infra-api.newrelic.com))))`

### broad-2b25d914a882db81

New pattern, IP or compiled exception rule

- 目标：clash_block
- 规则：`AND,((DOMAIN-SUFFIX,openx.net),(NOT,((DOMAIN-SUFFIX,nineto5mac-d.openx.net))))`

### broad-f1dcd8474cf034c3

New pattern, IP or compiled exception rule

- 目标：clash_block
- 规则：`AND,((DOMAIN-SUFFIX,optnx.com),(NOT,((DOMAIN-SUFFIX,s.optnx.com))))`

### broad-5557b02562a910fd

New pattern, IP or compiled exception rule

- 目标：clash_block
- 规则：`AND,((DOMAIN-SUFFIX,ownpage.fr),(NOT,((DOMAIN-SUFFIX,redir.ownpage.fr))))`

### broad-39f61c70d7f8bac5

New pattern, IP or compiled exception rule

- 目标：clash_block
- 规则：`AND,((DOMAIN-SUFFIX,peerius.com),(NOT,((DOMAIN-SUFFIX,intersport.peerius.com))))`

### broad-f102bb8678fd512a

New pattern, IP or compiled exception rule

- 目标：clash_block
- 规则：`AND,((DOMAIN-SUFFIX,perfdrive.com),(NOT,((DOMAIN-SUFFIX,validate.perfdrive.com))))`

### broad-c7738351abf0679b

New pattern, IP or compiled exception rule

- 目标：clash_block
- 规则：`AND,((DOMAIN-SUFFIX,redirectingat.com),(NOT,((DOMAIN-SUFFIX,go.redirectingat.com))))`

### broad-6bf03b939cbefa4d

New pattern, IP or compiled exception rule

- 目标：clash_block
- 规则：`AND,((DOMAIN-SUFFIX,researchnow.com),(NOT,((DOMAIN-SUFFIX,surveymyopinion.researchnow.com))))`

### broad-fdfa1506e0a92c83

New pattern, IP or compiled exception rule

- 目标：clash_block
- 规则：`AND,((DOMAIN-SUFFIX,roistat.com),(NOT,((DOMAIN-SUFFIX,stash.roistat.com))))`

### broad-adb7aafb548d7c61

New pattern, IP or compiled exception rule

- 目标：clash_block
- 规则：`AND,((DOMAIN-SUFFIX,rutarget.ru),(NOT,((DOMAIN-SUFFIX,track.rutarget.ru))))`

### broad-706d64193ae1a2ae

New pattern, IP or compiled exception rule

- 目标：clash_block
- 规则：`AND,((DOMAIN-SUFFIX,scarabresearch.com),(NOT,((DOMAIN-SUFFIX,recommender.scarabresearch.com))))`

### broad-646fa5867054cb6f

New pattern, IP or compiled exception rule

- 目标：clash_block
- 规则：`AND,((DOMAIN-SUFFIX,silverpop.com),(NOT,((DOMAIN-SUFFIX,cs.silverpop.com))))`

### broad-99940f646193843f

New pattern, IP or compiled exception rule

- 目标：clash_block
- 规则：`AND,((DOMAIN-SUFFIX,statcounter.com),(NOT,((OR,((DOMAIN-SUFFIX,gs.statcounter.com),(DOMAIN-SUFFIX,www.statcounter.com))))))`

### broad-b1d6d710f67cfc5b

New pattern, IP or compiled exception rule

- 目标：clash_block
- 规则：`AND,((DOMAIN-SUFFIX,targetspot.com),(NOT,((DOMAIN-SUFFIX,radiofrance.targetspot.com))))`

### broad-b7850c4e50e0daa3

New pattern, IP or compiled exception rule

- 目标：clash_block
- 规则：`AND,((DOMAIN-SUFFIX,tealiumiq.com),(NOT,((DOMAIN-SUFFIX,my.tealiumiq.com))))`

### broad-7db13386ff1e6aaa

New pattern, IP or compiled exception rule

- 目标：clash_block
- 规则：`AND,((DOMAIN-SUFFIX,tr.line.me),(NOT,((DOMAIN-SUFFIX,oa.tr.line.me))))`

### broad-7790d1445803f10c

New pattern, IP or compiled exception rule

- 目标：clash_block
- 规则：`AND,((DOMAIN-SUFFIX,treasuredata.com),(NOT,((DOMAIN-SUFFIX,ap01.records.in.treasuredata.com))))`

### broad-8dcb289a91ba18b9

New pattern, IP or compiled exception rule

- 目标：clash_block
- 规则：`AND,((DOMAIN-SUFFIX,valuecommerce.ne.jp),(NOT,((OR,((DOMAIN-SUFFIX,vcentry2.valuecommerce.ne.jp),(DOMAIN-SUFFIX,vcentry3.valuecommerce.ne.jp))))))`

### broad-ec9b9a98377836f2

New pattern, IP or compiled exception rule

- 目标：clash_block
- 规则：`AND,((DOMAIN-SUFFIX,viralize.tv),(NOT,((DOMAIN-SUFFIX,content.viralize.tv))))`

### broad-f145e6a75af3845e

New pattern, IP or compiled exception rule

- 目标：clash_block
- 规则：`AND,((DOMAIN-SUFFIX,webgains.com),(NOT,((DOMAIN-SUFFIX,track.webgains.com))))`

### broad-e02790446bed4471

New pattern, IP or compiled exception rule

- 目标：clash_block
- 规则：`AND,((IP-CIDR,111.20.26.186/32,no-resolve),(NOT,((OR,((DOMAIN-SUFFIX,5471782.fls.doubleclick.net),(DOMAIN-SUFFIX,79423.analytics.edgekey.net),(DOMAIN-SUFFIX,a.sellpoint.net),(DOMAIN-SUFFIX,aax-fe.amazon.co.jp),(DOMAIN-SUFFIX,ac.ebis.ne.jp),(DOMAIN-SUFFIX,acs-m.daraz.com.bd),(DOMAIN-SUFFIX,acs-m.daraz.pk),(DOMAIN-SUFFIX,action.metaffiliation.com),(DOMAIN-SUFFIX,ad.kazakinfo.com),(DOMAIN-SUFFIX,ad.ourgame.com),(DOMAIN-SUFFIX,adblock.adguard.com),(DOMAIN-SUFFIX,admin.dable.io),(DOMAIN-SUFFIX,admin.mailchimp.com),(DOMAIN-SUFFIX,adv.bloop.info),(DOMAIN-SUFFIX,advert.kf5.com),(DOMAIN-SUFFIX,afi-b.com),(DOMAIN-SUFFIX,alllaw.112.2o7.net),(DOMAIN-SUFFIX,analytics.amplitude.com),(DOMAIN-SUFFIX,analytics.cibc.com),(DOMAIN-SUFFIX,anwb.webpower.eu),(DOMAIN-SUFFIX,ap01.records.in.treasuredata.com),(DOMAIN-SUFFIX,api.ads.tvb.com),(DOMAIN-SUFFIX,api.docodoco.jp),(DOMAIN-SUFFIX,api.karte.io),(DOMAIN-SUFFIX,app-advertise.zhihuishu.com),(DOMAIN-SUFFIX,app.adjust.com),(DOMAIN-SUFFIX,app.appsflyer.com),(DOMAIN-SUFFIX,artifactory.appodeal.com),(DOMAIN-SUFFIX,awin1.com),(DOMAIN-SUFFIX,banner.dna.fi),(DOMAIN-SUFFIX,belgium.wolterskluwer.com),(DOMAIN-SUFFIX,c.office.com),(DOMAIN-SUFFIX,captcha.su.baidu.com),(DOMAIN-SUFFIX,catchup.thisisdax.com),(DOMAIN-SUFFIX,cbsi.map.fastly.net),(DOMAIN-SUFFIX,cdn.atmedia.hu),(DOMAIN-SUFFIX,cdn.datatables.net),(DOMAIN-SUFFIX,cdn.duurzaam.greenchoice.nl),(DOMAIN-SUFFIX,cdn.rozetka.com.ua),(DOMAIN-SUFFIX,chaturbate.com),(DOMAIN-SUFFIX,cindyholbrook.lpages.co),(DOMAIN-SUFFIX,citiintl.122.2o7.net),(DOMAIN-SUFFIX,cj.dotomi.com),(DOMAIN-SUFFIX,cl.link-ag.net),(DOMAIN-SUFFIX,classliving.lpages.co),(DOMAIN-SUFFIX,click.appcast.io),(DOMAIN-SUFFIX,click.avs.io),(DOMAIN-SUFFIX,click.cptrack.de),(DOMAIN-SUFFIX,click.simba.taobao.com),(DOMAIN-SUFFIX,click.trafficguard.ai),(DOMAIN-SUFFIX,click.virt.exacttarget.com),(DOMAIN-SUFFIX,clickattr.wayup.com),(DOMAIN-SUFFIX,cm-beacon.nakanohito.jp),(DOMAIN-SUFFIX,cm-widget.nakanohito.jp),(DOMAIN-SUFFIX,cmp.inmobi.com),(DOMAIN-SUFFIX,cmp.osano.com),(DOMAIN-SUFFIX,content.ingbank.pl),(DOMAIN-SUFFIX,content.viralize.tv),(DOMAIN-SUFFIX,crm-cdn.peek-cloppenburg.com),(DOMAIN-SUFFIX,cs.silverpop.com),(DOMAIN-SUFFIX,cutcaptcha.com),(DOMAIN-SUFFIX,daikoku.ebis.ne.jp),(DOMAIN-SUFFIX,data.digital.costco.ca),(DOMAIN-SUFFIX,data.digital.costco.com),(DOMAIN-SUFFIX,data.email.premierleague.com),(DOMAIN-SUFFIX,data.notify.macys.com),(DOMAIN-SUFFIX,data.orders.costco.ca),(DOMAIN-SUFFIX,data.orders.costco.com),(DOMAIN-SUFFIX,data.promo.timhortons.ca),(DOMAIN-SUFFIX,developers.google.com),(DOMAIN-SUFFIX,download.adguard.com),(DOMAIN-SUFFIX,e.customeriomail.com),(DOMAIN-SUFFIX,email.awscloud.com),(DOMAIN-SUFFIX,email.elitedangerous.com),(DOMAIN-SUFFIX,emails.educause.edu),(DOMAIN-SUFFIX,f-gear.ec-optimizer.com),(DOMAIN-SUFFIX,feed.adrelayer.com),(DOMAIN-SUFFIX,forum.notebookreview.com),(DOMAIN-SUFFIX,gate.first-id.fr),(DOMAIN-SUFFIX,get.neofinancial.com),(DOMAIN-SUFFIX,go.adjust.com),(DOMAIN-SUFFIX,go.redirectingat.com),(DOMAIN-SUFFIX,go.scorptec.com.au),(DOMAIN-SUFFIX,goto.target.com),(DOMAIN-SUFFIX,goto.walmart.com),(DOMAIN-SUFFIX,grp07.ias.rakuten.co.jp),(DOMAIN-SUFFIX,gs.statcounter.com),(DOMAIN-SUFFIX,hb.afl.rakuten.co.jp),(DOMAIN-SUFFIX,health.halodoc.com),(DOMAIN-SUFFIX,hidive.com),(DOMAIN-SUFFIX,home.focusatwill.com),(DOMAIN-SUFFIX,href.li),(DOMAIN-SUFFIX,ia.hit.interia.pl),(DOMAIN-SUFFIX,id.i2i.jp),(DOMAIN-SUFFIX,img.ads.tvb.com),(DOMAIN-SUFFIX,infra-api.newrelic.com),(DOMAIN-SUFFIX,injections.adguard.org),(DOMAIN-SUFFIX,intersport.peerius.com),(DOMAIN-SUFFIX,itoya.ec-optimizer.com),(DOMAIN-SUFFIX,js.monitor.azure.com),(DOMAIN-SUFFIX,learn.khanacademy.org),(DOMAIN-SUFFIX,link.meet5.net),(DOMAIN-SUFFIX,link.morningbrew.com),(DOMAIN-SUFFIX,link.sylikes.com),(DOMAIN-SUFFIX,linka.page),(DOMAIN-SUFFIX,links.e.theatlantic.com),(DOMAIN-SUFFIX,links.getblueshift.com),(DOMAIN-SUFFIX,local.adguard.org),(DOMAIN-SUFFIX,log.mmstat.com),(DOMAIN-SUFFIX,logentries.com),(DOMAIN-SUFFIX,login.gaijin.net),(DOMAIN-SUFFIX,login.sendpulse.com),(DOMAIN-SUFFIX,ma135-r.analytics.edgekey.net),(DOMAIN-SUFFIX,manwa.me),(DOMAIN-SUFFIX,marketing.net.idealo-partner.com),(DOMAIN-SUFFIX,media-consumer365.desigual.com),(DOMAIN-SUFFIX,my.tealiumiq.com),(DOMAIN-SUFFIX,netatmo.commander1.com),(DOMAIN-SUFFIX,news.warhammer.com),(DOMAIN-SUFFIX,nineto5mac-d.openx.net),(DOMAIN-SUFFIX,oa.tr.line.me),(DOMAIN-SUFFIX,obituaries.startribune.com),(DOMAIN-SUFFIX,obituaries.therecord.com),(DOMAIN-SUFFIX,obituaries.thestar.com),(DOMAIN-SUFFIX,obituaries.toacorn.com),(DOMAIN-SUFFIX,official.paymaya.com),(DOMAIN-SUFFIX,om-ssl.consorsbank.de),(DOMAIN-SUFFIX,omniture.walmart.com),(DOMAIN-SUFFIX,omsc.kpn.com),(DOMAIN-SUFFIX,oneline.nextday.media),(DOMAIN-SUFFIX,onl.bz),(DOMAIN-SUFFIX,pagead.l.doubleclick.net),(DOMAIN-SUFFIX,partner.everydays.de),(DOMAIN-SUFFIX,partner.o2online.de),(DOMAIN-SUFFIX,pgpartner.com),(DOMAIN-SUFFIX,pics.porn300.com),(DOMAIN-SUFFIX,prod.impartner.live),(DOMAIN-SUFFIX,promo.gramedia.com),(DOMAIN-SUFFIX,proto2ad.durasite.net),(DOMAIN-SUFFIX,pt.afl.rakuten.co.jp),(DOMAIN-SUFFIX,public-cis.exponea.com),(DOMAIN-SUFFIX,puma.112.2o7.net),(DOMAIN-SUFFIX,puzzles-games-api.gp-prod.conde.digital),(DOMAIN-SUFFIX,px.a8.net),(DOMAIN-SUFFIX,radiofrance.targetspot.com),(DOMAIN-SUFFIX,rd.bizrate.com),(DOMAIN-SUFFIX,recommender.scarabresearch.com),(DOMAIN-SUFFIX,redir.ownpage.fr),(DOMAIN-SUFFIX,redirect.appmetrica.yandex.com),(DOMAIN-SUFFIX,redirect.disqus.com),(DOMAIN-SUFFIX,ref.rbauction.com),(DOMAIN-SUFFIX,refer.discover.com),(DOMAIN-SUFFIX,remembering.ca),(DOMAIN-SUFFIX,reports.adguard.com),(DOMAIN-SUFFIX,res.ads.nicovideo.jp),(DOMAIN-SUFFIX,s.bluecore.com),(DOMAIN-SUFFIX,s.optnx.com),(DOMAIN-SUFFIX,s1.wp.com),(DOMAIN-SUFFIX,sax.sina.com.cn),(DOMAIN-SUFFIX,sbs.demdex.net),(DOMAIN-SUFFIX,secureimage.securedataimages.com),(DOMAIN-SUFFIX,sedge.nfl.com),(DOMAIN-SUFFIX,sgqcvfjvr.onet.pl),(DOMAIN-SUFFIX,smtp.focusgroupresearch.com),(DOMAIN-SUFFIX,sobot.com),(DOMAIN-SUFFIX,spartaindependent.com),(DOMAIN-SUFFIX,ssai.aniview.com),(DOMAIN-SUFFIX,stash.roistat.com),(DOMAIN-SUFFIX,stats.britishbaseball.org.uk),(DOMAIN-SUFFIX,str.hit.gemius.pl),(DOMAIN-SUFFIX,support-beacon.nakanohito.jp),(DOMAIN-SUFFIX,support-widget.nakanohito.jp),(DOMAIN-SUFFIX,surveymyopinion.researchnow.com),(DOMAIN-SUFFIX,swasc.homedepot.com),(DOMAIN-SUFFIX,tags.crwdcntrl.net),(DOMAIN-SUFFIX,taiga.maven.io),(DOMAIN-SUFFIX,tlh.gedidigital.it),(DOMAIN-SUFFIX,tms.capitalone.com),(DOMAIN-SUFFIX,torimochi.line-apps.com),(DOMAIN-SUFFIX,tr.rdrtr.com),(DOMAIN-SUFFIX,track.rutarget.ru),(DOMAIN-SUFFIX,track.webgains.com),(DOMAIN-SUFFIX,trk.ecomm.lenovo.com),(DOMAIN-SUFFIX,unsubscribe.email.premierleague.com),(DOMAIN-SUFFIX,unsubscribe.lhinsights.com),(DOMAIN-SUFFIX,used.ca),(DOMAIN-SUFFIX,validate.perfdrive.com),(DOMAIN-SUFFIX,vcentry2.valuecommerce.ne.jp),(DOMAIN-SUFFIX,vcentry3.valuecommerce.ne.jp),(DOMAIN-SUFFIX,vitacost.122.2o7.net),(DOMAIN-SUFFIX,wan.douyu.com),(DOMAIN-SUFFIX,webstatic.nero.com),(DOMAIN-SUFFIX,www.datadoghq-browser-agent.com),(DOMAIN-SUFFIX,www.dogpile.com),(DOMAIN-SUFFIX,www.googleadservices.com),(DOMAIN-SUFFIX,www.jdoqocy.com),(DOMAIN-SUFFIX,www.statcounter.com),(DOMAIN-SUFFIX,wwwimage-tve.cbsstatic.com),(DOMAIN-SUFFIX,x2.ifengimg.com))))))`

### broad-6819f5e0d7566506

New pattern, IP or compiled exception rule

- 目标：clash_block
- 规则：`AND,((IP-CIDR,112.84.130.73/32,no-resolve),(NOT,((OR,((DOMAIN-SUFFIX,5471782.fls.doubleclick.net),(DOMAIN-SUFFIX,79423.analytics.edgekey.net),(DOMAIN-SUFFIX,a.sellpoint.net),(DOMAIN-SUFFIX,aax-fe.amazon.co.jp),(DOMAIN-SUFFIX,ac.ebis.ne.jp),(DOMAIN-SUFFIX,acs-m.daraz.com.bd),(DOMAIN-SUFFIX,acs-m.daraz.pk),(DOMAIN-SUFFIX,action.metaffiliation.com),(DOMAIN-SUFFIX,ad.kazakinfo.com),(DOMAIN-SUFFIX,ad.ourgame.com),(DOMAIN-SUFFIX,adblock.adguard.com),(DOMAIN-SUFFIX,admin.dable.io),(DOMAIN-SUFFIX,admin.mailchimp.com),(DOMAIN-SUFFIX,adv.bloop.info),(DOMAIN-SUFFIX,advert.kf5.com),(DOMAIN-SUFFIX,afi-b.com),(DOMAIN-SUFFIX,alllaw.112.2o7.net),(DOMAIN-SUFFIX,analytics.amplitude.com),(DOMAIN-SUFFIX,analytics.cibc.com),(DOMAIN-SUFFIX,anwb.webpower.eu),(DOMAIN-SUFFIX,ap01.records.in.treasuredata.com),(DOMAIN-SUFFIX,api.ads.tvb.com),(DOMAIN-SUFFIX,api.docodoco.jp),(DOMAIN-SUFFIX,api.karte.io),(DOMAIN-SUFFIX,app-advertise.zhihuishu.com),(DOMAIN-SUFFIX,app.adjust.com),(DOMAIN-SUFFIX,app.appsflyer.com),(DOMAIN-SUFFIX,artifactory.appodeal.com),(DOMAIN-SUFFIX,awin1.com),(DOMAIN-SUFFIX,banner.dna.fi),(DOMAIN-SUFFIX,belgium.wolterskluwer.com),(DOMAIN-SUFFIX,c.office.com),(DOMAIN-SUFFIX,captcha.su.baidu.com),(DOMAIN-SUFFIX,catchup.thisisdax.com),(DOMAIN-SUFFIX,cbsi.map.fastly.net),(DOMAIN-SUFFIX,cdn.atmedia.hu),(DOMAIN-SUFFIX,cdn.datatables.net),(DOMAIN-SUFFIX,cdn.duurzaam.greenchoice.nl),(DOMAIN-SUFFIX,cdn.rozetka.com.ua),(DOMAIN-SUFFIX,chaturbate.com),(DOMAIN-SUFFIX,cindyholbrook.lpages.co),(DOMAIN-SUFFIX,citiintl.122.2o7.net),(DOMAIN-SUFFIX,cj.dotomi.com),(DOMAIN-SUFFIX,cl.link-ag.net),(DOMAIN-SUFFIX,classliving.lpages.co),(DOMAIN-SUFFIX,click.appcast.io),(DOMAIN-SUFFIX,click.avs.io),(DOMAIN-SUFFIX,click.cptrack.de),(DOMAIN-SUFFIX,click.simba.taobao.com),(DOMAIN-SUFFIX,click.trafficguard.ai),(DOMAIN-SUFFIX,click.virt.exacttarget.com),(DOMAIN-SUFFIX,clickattr.wayup.com),(DOMAIN-SUFFIX,cm-beacon.nakanohito.jp),(DOMAIN-SUFFIX,cm-widget.nakanohito.jp),(DOMAIN-SUFFIX,cmp.inmobi.com),(DOMAIN-SUFFIX,cmp.osano.com),(DOMAIN-SUFFIX,content.ingbank.pl),(DOMAIN-SUFFIX,content.viralize.tv),(DOMAIN-SUFFIX,crm-cdn.peek-cloppenburg.com),(DOMAIN-SUFFIX,cs.silverpop.com),(DOMAIN-SUFFIX,cutcaptcha.com),(DOMAIN-SUFFIX,daikoku.ebis.ne.jp),(DOMAIN-SUFFIX,data.digital.costco.ca),(DOMAIN-SUFFIX,data.digital.costco.com),(DOMAIN-SUFFIX,data.email.premierleague.com),(DOMAIN-SUFFIX,data.notify.macys.com),(DOMAIN-SUFFIX,data.orders.costco.ca),(DOMAIN-SUFFIX,data.orders.costco.com),(DOMAIN-SUFFIX,data.promo.timhortons.ca),(DOMAIN-SUFFIX,developers.google.com),(DOMAIN-SUFFIX,download.adguard.com),(DOMAIN-SUFFIX,e.customeriomail.com),(DOMAIN-SUFFIX,email.awscloud.com),(DOMAIN-SUFFIX,email.elitedangerous.com),(DOMAIN-SUFFIX,emails.educause.edu),(DOMAIN-SUFFIX,f-gear.ec-optimizer.com),(DOMAIN-SUFFIX,feed.adrelayer.com),(DOMAIN-SUFFIX,forum.notebookreview.com),(DOMAIN-SUFFIX,gate.first-id.fr),(DOMAIN-SUFFIX,get.neofinancial.com),(DOMAIN-SUFFIX,go.adjust.com),(DOMAIN-SUFFIX,go.redirectingat.com),(DOMAIN-SUFFIX,go.scorptec.com.au),(DOMAIN-SUFFIX,goto.target.com),(DOMAIN-SUFFIX,goto.walmart.com),(DOMAIN-SUFFIX,grp07.ias.rakuten.co.jp),(DOMAIN-SUFFIX,gs.statcounter.com),(DOMAIN-SUFFIX,hb.afl.rakuten.co.jp),(DOMAIN-SUFFIX,health.halodoc.com),(DOMAIN-SUFFIX,hidive.com),(DOMAIN-SUFFIX,home.focusatwill.com),(DOMAIN-SUFFIX,href.li),(DOMAIN-SUFFIX,ia.hit.interia.pl),(DOMAIN-SUFFIX,id.i2i.jp),(DOMAIN-SUFFIX,img.ads.tvb.com),(DOMAIN-SUFFIX,infra-api.newrelic.com),(DOMAIN-SUFFIX,injections.adguard.org),(DOMAIN-SUFFIX,intersport.peerius.com),(DOMAIN-SUFFIX,itoya.ec-optimizer.com),(DOMAIN-SUFFIX,js.monitor.azure.com),(DOMAIN-SUFFIX,learn.khanacademy.org),(DOMAIN-SUFFIX,link.meet5.net),(DOMAIN-SUFFIX,link.morningbrew.com),(DOMAIN-SUFFIX,link.sylikes.com),(DOMAIN-SUFFIX,linka.page),(DOMAIN-SUFFIX,links.e.theatlantic.com),(DOMAIN-SUFFIX,links.getblueshift.com),(DOMAIN-SUFFIX,local.adguard.org),(DOMAIN-SUFFIX,log.mmstat.com),(DOMAIN-SUFFIX,logentries.com),(DOMAIN-SUFFIX,login.gaijin.net),(DOMAIN-SUFFIX,login.sendpulse.com),(DOMAIN-SUFFIX,ma135-r.analytics.edgekey.net),(DOMAIN-SUFFIX,manwa.me),(DOMAIN-SUFFIX,marketing.net.idealo-partner.com),(DOMAIN-SUFFIX,media-consumer365.desigual.com),(DOMAIN-SUFFIX,my.tealiumiq.com),(DOMAIN-SUFFIX,netatmo.commander1.com),(DOMAIN-SUFFIX,news.warhammer.com),(DOMAIN-SUFFIX,nineto5mac-d.openx.net),(DOMAIN-SUFFIX,oa.tr.line.me),(DOMAIN-SUFFIX,obituaries.startribune.com),(DOMAIN-SUFFIX,obituaries.therecord.com),(DOMAIN-SUFFIX,obituaries.thestar.com),(DOMAIN-SUFFIX,obituaries.toacorn.com),(DOMAIN-SUFFIX,official.paymaya.com),(DOMAIN-SUFFIX,om-ssl.consorsbank.de),(DOMAIN-SUFFIX,omniture.walmart.com),(DOMAIN-SUFFIX,omsc.kpn.com),(DOMAIN-SUFFIX,oneline.nextday.media),(DOMAIN-SUFFIX,onl.bz),(DOMAIN-SUFFIX,pagead.l.doubleclick.net),(DOMAIN-SUFFIX,partner.everydays.de),(DOMAIN-SUFFIX,partner.o2online.de),(DOMAIN-SUFFIX,pgpartner.com),(DOMAIN-SUFFIX,pics.porn300.com),(DOMAIN-SUFFIX,prod.impartner.live),(DOMAIN-SUFFIX,promo.gramedia.com),(DOMAIN-SUFFIX,proto2ad.durasite.net),(DOMAIN-SUFFIX,pt.afl.rakuten.co.jp),(DOMAIN-SUFFIX,public-cis.exponea.com),(DOMAIN-SUFFIX,puma.112.2o7.net),(DOMAIN-SUFFIX,puzzles-games-api.gp-prod.conde.digital),(DOMAIN-SUFFIX,px.a8.net),(DOMAIN-SUFFIX,radiofrance.targetspot.com),(DOMAIN-SUFFIX,rd.bizrate.com),(DOMAIN-SUFFIX,recommender.scarabresearch.com),(DOMAIN-SUFFIX,redir.ownpage.fr),(DOMAIN-SUFFIX,redirect.appmetrica.yandex.com),(DOMAIN-SUFFIX,redirect.disqus.com),(DOMAIN-SUFFIX,ref.rbauction.com),(DOMAIN-SUFFIX,refer.discover.com),(DOMAIN-SUFFIX,remembering.ca),(DOMAIN-SUFFIX,reports.adguard.com),(DOMAIN-SUFFIX,res.ads.nicovideo.jp),(DOMAIN-SUFFIX,s.bluecore.com),(DOMAIN-SUFFIX,s.optnx.com),(DOMAIN-SUFFIX,s1.wp.com),(DOMAIN-SUFFIX,sax.sina.com.cn),(DOMAIN-SUFFIX,sbs.demdex.net),(DOMAIN-SUFFIX,secureimage.securedataimages.com),(DOMAIN-SUFFIX,sedge.nfl.com),(DOMAIN-SUFFIX,sgqcvfjvr.onet.pl),(DOMAIN-SUFFIX,smtp.focusgroupresearch.com),(DOMAIN-SUFFIX,sobot.com),(DOMAIN-SUFFIX,spartaindependent.com),(DOMAIN-SUFFIX,ssai.aniview.com),(DOMAIN-SUFFIX,stash.roistat.com),(DOMAIN-SUFFIX,stats.britishbaseball.org.uk),(DOMAIN-SUFFIX,str.hit.gemius.pl),(DOMAIN-SUFFIX,support-beacon.nakanohito.jp),(DOMAIN-SUFFIX,support-widget.nakanohito.jp),(DOMAIN-SUFFIX,surveymyopinion.researchnow.com),(DOMAIN-SUFFIX,swasc.homedepot.com),(DOMAIN-SUFFIX,tags.crwdcntrl.net),(DOMAIN-SUFFIX,taiga.maven.io),(DOMAIN-SUFFIX,tlh.gedidigital.it),(DOMAIN-SUFFIX,tms.capitalone.com),(DOMAIN-SUFFIX,torimochi.line-apps.com),(DOMAIN-SUFFIX,tr.rdrtr.com),(DOMAIN-SUFFIX,track.rutarget.ru),(DOMAIN-SUFFIX,track.webgains.com),(DOMAIN-SUFFIX,trk.ecomm.lenovo.com),(DOMAIN-SUFFIX,unsubscribe.email.premierleague.com),(DOMAIN-SUFFIX,unsubscribe.lhinsights.com),(DOMAIN-SUFFIX,used.ca),(DOMAIN-SUFFIX,validate.perfdrive.com),(DOMAIN-SUFFIX,vcentry2.valuecommerce.ne.jp),(DOMAIN-SUFFIX,vcentry3.valuecommerce.ne.jp),(DOMAIN-SUFFIX,vitacost.122.2o7.net),(DOMAIN-SUFFIX,wan.douyu.com),(DOMAIN-SUFFIX,webstatic.nero.com),(DOMAIN-SUFFIX,www.datadoghq-browser-agent.com),(DOMAIN-SUFFIX,www.dogpile.com),(DOMAIN-SUFFIX,www.googleadservices.com),(DOMAIN-SUFFIX,www.jdoqocy.com),(DOMAIN-SUFFIX,www.statcounter.com),(DOMAIN-SUFFIX,wwwimage-tve.cbsstatic.com),(DOMAIN-SUFFIX,x2.ifengimg.com))))))`

### broad-a3eedbb6c0194f10

New pattern, IP or compiled exception rule

- 目标：clash_block
- 规则：`AND,((IP-CIDR,116.142.251.100/32,no-resolve),(NOT,((OR,((DOMAIN-SUFFIX,5471782.fls.doubleclick.net),(DOMAIN-SUFFIX,79423.analytics.edgekey.net),(DOMAIN-SUFFIX,a.sellpoint.net),(DOMAIN-SUFFIX,aax-fe.amazon.co.jp),(DOMAIN-SUFFIX,ac.ebis.ne.jp),(DOMAIN-SUFFIX,acs-m.daraz.com.bd),(DOMAIN-SUFFIX,acs-m.daraz.pk),(DOMAIN-SUFFIX,action.metaffiliation.com),(DOMAIN-SUFFIX,ad.kazakinfo.com),(DOMAIN-SUFFIX,ad.ourgame.com),(DOMAIN-SUFFIX,adblock.adguard.com),(DOMAIN-SUFFIX,admin.dable.io),(DOMAIN-SUFFIX,admin.mailchimp.com),(DOMAIN-SUFFIX,adv.bloop.info),(DOMAIN-SUFFIX,advert.kf5.com),(DOMAIN-SUFFIX,afi-b.com),(DOMAIN-SUFFIX,alllaw.112.2o7.net),(DOMAIN-SUFFIX,analytics.amplitude.com),(DOMAIN-SUFFIX,analytics.cibc.com),(DOMAIN-SUFFIX,anwb.webpower.eu),(DOMAIN-SUFFIX,ap01.records.in.treasuredata.com),(DOMAIN-SUFFIX,api.ads.tvb.com),(DOMAIN-SUFFIX,api.docodoco.jp),(DOMAIN-SUFFIX,api.karte.io),(DOMAIN-SUFFIX,app-advertise.zhihuishu.com),(DOMAIN-SUFFIX,app.adjust.com),(DOMAIN-SUFFIX,app.appsflyer.com),(DOMAIN-SUFFIX,artifactory.appodeal.com),(DOMAIN-SUFFIX,awin1.com),(DOMAIN-SUFFIX,banner.dna.fi),(DOMAIN-SUFFIX,belgium.wolterskluwer.com),(DOMAIN-SUFFIX,c.office.com),(DOMAIN-SUFFIX,captcha.su.baidu.com),(DOMAIN-SUFFIX,catchup.thisisdax.com),(DOMAIN-SUFFIX,cbsi.map.fastly.net),(DOMAIN-SUFFIX,cdn.atmedia.hu),(DOMAIN-SUFFIX,cdn.datatables.net),(DOMAIN-SUFFIX,cdn.duurzaam.greenchoice.nl),(DOMAIN-SUFFIX,cdn.rozetka.com.ua),(DOMAIN-SUFFIX,chaturbate.com),(DOMAIN-SUFFIX,cindyholbrook.lpages.co),(DOMAIN-SUFFIX,citiintl.122.2o7.net),(DOMAIN-SUFFIX,cj.dotomi.com),(DOMAIN-SUFFIX,cl.link-ag.net),(DOMAIN-SUFFIX,classliving.lpages.co),(DOMAIN-SUFFIX,click.appcast.io),(DOMAIN-SUFFIX,click.avs.io),(DOMAIN-SUFFIX,click.cptrack.de),(DOMAIN-SUFFIX,click.simba.taobao.com),(DOMAIN-SUFFIX,click.trafficguard.ai),(DOMAIN-SUFFIX,click.virt.exacttarget.com),(DOMAIN-SUFFIX,clickattr.wayup.com),(DOMAIN-SUFFIX,cm-beacon.nakanohito.jp),(DOMAIN-SUFFIX,cm-widget.nakanohito.jp),(DOMAIN-SUFFIX,cmp.inmobi.com),(DOMAIN-SUFFIX,cmp.osano.com),(DOMAIN-SUFFIX,content.ingbank.pl),(DOMAIN-SUFFIX,content.viralize.tv),(DOMAIN-SUFFIX,crm-cdn.peek-cloppenburg.com),(DOMAIN-SUFFIX,cs.silverpop.com),(DOMAIN-SUFFIX,cutcaptcha.com),(DOMAIN-SUFFIX,daikoku.ebis.ne.jp),(DOMAIN-SUFFIX,data.digital.costco.ca),(DOMAIN-SUFFIX,data.digital.costco.com),(DOMAIN-SUFFIX,data.email.premierleague.com),(DOMAIN-SUFFIX,data.notify.macys.com),(DOMAIN-SUFFIX,data.orders.costco.ca),(DOMAIN-SUFFIX,data.orders.costco.com),(DOMAIN-SUFFIX,data.promo.timhortons.ca),(DOMAIN-SUFFIX,developers.google.com),(DOMAIN-SUFFIX,download.adguard.com),(DOMAIN-SUFFIX,e.customeriomail.com),(DOMAIN-SUFFIX,email.awscloud.com),(DOMAIN-SUFFIX,email.elitedangerous.com),(DOMAIN-SUFFIX,emails.educause.edu),(DOMAIN-SUFFIX,f-gear.ec-optimizer.com),(DOMAIN-SUFFIX,feed.adrelayer.com),(DOMAIN-SUFFIX,forum.notebookreview.com),(DOMAIN-SUFFIX,gate.first-id.fr),(DOMAIN-SUFFIX,get.neofinancial.com),(DOMAIN-SUFFIX,go.adjust.com),(DOMAIN-SUFFIX,go.redirectingat.com),(DOMAIN-SUFFIX,go.scorptec.com.au),(DOMAIN-SUFFIX,goto.target.com),(DOMAIN-SUFFIX,goto.walmart.com),(DOMAIN-SUFFIX,grp07.ias.rakuten.co.jp),(DOMAIN-SUFFIX,gs.statcounter.com),(DOMAIN-SUFFIX,hb.afl.rakuten.co.jp),(DOMAIN-SUFFIX,health.halodoc.com),(DOMAIN-SUFFIX,hidive.com),(DOMAIN-SUFFIX,home.focusatwill.com),(DOMAIN-SUFFIX,href.li),(DOMAIN-SUFFIX,ia.hit.interia.pl),(DOMAIN-SUFFIX,id.i2i.jp),(DOMAIN-SUFFIX,img.ads.tvb.com),(DOMAIN-SUFFIX,infra-api.newrelic.com),(DOMAIN-SUFFIX,injections.adguard.org),(DOMAIN-SUFFIX,intersport.peerius.com),(DOMAIN-SUFFIX,itoya.ec-optimizer.com),(DOMAIN-SUFFIX,js.monitor.azure.com),(DOMAIN-SUFFIX,learn.khanacademy.org),(DOMAIN-SUFFIX,link.meet5.net),(DOMAIN-SUFFIX,link.morningbrew.com),(DOMAIN-SUFFIX,link.sylikes.com),(DOMAIN-SUFFIX,linka.page),(DOMAIN-SUFFIX,links.e.theatlantic.com),(DOMAIN-SUFFIX,links.getblueshift.com),(DOMAIN-SUFFIX,local.adguard.org),(DOMAIN-SUFFIX,log.mmstat.com),(DOMAIN-SUFFIX,logentries.com),(DOMAIN-SUFFIX,login.gaijin.net),(DOMAIN-SUFFIX,login.sendpulse.com),(DOMAIN-SUFFIX,ma135-r.analytics.edgekey.net),(DOMAIN-SUFFIX,manwa.me),(DOMAIN-SUFFIX,marketing.net.idealo-partner.com),(DOMAIN-SUFFIX,media-consumer365.desigual.com),(DOMAIN-SUFFIX,my.tealiumiq.com),(DOMAIN-SUFFIX,netatmo.commander1.com),(DOMAIN-SUFFIX,news.warhammer.com),(DOMAIN-SUFFIX,nineto5mac-d.openx.net),(DOMAIN-SUFFIX,oa.tr.line.me),(DOMAIN-SUFFIX,obituaries.startribune.com),(DOMAIN-SUFFIX,obituaries.therecord.com),(DOMAIN-SUFFIX,obituaries.thestar.com),(DOMAIN-SUFFIX,obituaries.toacorn.com),(DOMAIN-SUFFIX,official.paymaya.com),(DOMAIN-SUFFIX,om-ssl.consorsbank.de),(DOMAIN-SUFFIX,omniture.walmart.com),(DOMAIN-SUFFIX,omsc.kpn.com),(DOMAIN-SUFFIX,oneline.nextday.media),(DOMAIN-SUFFIX,onl.bz),(DOMAIN-SUFFIX,pagead.l.doubleclick.net),(DOMAIN-SUFFIX,partner.everydays.de),(DOMAIN-SUFFIX,partner.o2online.de),(DOMAIN-SUFFIX,pgpartner.com),(DOMAIN-SUFFIX,pics.porn300.com),(DOMAIN-SUFFIX,prod.impartner.live),(DOMAIN-SUFFIX,promo.gramedia.com),(DOMAIN-SUFFIX,proto2ad.durasite.net),(DOMAIN-SUFFIX,pt.afl.rakuten.co.jp),(DOMAIN-SUFFIX,public-cis.exponea.com),(DOMAIN-SUFFIX,puma.112.2o7.net),(DOMAIN-SUFFIX,puzzles-games-api.gp-prod.conde.digital),(DOMAIN-SUFFIX,px.a8.net),(DOMAIN-SUFFIX,radiofrance.targetspot.com),(DOMAIN-SUFFIX,rd.bizrate.com),(DOMAIN-SUFFIX,recommender.scarabresearch.com),(DOMAIN-SUFFIX,redir.ownpage.fr),(DOMAIN-SUFFIX,redirect.appmetrica.yandex.com),(DOMAIN-SUFFIX,redirect.disqus.com),(DOMAIN-SUFFIX,ref.rbauction.com),(DOMAIN-SUFFIX,refer.discover.com),(DOMAIN-SUFFIX,remembering.ca),(DOMAIN-SUFFIX,reports.adguard.com),(DOMAIN-SUFFIX,res.ads.nicovideo.jp),(DOMAIN-SUFFIX,s.bluecore.com),(DOMAIN-SUFFIX,s.optnx.com),(DOMAIN-SUFFIX,s1.wp.com),(DOMAIN-SUFFIX,sax.sina.com.cn),(DOMAIN-SUFFIX,sbs.demdex.net),(DOMAIN-SUFFIX,secureimage.securedataimages.com),(DOMAIN-SUFFIX,sedge.nfl.com),(DOMAIN-SUFFIX,sgqcvfjvr.onet.pl),(DOMAIN-SUFFIX,smtp.focusgroupresearch.com),(DOMAIN-SUFFIX,sobot.com),(DOMAIN-SUFFIX,spartaindependent.com),(DOMAIN-SUFFIX,ssai.aniview.com),(DOMAIN-SUFFIX,stash.roistat.com),(DOMAIN-SUFFIX,stats.britishbaseball.org.uk),(DOMAIN-SUFFIX,str.hit.gemius.pl),(DOMAIN-SUFFIX,support-beacon.nakanohito.jp),(DOMAIN-SUFFIX,support-widget.nakanohito.jp),(DOMAIN-SUFFIX,surveymyopinion.researchnow.com),(DOMAIN-SUFFIX,swasc.homedepot.com),(DOMAIN-SUFFIX,tags.crwdcntrl.net),(DOMAIN-SUFFIX,taiga.maven.io),(DOMAIN-SUFFIX,tlh.gedidigital.it),(DOMAIN-SUFFIX,tms.capitalone.com),(DOMAIN-SUFFIX,torimochi.line-apps.com),(DOMAIN-SUFFIX,tr.rdrtr.com),(DOMAIN-SUFFIX,track.rutarget.ru),(DOMAIN-SUFFIX,track.webgains.com),(DOMAIN-SUFFIX,trk.ecomm.lenovo.com),(DOMAIN-SUFFIX,unsubscribe.email.premierleague.com),(DOMAIN-SUFFIX,unsubscribe.lhinsights.com),(DOMAIN-SUFFIX,used.ca),(DOMAIN-SUFFIX,validate.perfdrive.com),(DOMAIN-SUFFIX,vcentry2.valuecommerce.ne.jp),(DOMAIN-SUFFIX,vcentry3.valuecommerce.ne.jp),(DOMAIN-SUFFIX,vitacost.122.2o7.net),(DOMAIN-SUFFIX,wan.douyu.com),(DOMAIN-SUFFIX,webstatic.nero.com),(DOMAIN-SUFFIX,www.datadoghq-browser-agent.com),(DOMAIN-SUFFIX,www.dogpile.com),(DOMAIN-SUFFIX,www.googleadservices.com),(DOMAIN-SUFFIX,www.jdoqocy.com),(DOMAIN-SUFFIX,www.statcounter.com),(DOMAIN-SUFFIX,wwwimage-tve.cbsstatic.com),(DOMAIN-SUFFIX,x2.ifengimg.com))))))`

### broad-0bafbde3737abddc

New pattern, IP or compiled exception rule

- 目标：clash_block
- 规则：`AND,((IP-CIDR,116.177.251.215/32,no-resolve),(NOT,((OR,((DOMAIN-SUFFIX,5471782.fls.doubleclick.net),(DOMAIN-SUFFIX,79423.analytics.edgekey.net),(DOMAIN-SUFFIX,a.sellpoint.net),(DOMAIN-SUFFIX,aax-fe.amazon.co.jp),(DOMAIN-SUFFIX,ac.ebis.ne.jp),(DOMAIN-SUFFIX,acs-m.daraz.com.bd),(DOMAIN-SUFFIX,acs-m.daraz.pk),(DOMAIN-SUFFIX,action.metaffiliation.com),(DOMAIN-SUFFIX,ad.kazakinfo.com),(DOMAIN-SUFFIX,ad.ourgame.com),(DOMAIN-SUFFIX,adblock.adguard.com),(DOMAIN-SUFFIX,admin.dable.io),(DOMAIN-SUFFIX,admin.mailchimp.com),(DOMAIN-SUFFIX,adv.bloop.info),(DOMAIN-SUFFIX,advert.kf5.com),(DOMAIN-SUFFIX,afi-b.com),(DOMAIN-SUFFIX,alllaw.112.2o7.net),(DOMAIN-SUFFIX,analytics.amplitude.com),(DOMAIN-SUFFIX,analytics.cibc.com),(DOMAIN-SUFFIX,anwb.webpower.eu),(DOMAIN-SUFFIX,ap01.records.in.treasuredata.com),(DOMAIN-SUFFIX,api.ads.tvb.com),(DOMAIN-SUFFIX,api.docodoco.jp),(DOMAIN-SUFFIX,api.karte.io),(DOMAIN-SUFFIX,app-advertise.zhihuishu.com),(DOMAIN-SUFFIX,app.adjust.com),(DOMAIN-SUFFIX,app.appsflyer.com),(DOMAIN-SUFFIX,artifactory.appodeal.com),(DOMAIN-SUFFIX,awin1.com),(DOMAIN-SUFFIX,banner.dna.fi),(DOMAIN-SUFFIX,belgium.wolterskluwer.com),(DOMAIN-SUFFIX,c.office.com),(DOMAIN-SUFFIX,captcha.su.baidu.com),(DOMAIN-SUFFIX,catchup.thisisdax.com),(DOMAIN-SUFFIX,cbsi.map.fastly.net),(DOMAIN-SUFFIX,cdn.atmedia.hu),(DOMAIN-SUFFIX,cdn.datatables.net),(DOMAIN-SUFFIX,cdn.duurzaam.greenchoice.nl),(DOMAIN-SUFFIX,cdn.rozetka.com.ua),(DOMAIN-SUFFIX,chaturbate.com),(DOMAIN-SUFFIX,cindyholbrook.lpages.co),(DOMAIN-SUFFIX,citiintl.122.2o7.net),(DOMAIN-SUFFIX,cj.dotomi.com),(DOMAIN-SUFFIX,cl.link-ag.net),(DOMAIN-SUFFIX,classliving.lpages.co),(DOMAIN-SUFFIX,click.appcast.io),(DOMAIN-SUFFIX,click.avs.io),(DOMAIN-SUFFIX,click.cptrack.de),(DOMAIN-SUFFIX,click.simba.taobao.com),(DOMAIN-SUFFIX,click.trafficguard.ai),(DOMAIN-SUFFIX,click.virt.exacttarget.com),(DOMAIN-SUFFIX,clickattr.wayup.com),(DOMAIN-SUFFIX,cm-beacon.nakanohito.jp),(DOMAIN-SUFFIX,cm-widget.nakanohito.jp),(DOMAIN-SUFFIX,cmp.inmobi.com),(DOMAIN-SUFFIX,cmp.osano.com),(DOMAIN-SUFFIX,content.ingbank.pl),(DOMAIN-SUFFIX,content.viralize.tv),(DOMAIN-SUFFIX,crm-cdn.peek-cloppenburg.com),(DOMAIN-SUFFIX,cs.silverpop.com),(DOMAIN-SUFFIX,cutcaptcha.com),(DOMAIN-SUFFIX,daikoku.ebis.ne.jp),(DOMAIN-SUFFIX,data.digital.costco.ca),(DOMAIN-SUFFIX,data.digital.costco.com),(DOMAIN-SUFFIX,data.email.premierleague.com),(DOMAIN-SUFFIX,data.notify.macys.com),(DOMAIN-SUFFIX,data.orders.costco.ca),(DOMAIN-SUFFIX,data.orders.costco.com),(DOMAIN-SUFFIX,data.promo.timhortons.ca),(DOMAIN-SUFFIX,developers.google.com),(DOMAIN-SUFFIX,download.adguard.com),(DOMAIN-SUFFIX,e.customeriomail.com),(DOMAIN-SUFFIX,email.awscloud.com),(DOMAIN-SUFFIX,email.elitedangerous.com),(DOMAIN-SUFFIX,emails.educause.edu),(DOMAIN-SUFFIX,f-gear.ec-optimizer.com),(DOMAIN-SUFFIX,feed.adrelayer.com),(DOMAIN-SUFFIX,forum.notebookreview.com),(DOMAIN-SUFFIX,gate.first-id.fr),(DOMAIN-SUFFIX,get.neofinancial.com),(DOMAIN-SUFFIX,go.adjust.com),(DOMAIN-SUFFIX,go.redirectingat.com),(DOMAIN-SUFFIX,go.scorptec.com.au),(DOMAIN-SUFFIX,goto.target.com),(DOMAIN-SUFFIX,goto.walmart.com),(DOMAIN-SUFFIX,grp07.ias.rakuten.co.jp),(DOMAIN-SUFFIX,gs.statcounter.com),(DOMAIN-SUFFIX,hb.afl.rakuten.co.jp),(DOMAIN-SUFFIX,health.halodoc.com),(DOMAIN-SUFFIX,hidive.com),(DOMAIN-SUFFIX,home.focusatwill.com),(DOMAIN-SUFFIX,href.li),(DOMAIN-SUFFIX,ia.hit.interia.pl),(DOMAIN-SUFFIX,id.i2i.jp),(DOMAIN-SUFFIX,img.ads.tvb.com),(DOMAIN-SUFFIX,infra-api.newrelic.com),(DOMAIN-SUFFIX,injections.adguard.org),(DOMAIN-SUFFIX,intersport.peerius.com),(DOMAIN-SUFFIX,itoya.ec-optimizer.com),(DOMAIN-SUFFIX,js.monitor.azure.com),(DOMAIN-SUFFIX,learn.khanacademy.org),(DOMAIN-SUFFIX,link.meet5.net),(DOMAIN-SUFFIX,link.morningbrew.com),(DOMAIN-SUFFIX,link.sylikes.com),(DOMAIN-SUFFIX,linka.page),(DOMAIN-SUFFIX,links.e.theatlantic.com),(DOMAIN-SUFFIX,links.getblueshift.com),(DOMAIN-SUFFIX,local.adguard.org),(DOMAIN-SUFFIX,log.mmstat.com),(DOMAIN-SUFFIX,logentries.com),(DOMAIN-SUFFIX,login.gaijin.net),(DOMAIN-SUFFIX,login.sendpulse.com),(DOMAIN-SUFFIX,ma135-r.analytics.edgekey.net),(DOMAIN-SUFFIX,manwa.me),(DOMAIN-SUFFIX,marketing.net.idealo-partner.com),(DOMAIN-SUFFIX,media-consumer365.desigual.com),(DOMAIN-SUFFIX,my.tealiumiq.com),(DOMAIN-SUFFIX,netatmo.commander1.com),(DOMAIN-SUFFIX,news.warhammer.com),(DOMAIN-SUFFIX,nineto5mac-d.openx.net),(DOMAIN-SUFFIX,oa.tr.line.me),(DOMAIN-SUFFIX,obituaries.startribune.com),(DOMAIN-SUFFIX,obituaries.therecord.com),(DOMAIN-SUFFIX,obituaries.thestar.com),(DOMAIN-SUFFIX,obituaries.toacorn.com),(DOMAIN-SUFFIX,official.paymaya.com),(DOMAIN-SUFFIX,om-ssl.consorsbank.de),(DOMAIN-SUFFIX,omniture.walmart.com),(DOMAIN-SUFFIX,omsc.kpn.com),(DOMAIN-SUFFIX,oneline.nextday.media),(DOMAIN-SUFFIX,onl.bz),(DOMAIN-SUFFIX,pagead.l.doubleclick.net),(DOMAIN-SUFFIX,partner.everydays.de),(DOMAIN-SUFFIX,partner.o2online.de),(DOMAIN-SUFFIX,pgpartner.com),(DOMAIN-SUFFIX,pics.porn300.com),(DOMAIN-SUFFIX,prod.impartner.live),(DOMAIN-SUFFIX,promo.gramedia.com),(DOMAIN-SUFFIX,proto2ad.durasite.net),(DOMAIN-SUFFIX,pt.afl.rakuten.co.jp),(DOMAIN-SUFFIX,public-cis.exponea.com),(DOMAIN-SUFFIX,puma.112.2o7.net),(DOMAIN-SUFFIX,puzzles-games-api.gp-prod.conde.digital),(DOMAIN-SUFFIX,px.a8.net),(DOMAIN-SUFFIX,radiofrance.targetspot.com),(DOMAIN-SUFFIX,rd.bizrate.com),(DOMAIN-SUFFIX,recommender.scarabresearch.com),(DOMAIN-SUFFIX,redir.ownpage.fr),(DOMAIN-SUFFIX,redirect.appmetrica.yandex.com),(DOMAIN-SUFFIX,redirect.disqus.com),(DOMAIN-SUFFIX,ref.rbauction.com),(DOMAIN-SUFFIX,refer.discover.com),(DOMAIN-SUFFIX,remembering.ca),(DOMAIN-SUFFIX,reports.adguard.com),(DOMAIN-SUFFIX,res.ads.nicovideo.jp),(DOMAIN-SUFFIX,s.bluecore.com),(DOMAIN-SUFFIX,s.optnx.com),(DOMAIN-SUFFIX,s1.wp.com),(DOMAIN-SUFFIX,sax.sina.com.cn),(DOMAIN-SUFFIX,sbs.demdex.net),(DOMAIN-SUFFIX,secureimage.securedataimages.com),(DOMAIN-SUFFIX,sedge.nfl.com),(DOMAIN-SUFFIX,sgqcvfjvr.onet.pl),(DOMAIN-SUFFIX,smtp.focusgroupresearch.com),(DOMAIN-SUFFIX,sobot.com),(DOMAIN-SUFFIX,spartaindependent.com),(DOMAIN-SUFFIX,ssai.aniview.com),(DOMAIN-SUFFIX,stash.roistat.com),(DOMAIN-SUFFIX,stats.britishbaseball.org.uk),(DOMAIN-SUFFIX,str.hit.gemius.pl),(DOMAIN-SUFFIX,support-beacon.nakanohito.jp),(DOMAIN-SUFFIX,support-widget.nakanohito.jp),(DOMAIN-SUFFIX,surveymyopinion.researchnow.com),(DOMAIN-SUFFIX,swasc.homedepot.com),(DOMAIN-SUFFIX,tags.crwdcntrl.net),(DOMAIN-SUFFIX,taiga.maven.io),(DOMAIN-SUFFIX,tlh.gedidigital.it),(DOMAIN-SUFFIX,tms.capitalone.com),(DOMAIN-SUFFIX,torimochi.line-apps.com),(DOMAIN-SUFFIX,tr.rdrtr.com),(DOMAIN-SUFFIX,track.rutarget.ru),(DOMAIN-SUFFIX,track.webgains.com),(DOMAIN-SUFFIX,trk.ecomm.lenovo.com),(DOMAIN-SUFFIX,unsubscribe.email.premierleague.com),(DOMAIN-SUFFIX,unsubscribe.lhinsights.com),(DOMAIN-SUFFIX,used.ca),(DOMAIN-SUFFIX,validate.perfdrive.com),(DOMAIN-SUFFIX,vcentry2.valuecommerce.ne.jp),(DOMAIN-SUFFIX,vcentry3.valuecommerce.ne.jp),(DOMAIN-SUFFIX,vitacost.122.2o7.net),(DOMAIN-SUFFIX,wan.douyu.com),(DOMAIN-SUFFIX,webstatic.nero.com),(DOMAIN-SUFFIX,www.datadoghq-browser-agent.com),(DOMAIN-SUFFIX,www.dogpile.com),(DOMAIN-SUFFIX,www.googleadservices.com),(DOMAIN-SUFFIX,www.jdoqocy.com),(DOMAIN-SUFFIX,www.statcounter.com),(DOMAIN-SUFFIX,wwwimage-tve.cbsstatic.com),(DOMAIN-SUFFIX,x2.ifengimg.com))))))`

### broad-2e5be76211f5565b

New pattern, IP or compiled exception rule

- 目标：clash_block
- 规则：`AND,((IP-CIDR,120.77.173.114/32,no-resolve),(NOT,((OR,((DOMAIN-SUFFIX,5471782.fls.doubleclick.net),(DOMAIN-SUFFIX,79423.analytics.edgekey.net),(DOMAIN-SUFFIX,a.sellpoint.net),(DOMAIN-SUFFIX,aax-fe.amazon.co.jp),(DOMAIN-SUFFIX,ac.ebis.ne.jp),(DOMAIN-SUFFIX,acs-m.daraz.com.bd),(DOMAIN-SUFFIX,acs-m.daraz.pk),(DOMAIN-SUFFIX,action.metaffiliation.com),(DOMAIN-SUFFIX,ad.kazakinfo.com),(DOMAIN-SUFFIX,ad.ourgame.com),(DOMAIN-SUFFIX,adblock.adguard.com),(DOMAIN-SUFFIX,admin.dable.io),(DOMAIN-SUFFIX,admin.mailchimp.com),(DOMAIN-SUFFIX,adv.bloop.info),(DOMAIN-SUFFIX,advert.kf5.com),(DOMAIN-SUFFIX,afi-b.com),(DOMAIN-SUFFIX,alllaw.112.2o7.net),(DOMAIN-SUFFIX,analytics.amplitude.com),(DOMAIN-SUFFIX,analytics.cibc.com),(DOMAIN-SUFFIX,anwb.webpower.eu),(DOMAIN-SUFFIX,ap01.records.in.treasuredata.com),(DOMAIN-SUFFIX,api.ads.tvb.com),(DOMAIN-SUFFIX,api.docodoco.jp),(DOMAIN-SUFFIX,api.karte.io),(DOMAIN-SUFFIX,app-advertise.zhihuishu.com),(DOMAIN-SUFFIX,app.adjust.com),(DOMAIN-SUFFIX,app.appsflyer.com),(DOMAIN-SUFFIX,artifactory.appodeal.com),(DOMAIN-SUFFIX,awin1.com),(DOMAIN-SUFFIX,banner.dna.fi),(DOMAIN-SUFFIX,belgium.wolterskluwer.com),(DOMAIN-SUFFIX,c.office.com),(DOMAIN-SUFFIX,captcha.su.baidu.com),(DOMAIN-SUFFIX,catchup.thisisdax.com),(DOMAIN-SUFFIX,cbsi.map.fastly.net),(DOMAIN-SUFFIX,cdn.atmedia.hu),(DOMAIN-SUFFIX,cdn.datatables.net),(DOMAIN-SUFFIX,cdn.duurzaam.greenchoice.nl),(DOMAIN-SUFFIX,cdn.rozetka.com.ua),(DOMAIN-SUFFIX,chaturbate.com),(DOMAIN-SUFFIX,cindyholbrook.lpages.co),(DOMAIN-SUFFIX,citiintl.122.2o7.net),(DOMAIN-SUFFIX,cj.dotomi.com),(DOMAIN-SUFFIX,cl.link-ag.net),(DOMAIN-SUFFIX,classliving.lpages.co),(DOMAIN-SUFFIX,click.appcast.io),(DOMAIN-SUFFIX,click.avs.io),(DOMAIN-SUFFIX,click.cptrack.de),(DOMAIN-SUFFIX,click.simba.taobao.com),(DOMAIN-SUFFIX,click.trafficguard.ai),(DOMAIN-SUFFIX,click.virt.exacttarget.com),(DOMAIN-SUFFIX,clickattr.wayup.com),(DOMAIN-SUFFIX,cm-beacon.nakanohito.jp),(DOMAIN-SUFFIX,cm-widget.nakanohito.jp),(DOMAIN-SUFFIX,cmp.inmobi.com),(DOMAIN-SUFFIX,cmp.osano.com),(DOMAIN-SUFFIX,content.ingbank.pl),(DOMAIN-SUFFIX,content.viralize.tv),(DOMAIN-SUFFIX,crm-cdn.peek-cloppenburg.com),(DOMAIN-SUFFIX,cs.silverpop.com),(DOMAIN-SUFFIX,cutcaptcha.com),(DOMAIN-SUFFIX,daikoku.ebis.ne.jp),(DOMAIN-SUFFIX,data.digital.costco.ca),(DOMAIN-SUFFIX,data.digital.costco.com),(DOMAIN-SUFFIX,data.email.premierleague.com),(DOMAIN-SUFFIX,data.notify.macys.com),(DOMAIN-SUFFIX,data.orders.costco.ca),(DOMAIN-SUFFIX,data.orders.costco.com),(DOMAIN-SUFFIX,data.promo.timhortons.ca),(DOMAIN-SUFFIX,developers.google.com),(DOMAIN-SUFFIX,download.adguard.com),(DOMAIN-SUFFIX,e.customeriomail.com),(DOMAIN-SUFFIX,email.awscloud.com),(DOMAIN-SUFFIX,email.elitedangerous.com),(DOMAIN-SUFFIX,emails.educause.edu),(DOMAIN-SUFFIX,f-gear.ec-optimizer.com),(DOMAIN-SUFFIX,feed.adrelayer.com),(DOMAIN-SUFFIX,forum.notebookreview.com),(DOMAIN-SUFFIX,gate.first-id.fr),(DOMAIN-SUFFIX,get.neofinancial.com),(DOMAIN-SUFFIX,go.adjust.com),(DOMAIN-SUFFIX,go.redirectingat.com),(DOMAIN-SUFFIX,go.scorptec.com.au),(DOMAIN-SUFFIX,goto.target.com),(DOMAIN-SUFFIX,goto.walmart.com),(DOMAIN-SUFFIX,grp07.ias.rakuten.co.jp),(DOMAIN-SUFFIX,gs.statcounter.com),(DOMAIN-SUFFIX,hb.afl.rakuten.co.jp),(DOMAIN-SUFFIX,health.halodoc.com),(DOMAIN-SUFFIX,hidive.com),(DOMAIN-SUFFIX,home.focusatwill.com),(DOMAIN-SUFFIX,href.li),(DOMAIN-SUFFIX,ia.hit.interia.pl),(DOMAIN-SUFFIX,id.i2i.jp),(DOMAIN-SUFFIX,img.ads.tvb.com),(DOMAIN-SUFFIX,infra-api.newrelic.com),(DOMAIN-SUFFIX,injections.adguard.org),(DOMAIN-SUFFIX,intersport.peerius.com),(DOMAIN-SUFFIX,itoya.ec-optimizer.com),(DOMAIN-SUFFIX,js.monitor.azure.com),(DOMAIN-SUFFIX,learn.khanacademy.org),(DOMAIN-SUFFIX,link.meet5.net),(DOMAIN-SUFFIX,link.morningbrew.com),(DOMAIN-SUFFIX,link.sylikes.com),(DOMAIN-SUFFIX,linka.page),(DOMAIN-SUFFIX,links.e.theatlantic.com),(DOMAIN-SUFFIX,links.getblueshift.com),(DOMAIN-SUFFIX,local.adguard.org),(DOMAIN-SUFFIX,log.mmstat.com),(DOMAIN-SUFFIX,logentries.com),(DOMAIN-SUFFIX,login.gaijin.net),(DOMAIN-SUFFIX,login.sendpulse.com),(DOMAIN-SUFFIX,ma135-r.analytics.edgekey.net),(DOMAIN-SUFFIX,manwa.me),(DOMAIN-SUFFIX,marketing.net.idealo-partner.com),(DOMAIN-SUFFIX,media-consumer365.desigual.com),(DOMAIN-SUFFIX,my.tealiumiq.com),(DOMAIN-SUFFIX,netatmo.commander1.com),(DOMAIN-SUFFIX,news.warhammer.com),(DOMAIN-SUFFIX,nineto5mac-d.openx.net),(DOMAIN-SUFFIX,oa.tr.line.me),(DOMAIN-SUFFIX,obituaries.startribune.com),(DOMAIN-SUFFIX,obituaries.therecord.com),(DOMAIN-SUFFIX,obituaries.thestar.com),(DOMAIN-SUFFIX,obituaries.toacorn.com),(DOMAIN-SUFFIX,official.paymaya.com),(DOMAIN-SUFFIX,om-ssl.consorsbank.de),(DOMAIN-SUFFIX,omniture.walmart.com),(DOMAIN-SUFFIX,omsc.kpn.com),(DOMAIN-SUFFIX,oneline.nextday.media),(DOMAIN-SUFFIX,onl.bz),(DOMAIN-SUFFIX,pagead.l.doubleclick.net),(DOMAIN-SUFFIX,partner.everydays.de),(DOMAIN-SUFFIX,partner.o2online.de),(DOMAIN-SUFFIX,pgpartner.com),(DOMAIN-SUFFIX,pics.porn300.com),(DOMAIN-SUFFIX,prod.impartner.live),(DOMAIN-SUFFIX,promo.gramedia.com),(DOMAIN-SUFFIX,proto2ad.durasite.net),(DOMAIN-SUFFIX,pt.afl.rakuten.co.jp),(DOMAIN-SUFFIX,public-cis.exponea.com),(DOMAIN-SUFFIX,puma.112.2o7.net),(DOMAIN-SUFFIX,puzzles-games-api.gp-prod.conde.digital),(DOMAIN-SUFFIX,px.a8.net),(DOMAIN-SUFFIX,radiofrance.targetspot.com),(DOMAIN-SUFFIX,rd.bizrate.com),(DOMAIN-SUFFIX,recommender.scarabresearch.com),(DOMAIN-SUFFIX,redir.ownpage.fr),(DOMAIN-SUFFIX,redirect.appmetrica.yandex.com),(DOMAIN-SUFFIX,redirect.disqus.com),(DOMAIN-SUFFIX,ref.rbauction.com),(DOMAIN-SUFFIX,refer.discover.com),(DOMAIN-SUFFIX,remembering.ca),(DOMAIN-SUFFIX,reports.adguard.com),(DOMAIN-SUFFIX,res.ads.nicovideo.jp),(DOMAIN-SUFFIX,s.bluecore.com),(DOMAIN-SUFFIX,s.optnx.com),(DOMAIN-SUFFIX,s1.wp.com),(DOMAIN-SUFFIX,sax.sina.com.cn),(DOMAIN-SUFFIX,sbs.demdex.net),(DOMAIN-SUFFIX,secureimage.securedataimages.com),(DOMAIN-SUFFIX,sedge.nfl.com),(DOMAIN-SUFFIX,sgqcvfjvr.onet.pl),(DOMAIN-SUFFIX,smtp.focusgroupresearch.com),(DOMAIN-SUFFIX,sobot.com),(DOMAIN-SUFFIX,spartaindependent.com),(DOMAIN-SUFFIX,ssai.aniview.com),(DOMAIN-SUFFIX,stash.roistat.com),(DOMAIN-SUFFIX,stats.britishbaseball.org.uk),(DOMAIN-SUFFIX,str.hit.gemius.pl),(DOMAIN-SUFFIX,support-beacon.nakanohito.jp),(DOMAIN-SUFFIX,support-widget.nakanohito.jp),(DOMAIN-SUFFIX,surveymyopinion.researchnow.com),(DOMAIN-SUFFIX,swasc.homedepot.com),(DOMAIN-SUFFIX,tags.crwdcntrl.net),(DOMAIN-SUFFIX,taiga.maven.io),(DOMAIN-SUFFIX,tlh.gedidigital.it),(DOMAIN-SUFFIX,tms.capitalone.com),(DOMAIN-SUFFIX,torimochi.line-apps.com),(DOMAIN-SUFFIX,tr.rdrtr.com),(DOMAIN-SUFFIX,track.rutarget.ru),(DOMAIN-SUFFIX,track.webgains.com),(DOMAIN-SUFFIX,trk.ecomm.lenovo.com),(DOMAIN-SUFFIX,unsubscribe.email.premierleague.com),(DOMAIN-SUFFIX,unsubscribe.lhinsights.com),(DOMAIN-SUFFIX,used.ca),(DOMAIN-SUFFIX,validate.perfdrive.com),(DOMAIN-SUFFIX,vcentry2.valuecommerce.ne.jp),(DOMAIN-SUFFIX,vcentry3.valuecommerce.ne.jp),(DOMAIN-SUFFIX,vitacost.122.2o7.net),(DOMAIN-SUFFIX,wan.douyu.com),(DOMAIN-SUFFIX,webstatic.nero.com),(DOMAIN-SUFFIX,www.datadoghq-browser-agent.com),(DOMAIN-SUFFIX,www.dogpile.com),(DOMAIN-SUFFIX,www.googleadservices.com),(DOMAIN-SUFFIX,www.jdoqocy.com),(DOMAIN-SUFFIX,www.statcounter.com),(DOMAIN-SUFFIX,wwwimage-tve.cbsstatic.com),(DOMAIN-SUFFIX,x2.ifengimg.com))))))`

### broad-31613cbab4f9636b

New pattern, IP or compiled exception rule

- 目标：clash_block
- 规则：`AND,((IP-CIDR,123.56.23.22/32,no-resolve),(NOT,((OR,((DOMAIN-SUFFIX,5471782.fls.doubleclick.net),(DOMAIN-SUFFIX,79423.analytics.edgekey.net),(DOMAIN-SUFFIX,a.sellpoint.net),(DOMAIN-SUFFIX,aax-fe.amazon.co.jp),(DOMAIN-SUFFIX,ac.ebis.ne.jp),(DOMAIN-SUFFIX,acs-m.daraz.com.bd),(DOMAIN-SUFFIX,acs-m.daraz.pk),(DOMAIN-SUFFIX,action.metaffiliation.com),(DOMAIN-SUFFIX,ad.kazakinfo.com),(DOMAIN-SUFFIX,ad.ourgame.com),(DOMAIN-SUFFIX,adblock.adguard.com),(DOMAIN-SUFFIX,admin.dable.io),(DOMAIN-SUFFIX,admin.mailchimp.com),(DOMAIN-SUFFIX,adv.bloop.info),(DOMAIN-SUFFIX,advert.kf5.com),(DOMAIN-SUFFIX,afi-b.com),(DOMAIN-SUFFIX,alllaw.112.2o7.net),(DOMAIN-SUFFIX,analytics.amplitude.com),(DOMAIN-SUFFIX,analytics.cibc.com),(DOMAIN-SUFFIX,anwb.webpower.eu),(DOMAIN-SUFFIX,ap01.records.in.treasuredata.com),(DOMAIN-SUFFIX,api.ads.tvb.com),(DOMAIN-SUFFIX,api.docodoco.jp),(DOMAIN-SUFFIX,api.karte.io),(DOMAIN-SUFFIX,app-advertise.zhihuishu.com),(DOMAIN-SUFFIX,app.adjust.com),(DOMAIN-SUFFIX,app.appsflyer.com),(DOMAIN-SUFFIX,artifactory.appodeal.com),(DOMAIN-SUFFIX,awin1.com),(DOMAIN-SUFFIX,banner.dna.fi),(DOMAIN-SUFFIX,belgium.wolterskluwer.com),(DOMAIN-SUFFIX,c.office.com),(DOMAIN-SUFFIX,captcha.su.baidu.com),(DOMAIN-SUFFIX,catchup.thisisdax.com),(DOMAIN-SUFFIX,cbsi.map.fastly.net),(DOMAIN-SUFFIX,cdn.atmedia.hu),(DOMAIN-SUFFIX,cdn.datatables.net),(DOMAIN-SUFFIX,cdn.duurzaam.greenchoice.nl),(DOMAIN-SUFFIX,cdn.rozetka.com.ua),(DOMAIN-SUFFIX,chaturbate.com),(DOMAIN-SUFFIX,cindyholbrook.lpages.co),(DOMAIN-SUFFIX,citiintl.122.2o7.net),(DOMAIN-SUFFIX,cj.dotomi.com),(DOMAIN-SUFFIX,cl.link-ag.net),(DOMAIN-SUFFIX,classliving.lpages.co),(DOMAIN-SUFFIX,click.appcast.io),(DOMAIN-SUFFIX,click.avs.io),(DOMAIN-SUFFIX,click.cptrack.de),(DOMAIN-SUFFIX,click.simba.taobao.com),(DOMAIN-SUFFIX,click.trafficguard.ai),(DOMAIN-SUFFIX,click.virt.exacttarget.com),(DOMAIN-SUFFIX,clickattr.wayup.com),(DOMAIN-SUFFIX,cm-beacon.nakanohito.jp),(DOMAIN-SUFFIX,cm-widget.nakanohito.jp),(DOMAIN-SUFFIX,cmp.inmobi.com),(DOMAIN-SUFFIX,cmp.osano.com),(DOMAIN-SUFFIX,content.ingbank.pl),(DOMAIN-SUFFIX,content.viralize.tv),(DOMAIN-SUFFIX,crm-cdn.peek-cloppenburg.com),(DOMAIN-SUFFIX,cs.silverpop.com),(DOMAIN-SUFFIX,cutcaptcha.com),(DOMAIN-SUFFIX,daikoku.ebis.ne.jp),(DOMAIN-SUFFIX,data.digital.costco.ca),(DOMAIN-SUFFIX,data.digital.costco.com),(DOMAIN-SUFFIX,data.email.premierleague.com),(DOMAIN-SUFFIX,data.notify.macys.com),(DOMAIN-SUFFIX,data.orders.costco.ca),(DOMAIN-SUFFIX,data.orders.costco.com),(DOMAIN-SUFFIX,data.promo.timhortons.ca),(DOMAIN-SUFFIX,developers.google.com),(DOMAIN-SUFFIX,download.adguard.com),(DOMAIN-SUFFIX,e.customeriomail.com),(DOMAIN-SUFFIX,email.awscloud.com),(DOMAIN-SUFFIX,email.elitedangerous.com),(DOMAIN-SUFFIX,emails.educause.edu),(DOMAIN-SUFFIX,f-gear.ec-optimizer.com),(DOMAIN-SUFFIX,feed.adrelayer.com),(DOMAIN-SUFFIX,forum.notebookreview.com),(DOMAIN-SUFFIX,gate.first-id.fr),(DOMAIN-SUFFIX,get.neofinancial.com),(DOMAIN-SUFFIX,go.adjust.com),(DOMAIN-SUFFIX,go.redirectingat.com),(DOMAIN-SUFFIX,go.scorptec.com.au),(DOMAIN-SUFFIX,goto.target.com),(DOMAIN-SUFFIX,goto.walmart.com),(DOMAIN-SUFFIX,grp07.ias.rakuten.co.jp),(DOMAIN-SUFFIX,gs.statcounter.com),(DOMAIN-SUFFIX,hb.afl.rakuten.co.jp),(DOMAIN-SUFFIX,health.halodoc.com),(DOMAIN-SUFFIX,hidive.com),(DOMAIN-SUFFIX,home.focusatwill.com),(DOMAIN-SUFFIX,href.li),(DOMAIN-SUFFIX,ia.hit.interia.pl),(DOMAIN-SUFFIX,id.i2i.jp),(DOMAIN-SUFFIX,img.ads.tvb.com),(DOMAIN-SUFFIX,infra-api.newrelic.com),(DOMAIN-SUFFIX,injections.adguard.org),(DOMAIN-SUFFIX,intersport.peerius.com),(DOMAIN-SUFFIX,itoya.ec-optimizer.com),(DOMAIN-SUFFIX,js.monitor.azure.com),(DOMAIN-SUFFIX,learn.khanacademy.org),(DOMAIN-SUFFIX,link.meet5.net),(DOMAIN-SUFFIX,link.morningbrew.com),(DOMAIN-SUFFIX,link.sylikes.com),(DOMAIN-SUFFIX,linka.page),(DOMAIN-SUFFIX,links.e.theatlantic.com),(DOMAIN-SUFFIX,links.getblueshift.com),(DOMAIN-SUFFIX,local.adguard.org),(DOMAIN-SUFFIX,log.mmstat.com),(DOMAIN-SUFFIX,logentries.com),(DOMAIN-SUFFIX,login.gaijin.net),(DOMAIN-SUFFIX,login.sendpulse.com),(DOMAIN-SUFFIX,ma135-r.analytics.edgekey.net),(DOMAIN-SUFFIX,manwa.me),(DOMAIN-SUFFIX,marketing.net.idealo-partner.com),(DOMAIN-SUFFIX,media-consumer365.desigual.com),(DOMAIN-SUFFIX,my.tealiumiq.com),(DOMAIN-SUFFIX,netatmo.commander1.com),(DOMAIN-SUFFIX,news.warhammer.com),(DOMAIN-SUFFIX,nineto5mac-d.openx.net),(DOMAIN-SUFFIX,oa.tr.line.me),(DOMAIN-SUFFIX,obituaries.startribune.com),(DOMAIN-SUFFIX,obituaries.therecord.com),(DOMAIN-SUFFIX,obituaries.thestar.com),(DOMAIN-SUFFIX,obituaries.toacorn.com),(DOMAIN-SUFFIX,official.paymaya.com),(DOMAIN-SUFFIX,om-ssl.consorsbank.de),(DOMAIN-SUFFIX,omniture.walmart.com),(DOMAIN-SUFFIX,omsc.kpn.com),(DOMAIN-SUFFIX,oneline.nextday.media),(DOMAIN-SUFFIX,onl.bz),(DOMAIN-SUFFIX,pagead.l.doubleclick.net),(DOMAIN-SUFFIX,partner.everydays.de),(DOMAIN-SUFFIX,partner.o2online.de),(DOMAIN-SUFFIX,pgpartner.com),(DOMAIN-SUFFIX,pics.porn300.com),(DOMAIN-SUFFIX,prod.impartner.live),(DOMAIN-SUFFIX,promo.gramedia.com),(DOMAIN-SUFFIX,proto2ad.durasite.net),(DOMAIN-SUFFIX,pt.afl.rakuten.co.jp),(DOMAIN-SUFFIX,public-cis.exponea.com),(DOMAIN-SUFFIX,puma.112.2o7.net),(DOMAIN-SUFFIX,puzzles-games-api.gp-prod.conde.digital),(DOMAIN-SUFFIX,px.a8.net),(DOMAIN-SUFFIX,radiofrance.targetspot.com),(DOMAIN-SUFFIX,rd.bizrate.com),(DOMAIN-SUFFIX,recommender.scarabresearch.com),(DOMAIN-SUFFIX,redir.ownpage.fr),(DOMAIN-SUFFIX,redirect.appmetrica.yandex.com),(DOMAIN-SUFFIX,redirect.disqus.com),(DOMAIN-SUFFIX,ref.rbauction.com),(DOMAIN-SUFFIX,refer.discover.com),(DOMAIN-SUFFIX,remembering.ca),(DOMAIN-SUFFIX,reports.adguard.com),(DOMAIN-SUFFIX,res.ads.nicovideo.jp),(DOMAIN-SUFFIX,s.bluecore.com),(DOMAIN-SUFFIX,s.optnx.com),(DOMAIN-SUFFIX,s1.wp.com),(DOMAIN-SUFFIX,sax.sina.com.cn),(DOMAIN-SUFFIX,sbs.demdex.net),(DOMAIN-SUFFIX,secureimage.securedataimages.com),(DOMAIN-SUFFIX,sedge.nfl.com),(DOMAIN-SUFFIX,sgqcvfjvr.onet.pl),(DOMAIN-SUFFIX,smtp.focusgroupresearch.com),(DOMAIN-SUFFIX,sobot.com),(DOMAIN-SUFFIX,spartaindependent.com),(DOMAIN-SUFFIX,ssai.aniview.com),(DOMAIN-SUFFIX,stash.roistat.com),(DOMAIN-SUFFIX,stats.britishbaseball.org.uk),(DOMAIN-SUFFIX,str.hit.gemius.pl),(DOMAIN-SUFFIX,support-beacon.nakanohito.jp),(DOMAIN-SUFFIX,support-widget.nakanohito.jp),(DOMAIN-SUFFIX,surveymyopinion.researchnow.com),(DOMAIN-SUFFIX,swasc.homedepot.com),(DOMAIN-SUFFIX,tags.crwdcntrl.net),(DOMAIN-SUFFIX,taiga.maven.io),(DOMAIN-SUFFIX,tlh.gedidigital.it),(DOMAIN-SUFFIX,tms.capitalone.com),(DOMAIN-SUFFIX,torimochi.line-apps.com),(DOMAIN-SUFFIX,tr.rdrtr.com),(DOMAIN-SUFFIX,track.rutarget.ru),(DOMAIN-SUFFIX,track.webgains.com),(DOMAIN-SUFFIX,trk.ecomm.lenovo.com),(DOMAIN-SUFFIX,unsubscribe.email.premierleague.com),(DOMAIN-SUFFIX,unsubscribe.lhinsights.com),(DOMAIN-SUFFIX,used.ca),(DOMAIN-SUFFIX,validate.perfdrive.com),(DOMAIN-SUFFIX,vcentry2.valuecommerce.ne.jp),(DOMAIN-SUFFIX,vcentry3.valuecommerce.ne.jp),(DOMAIN-SUFFIX,vitacost.122.2o7.net),(DOMAIN-SUFFIX,wan.douyu.com),(DOMAIN-SUFFIX,webstatic.nero.com),(DOMAIN-SUFFIX,www.datadoghq-browser-agent.com),(DOMAIN-SUFFIX,www.dogpile.com),(DOMAIN-SUFFIX,www.googleadservices.com),(DOMAIN-SUFFIX,www.jdoqocy.com),(DOMAIN-SUFFIX,www.statcounter.com),(DOMAIN-SUFFIX,wwwimage-tve.cbsstatic.com),(DOMAIN-SUFFIX,x2.ifengimg.com))))))`

### broad-ef32dc1d2560e7d5

New pattern, IP or compiled exception rule

- 目标：clash_block
- 规则：`AND,((IP-CIDR,14.29.101.160/32,no-resolve),(NOT,((OR,((DOMAIN-SUFFIX,5471782.fls.doubleclick.net),(DOMAIN-SUFFIX,79423.analytics.edgekey.net),(DOMAIN-SUFFIX,a.sellpoint.net),(DOMAIN-SUFFIX,aax-fe.amazon.co.jp),(DOMAIN-SUFFIX,ac.ebis.ne.jp),(DOMAIN-SUFFIX,acs-m.daraz.com.bd),(DOMAIN-SUFFIX,acs-m.daraz.pk),(DOMAIN-SUFFIX,action.metaffiliation.com),(DOMAIN-SUFFIX,ad.kazakinfo.com),(DOMAIN-SUFFIX,ad.ourgame.com),(DOMAIN-SUFFIX,adblock.adguard.com),(DOMAIN-SUFFIX,admin.dable.io),(DOMAIN-SUFFIX,admin.mailchimp.com),(DOMAIN-SUFFIX,adv.bloop.info),(DOMAIN-SUFFIX,advert.kf5.com),(DOMAIN-SUFFIX,afi-b.com),(DOMAIN-SUFFIX,alllaw.112.2o7.net),(DOMAIN-SUFFIX,analytics.amplitude.com),(DOMAIN-SUFFIX,analytics.cibc.com),(DOMAIN-SUFFIX,anwb.webpower.eu),(DOMAIN-SUFFIX,ap01.records.in.treasuredata.com),(DOMAIN-SUFFIX,api.ads.tvb.com),(DOMAIN-SUFFIX,api.docodoco.jp),(DOMAIN-SUFFIX,api.karte.io),(DOMAIN-SUFFIX,app-advertise.zhihuishu.com),(DOMAIN-SUFFIX,app.adjust.com),(DOMAIN-SUFFIX,app.appsflyer.com),(DOMAIN-SUFFIX,artifactory.appodeal.com),(DOMAIN-SUFFIX,awin1.com),(DOMAIN-SUFFIX,banner.dna.fi),(DOMAIN-SUFFIX,belgium.wolterskluwer.com),(DOMAIN-SUFFIX,c.office.com),(DOMAIN-SUFFIX,captcha.su.baidu.com),(DOMAIN-SUFFIX,catchup.thisisdax.com),(DOMAIN-SUFFIX,cbsi.map.fastly.net),(DOMAIN-SUFFIX,cdn.atmedia.hu),(DOMAIN-SUFFIX,cdn.datatables.net),(DOMAIN-SUFFIX,cdn.duurzaam.greenchoice.nl),(DOMAIN-SUFFIX,cdn.rozetka.com.ua),(DOMAIN-SUFFIX,chaturbate.com),(DOMAIN-SUFFIX,cindyholbrook.lpages.co),(DOMAIN-SUFFIX,citiintl.122.2o7.net),(DOMAIN-SUFFIX,cj.dotomi.com),(DOMAIN-SUFFIX,cl.link-ag.net),(DOMAIN-SUFFIX,classliving.lpages.co),(DOMAIN-SUFFIX,click.appcast.io),(DOMAIN-SUFFIX,click.avs.io),(DOMAIN-SUFFIX,click.cptrack.de),(DOMAIN-SUFFIX,click.simba.taobao.com),(DOMAIN-SUFFIX,click.trafficguard.ai),(DOMAIN-SUFFIX,click.virt.exacttarget.com),(DOMAIN-SUFFIX,clickattr.wayup.com),(DOMAIN-SUFFIX,cm-beacon.nakanohito.jp),(DOMAIN-SUFFIX,cm-widget.nakanohito.jp),(DOMAIN-SUFFIX,cmp.inmobi.com),(DOMAIN-SUFFIX,cmp.osano.com),(DOMAIN-SUFFIX,content.ingbank.pl),(DOMAIN-SUFFIX,content.viralize.tv),(DOMAIN-SUFFIX,crm-cdn.peek-cloppenburg.com),(DOMAIN-SUFFIX,cs.silverpop.com),(DOMAIN-SUFFIX,cutcaptcha.com),(DOMAIN-SUFFIX,daikoku.ebis.ne.jp),(DOMAIN-SUFFIX,data.digital.costco.ca),(DOMAIN-SUFFIX,data.digital.costco.com),(DOMAIN-SUFFIX,data.email.premierleague.com),(DOMAIN-SUFFIX,data.notify.macys.com),(DOMAIN-SUFFIX,data.orders.costco.ca),(DOMAIN-SUFFIX,data.orders.costco.com),(DOMAIN-SUFFIX,data.promo.timhortons.ca),(DOMAIN-SUFFIX,developers.google.com),(DOMAIN-SUFFIX,download.adguard.com),(DOMAIN-SUFFIX,e.customeriomail.com),(DOMAIN-SUFFIX,email.awscloud.com),(DOMAIN-SUFFIX,email.elitedangerous.com),(DOMAIN-SUFFIX,emails.educause.edu),(DOMAIN-SUFFIX,f-gear.ec-optimizer.com),(DOMAIN-SUFFIX,feed.adrelayer.com),(DOMAIN-SUFFIX,forum.notebookreview.com),(DOMAIN-SUFFIX,gate.first-id.fr),(DOMAIN-SUFFIX,get.neofinancial.com),(DOMAIN-SUFFIX,go.adjust.com),(DOMAIN-SUFFIX,go.redirectingat.com),(DOMAIN-SUFFIX,go.scorptec.com.au),(DOMAIN-SUFFIX,goto.target.com),(DOMAIN-SUFFIX,goto.walmart.com),(DOMAIN-SUFFIX,grp07.ias.rakuten.co.jp),(DOMAIN-SUFFIX,gs.statcounter.com),(DOMAIN-SUFFIX,hb.afl.rakuten.co.jp),(DOMAIN-SUFFIX,health.halodoc.com),(DOMAIN-SUFFIX,hidive.com),(DOMAIN-SUFFIX,home.focusatwill.com),(DOMAIN-SUFFIX,href.li),(DOMAIN-SUFFIX,ia.hit.interia.pl),(DOMAIN-SUFFIX,id.i2i.jp),(DOMAIN-SUFFIX,img.ads.tvb.com),(DOMAIN-SUFFIX,infra-api.newrelic.com),(DOMAIN-SUFFIX,injections.adguard.org),(DOMAIN-SUFFIX,intersport.peerius.com),(DOMAIN-SUFFIX,itoya.ec-optimizer.com),(DOMAIN-SUFFIX,js.monitor.azure.com),(DOMAIN-SUFFIX,learn.khanacademy.org),(DOMAIN-SUFFIX,link.meet5.net),(DOMAIN-SUFFIX,link.morningbrew.com),(DOMAIN-SUFFIX,link.sylikes.com),(DOMAIN-SUFFIX,linka.page),(DOMAIN-SUFFIX,links.e.theatlantic.com),(DOMAIN-SUFFIX,links.getblueshift.com),(DOMAIN-SUFFIX,local.adguard.org),(DOMAIN-SUFFIX,log.mmstat.com),(DOMAIN-SUFFIX,logentries.com),(DOMAIN-SUFFIX,login.gaijin.net),(DOMAIN-SUFFIX,login.sendpulse.com),(DOMAIN-SUFFIX,ma135-r.analytics.edgekey.net),(DOMAIN-SUFFIX,manwa.me),(DOMAIN-SUFFIX,marketing.net.idealo-partner.com),(DOMAIN-SUFFIX,media-consumer365.desigual.com),(DOMAIN-SUFFIX,my.tealiumiq.com),(DOMAIN-SUFFIX,netatmo.commander1.com),(DOMAIN-SUFFIX,news.warhammer.com),(DOMAIN-SUFFIX,nineto5mac-d.openx.net),(DOMAIN-SUFFIX,oa.tr.line.me),(DOMAIN-SUFFIX,obituaries.startribune.com),(DOMAIN-SUFFIX,obituaries.therecord.com),(DOMAIN-SUFFIX,obituaries.thestar.com),(DOMAIN-SUFFIX,obituaries.toacorn.com),(DOMAIN-SUFFIX,official.paymaya.com),(DOMAIN-SUFFIX,om-ssl.consorsbank.de),(DOMAIN-SUFFIX,omniture.walmart.com),(DOMAIN-SUFFIX,omsc.kpn.com),(DOMAIN-SUFFIX,oneline.nextday.media),(DOMAIN-SUFFIX,onl.bz),(DOMAIN-SUFFIX,pagead.l.doubleclick.net),(DOMAIN-SUFFIX,partner.everydays.de),(DOMAIN-SUFFIX,partner.o2online.de),(DOMAIN-SUFFIX,pgpartner.com),(DOMAIN-SUFFIX,pics.porn300.com),(DOMAIN-SUFFIX,prod.impartner.live),(DOMAIN-SUFFIX,promo.gramedia.com),(DOMAIN-SUFFIX,proto2ad.durasite.net),(DOMAIN-SUFFIX,pt.afl.rakuten.co.jp),(DOMAIN-SUFFIX,public-cis.exponea.com),(DOMAIN-SUFFIX,puma.112.2o7.net),(DOMAIN-SUFFIX,puzzles-games-api.gp-prod.conde.digital),(DOMAIN-SUFFIX,px.a8.net),(DOMAIN-SUFFIX,radiofrance.targetspot.com),(DOMAIN-SUFFIX,rd.bizrate.com),(DOMAIN-SUFFIX,recommender.scarabresearch.com),(DOMAIN-SUFFIX,redir.ownpage.fr),(DOMAIN-SUFFIX,redirect.appmetrica.yandex.com),(DOMAIN-SUFFIX,redirect.disqus.com),(DOMAIN-SUFFIX,ref.rbauction.com),(DOMAIN-SUFFIX,refer.discover.com),(DOMAIN-SUFFIX,remembering.ca),(DOMAIN-SUFFIX,reports.adguard.com),(DOMAIN-SUFFIX,res.ads.nicovideo.jp),(DOMAIN-SUFFIX,s.bluecore.com),(DOMAIN-SUFFIX,s.optnx.com),(DOMAIN-SUFFIX,s1.wp.com),(DOMAIN-SUFFIX,sax.sina.com.cn),(DOMAIN-SUFFIX,sbs.demdex.net),(DOMAIN-SUFFIX,secureimage.securedataimages.com),(DOMAIN-SUFFIX,sedge.nfl.com),(DOMAIN-SUFFIX,sgqcvfjvr.onet.pl),(DOMAIN-SUFFIX,smtp.focusgroupresearch.com),(DOMAIN-SUFFIX,sobot.com),(DOMAIN-SUFFIX,spartaindependent.com),(DOMAIN-SUFFIX,ssai.aniview.com),(DOMAIN-SUFFIX,stash.roistat.com),(DOMAIN-SUFFIX,stats.britishbaseball.org.uk),(DOMAIN-SUFFIX,str.hit.gemius.pl),(DOMAIN-SUFFIX,support-beacon.nakanohito.jp),(DOMAIN-SUFFIX,support-widget.nakanohito.jp),(DOMAIN-SUFFIX,surveymyopinion.researchnow.com),(DOMAIN-SUFFIX,swasc.homedepot.com),(DOMAIN-SUFFIX,tags.crwdcntrl.net),(DOMAIN-SUFFIX,taiga.maven.io),(DOMAIN-SUFFIX,tlh.gedidigital.it),(DOMAIN-SUFFIX,tms.capitalone.com),(DOMAIN-SUFFIX,torimochi.line-apps.com),(DOMAIN-SUFFIX,tr.rdrtr.com),(DOMAIN-SUFFIX,track.rutarget.ru),(DOMAIN-SUFFIX,track.webgains.com),(DOMAIN-SUFFIX,trk.ecomm.lenovo.com),(DOMAIN-SUFFIX,unsubscribe.email.premierleague.com),(DOMAIN-SUFFIX,unsubscribe.lhinsights.com),(DOMAIN-SUFFIX,used.ca),(DOMAIN-SUFFIX,validate.perfdrive.com),(DOMAIN-SUFFIX,vcentry2.valuecommerce.ne.jp),(DOMAIN-SUFFIX,vcentry3.valuecommerce.ne.jp),(DOMAIN-SUFFIX,vitacost.122.2o7.net),(DOMAIN-SUFFIX,wan.douyu.com),(DOMAIN-SUFFIX,webstatic.nero.com),(DOMAIN-SUFFIX,www.datadoghq-browser-agent.com),(DOMAIN-SUFFIX,www.dogpile.com),(DOMAIN-SUFFIX,www.googleadservices.com),(DOMAIN-SUFFIX,www.jdoqocy.com),(DOMAIN-SUFFIX,www.statcounter.com),(DOMAIN-SUFFIX,wwwimage-tve.cbsstatic.com),(DOMAIN-SUFFIX,x2.ifengimg.com))))))`

### broad-a85e2789477cfe76

New pattern, IP or compiled exception rule

- 目标：clash_block
- 规则：`AND,((IP-CIDR,14.29.101.168/32,no-resolve),(NOT,((OR,((DOMAIN-SUFFIX,5471782.fls.doubleclick.net),(DOMAIN-SUFFIX,79423.analytics.edgekey.net),(DOMAIN-SUFFIX,a.sellpoint.net),(DOMAIN-SUFFIX,aax-fe.amazon.co.jp),(DOMAIN-SUFFIX,ac.ebis.ne.jp),(DOMAIN-SUFFIX,acs-m.daraz.com.bd),(DOMAIN-SUFFIX,acs-m.daraz.pk),(DOMAIN-SUFFIX,action.metaffiliation.com),(DOMAIN-SUFFIX,ad.kazakinfo.com),(DOMAIN-SUFFIX,ad.ourgame.com),(DOMAIN-SUFFIX,adblock.adguard.com),(DOMAIN-SUFFIX,admin.dable.io),(DOMAIN-SUFFIX,admin.mailchimp.com),(DOMAIN-SUFFIX,adv.bloop.info),(DOMAIN-SUFFIX,advert.kf5.com),(DOMAIN-SUFFIX,afi-b.com),(DOMAIN-SUFFIX,alllaw.112.2o7.net),(DOMAIN-SUFFIX,analytics.amplitude.com),(DOMAIN-SUFFIX,analytics.cibc.com),(DOMAIN-SUFFIX,anwb.webpower.eu),(DOMAIN-SUFFIX,ap01.records.in.treasuredata.com),(DOMAIN-SUFFIX,api.ads.tvb.com),(DOMAIN-SUFFIX,api.docodoco.jp),(DOMAIN-SUFFIX,api.karte.io),(DOMAIN-SUFFIX,app-advertise.zhihuishu.com),(DOMAIN-SUFFIX,app.adjust.com),(DOMAIN-SUFFIX,app.appsflyer.com),(DOMAIN-SUFFIX,artifactory.appodeal.com),(DOMAIN-SUFFIX,awin1.com),(DOMAIN-SUFFIX,banner.dna.fi),(DOMAIN-SUFFIX,belgium.wolterskluwer.com),(DOMAIN-SUFFIX,c.office.com),(DOMAIN-SUFFIX,captcha.su.baidu.com),(DOMAIN-SUFFIX,catchup.thisisdax.com),(DOMAIN-SUFFIX,cbsi.map.fastly.net),(DOMAIN-SUFFIX,cdn.atmedia.hu),(DOMAIN-SUFFIX,cdn.datatables.net),(DOMAIN-SUFFIX,cdn.duurzaam.greenchoice.nl),(DOMAIN-SUFFIX,cdn.rozetka.com.ua),(DOMAIN-SUFFIX,chaturbate.com),(DOMAIN-SUFFIX,cindyholbrook.lpages.co),(DOMAIN-SUFFIX,citiintl.122.2o7.net),(DOMAIN-SUFFIX,cj.dotomi.com),(DOMAIN-SUFFIX,cl.link-ag.net),(DOMAIN-SUFFIX,classliving.lpages.co),(DOMAIN-SUFFIX,click.appcast.io),(DOMAIN-SUFFIX,click.avs.io),(DOMAIN-SUFFIX,click.cptrack.de),(DOMAIN-SUFFIX,click.simba.taobao.com),(DOMAIN-SUFFIX,click.trafficguard.ai),(DOMAIN-SUFFIX,click.virt.exacttarget.com),(DOMAIN-SUFFIX,clickattr.wayup.com),(DOMAIN-SUFFIX,cm-beacon.nakanohito.jp),(DOMAIN-SUFFIX,cm-widget.nakanohito.jp),(DOMAIN-SUFFIX,cmp.inmobi.com),(DOMAIN-SUFFIX,cmp.osano.com),(DOMAIN-SUFFIX,content.ingbank.pl),(DOMAIN-SUFFIX,content.viralize.tv),(DOMAIN-SUFFIX,crm-cdn.peek-cloppenburg.com),(DOMAIN-SUFFIX,cs.silverpop.com),(DOMAIN-SUFFIX,cutcaptcha.com),(DOMAIN-SUFFIX,daikoku.ebis.ne.jp),(DOMAIN-SUFFIX,data.digital.costco.ca),(DOMAIN-SUFFIX,data.digital.costco.com),(DOMAIN-SUFFIX,data.email.premierleague.com),(DOMAIN-SUFFIX,data.notify.macys.com),(DOMAIN-SUFFIX,data.orders.costco.ca),(DOMAIN-SUFFIX,data.orders.costco.com),(DOMAIN-SUFFIX,data.promo.timhortons.ca),(DOMAIN-SUFFIX,developers.google.com),(DOMAIN-SUFFIX,download.adguard.com),(DOMAIN-SUFFIX,e.customeriomail.com),(DOMAIN-SUFFIX,email.awscloud.com),(DOMAIN-SUFFIX,email.elitedangerous.com),(DOMAIN-SUFFIX,emails.educause.edu),(DOMAIN-SUFFIX,f-gear.ec-optimizer.com),(DOMAIN-SUFFIX,feed.adrelayer.com),(DOMAIN-SUFFIX,forum.notebookreview.com),(DOMAIN-SUFFIX,gate.first-id.fr),(DOMAIN-SUFFIX,get.neofinancial.com),(DOMAIN-SUFFIX,go.adjust.com),(DOMAIN-SUFFIX,go.redirectingat.com),(DOMAIN-SUFFIX,go.scorptec.com.au),(DOMAIN-SUFFIX,goto.target.com),(DOMAIN-SUFFIX,goto.walmart.com),(DOMAIN-SUFFIX,grp07.ias.rakuten.co.jp),(DOMAIN-SUFFIX,gs.statcounter.com),(DOMAIN-SUFFIX,hb.afl.rakuten.co.jp),(DOMAIN-SUFFIX,health.halodoc.com),(DOMAIN-SUFFIX,hidive.com),(DOMAIN-SUFFIX,home.focusatwill.com),(DOMAIN-SUFFIX,href.li),(DOMAIN-SUFFIX,ia.hit.interia.pl),(DOMAIN-SUFFIX,id.i2i.jp),(DOMAIN-SUFFIX,img.ads.tvb.com),(DOMAIN-SUFFIX,infra-api.newrelic.com),(DOMAIN-SUFFIX,injections.adguard.org),(DOMAIN-SUFFIX,intersport.peerius.com),(DOMAIN-SUFFIX,itoya.ec-optimizer.com),(DOMAIN-SUFFIX,js.monitor.azure.com),(DOMAIN-SUFFIX,learn.khanacademy.org),(DOMAIN-SUFFIX,link.meet5.net),(DOMAIN-SUFFIX,link.morningbrew.com),(DOMAIN-SUFFIX,link.sylikes.com),(DOMAIN-SUFFIX,linka.page),(DOMAIN-SUFFIX,links.e.theatlantic.com),(DOMAIN-SUFFIX,links.getblueshift.com),(DOMAIN-SUFFIX,local.adguard.org),(DOMAIN-SUFFIX,log.mmstat.com),(DOMAIN-SUFFIX,logentries.com),(DOMAIN-SUFFIX,login.gaijin.net),(DOMAIN-SUFFIX,login.sendpulse.com),(DOMAIN-SUFFIX,ma135-r.analytics.edgekey.net),(DOMAIN-SUFFIX,manwa.me),(DOMAIN-SUFFIX,marketing.net.idealo-partner.com),(DOMAIN-SUFFIX,media-consumer365.desigual.com),(DOMAIN-SUFFIX,my.tealiumiq.com),(DOMAIN-SUFFIX,netatmo.commander1.com),(DOMAIN-SUFFIX,news.warhammer.com),(DOMAIN-SUFFIX,nineto5mac-d.openx.net),(DOMAIN-SUFFIX,oa.tr.line.me),(DOMAIN-SUFFIX,obituaries.startribune.com),(DOMAIN-SUFFIX,obituaries.therecord.com),(DOMAIN-SUFFIX,obituaries.thestar.com),(DOMAIN-SUFFIX,obituaries.toacorn.com),(DOMAIN-SUFFIX,official.paymaya.com),(DOMAIN-SUFFIX,om-ssl.consorsbank.de),(DOMAIN-SUFFIX,omniture.walmart.com),(DOMAIN-SUFFIX,omsc.kpn.com),(DOMAIN-SUFFIX,oneline.nextday.media),(DOMAIN-SUFFIX,onl.bz),(DOMAIN-SUFFIX,pagead.l.doubleclick.net),(DOMAIN-SUFFIX,partner.everydays.de),(DOMAIN-SUFFIX,partner.o2online.de),(DOMAIN-SUFFIX,pgpartner.com),(DOMAIN-SUFFIX,pics.porn300.com),(DOMAIN-SUFFIX,prod.impartner.live),(DOMAIN-SUFFIX,promo.gramedia.com),(DOMAIN-SUFFIX,proto2ad.durasite.net),(DOMAIN-SUFFIX,pt.afl.rakuten.co.jp),(DOMAIN-SUFFIX,public-cis.exponea.com),(DOMAIN-SUFFIX,puma.112.2o7.net),(DOMAIN-SUFFIX,puzzles-games-api.gp-prod.conde.digital),(DOMAIN-SUFFIX,px.a8.net),(DOMAIN-SUFFIX,radiofrance.targetspot.com),(DOMAIN-SUFFIX,rd.bizrate.com),(DOMAIN-SUFFIX,recommender.scarabresearch.com),(DOMAIN-SUFFIX,redir.ownpage.fr),(DOMAIN-SUFFIX,redirect.appmetrica.yandex.com),(DOMAIN-SUFFIX,redirect.disqus.com),(DOMAIN-SUFFIX,ref.rbauction.com),(DOMAIN-SUFFIX,refer.discover.com),(DOMAIN-SUFFIX,remembering.ca),(DOMAIN-SUFFIX,reports.adguard.com),(DOMAIN-SUFFIX,res.ads.nicovideo.jp),(DOMAIN-SUFFIX,s.bluecore.com),(DOMAIN-SUFFIX,s.optnx.com),(DOMAIN-SUFFIX,s1.wp.com),(DOMAIN-SUFFIX,sax.sina.com.cn),(DOMAIN-SUFFIX,sbs.demdex.net),(DOMAIN-SUFFIX,secureimage.securedataimages.com),(DOMAIN-SUFFIX,sedge.nfl.com),(DOMAIN-SUFFIX,sgqcvfjvr.onet.pl),(DOMAIN-SUFFIX,smtp.focusgroupresearch.com),(DOMAIN-SUFFIX,sobot.com),(DOMAIN-SUFFIX,spartaindependent.com),(DOMAIN-SUFFIX,ssai.aniview.com),(DOMAIN-SUFFIX,stash.roistat.com),(DOMAIN-SUFFIX,stats.britishbaseball.org.uk),(DOMAIN-SUFFIX,str.hit.gemius.pl),(DOMAIN-SUFFIX,support-beacon.nakanohito.jp),(DOMAIN-SUFFIX,support-widget.nakanohito.jp),(DOMAIN-SUFFIX,surveymyopinion.researchnow.com),(DOMAIN-SUFFIX,swasc.homedepot.com),(DOMAIN-SUFFIX,tags.crwdcntrl.net),(DOMAIN-SUFFIX,taiga.maven.io),(DOMAIN-SUFFIX,tlh.gedidigital.it),(DOMAIN-SUFFIX,tms.capitalone.com),(DOMAIN-SUFFIX,torimochi.line-apps.com),(DOMAIN-SUFFIX,tr.rdrtr.com),(DOMAIN-SUFFIX,track.rutarget.ru),(DOMAIN-SUFFIX,track.webgains.com),(DOMAIN-SUFFIX,trk.ecomm.lenovo.com),(DOMAIN-SUFFIX,unsubscribe.email.premierleague.com),(DOMAIN-SUFFIX,unsubscribe.lhinsights.com),(DOMAIN-SUFFIX,used.ca),(DOMAIN-SUFFIX,validate.perfdrive.com),(DOMAIN-SUFFIX,vcentry2.valuecommerce.ne.jp),(DOMAIN-SUFFIX,vcentry3.valuecommerce.ne.jp),(DOMAIN-SUFFIX,vitacost.122.2o7.net),(DOMAIN-SUFFIX,wan.douyu.com),(DOMAIN-SUFFIX,webstatic.nero.com),(DOMAIN-SUFFIX,www.datadoghq-browser-agent.com),(DOMAIN-SUFFIX,www.dogpile.com),(DOMAIN-SUFFIX,www.googleadservices.com),(DOMAIN-SUFFIX,www.jdoqocy.com),(DOMAIN-SUFFIX,www.statcounter.com),(DOMAIN-SUFFIX,wwwimage-tve.cbsstatic.com),(DOMAIN-SUFFIX,x2.ifengimg.com))))))`

### broad-73120e52975eae36

New pattern, IP or compiled exception rule

- 目标：clash_block
- 规则：`AND,((IP-CIDR,14.29.101.169/32,no-resolve),(NOT,((OR,((DOMAIN-SUFFIX,5471782.fls.doubleclick.net),(DOMAIN-SUFFIX,79423.analytics.edgekey.net),(DOMAIN-SUFFIX,a.sellpoint.net),(DOMAIN-SUFFIX,aax-fe.amazon.co.jp),(DOMAIN-SUFFIX,ac.ebis.ne.jp),(DOMAIN-SUFFIX,acs-m.daraz.com.bd),(DOMAIN-SUFFIX,acs-m.daraz.pk),(DOMAIN-SUFFIX,action.metaffiliation.com),(DOMAIN-SUFFIX,ad.kazakinfo.com),(DOMAIN-SUFFIX,ad.ourgame.com),(DOMAIN-SUFFIX,adblock.adguard.com),(DOMAIN-SUFFIX,admin.dable.io),(DOMAIN-SUFFIX,admin.mailchimp.com),(DOMAIN-SUFFIX,adv.bloop.info),(DOMAIN-SUFFIX,advert.kf5.com),(DOMAIN-SUFFIX,afi-b.com),(DOMAIN-SUFFIX,alllaw.112.2o7.net),(DOMAIN-SUFFIX,analytics.amplitude.com),(DOMAIN-SUFFIX,analytics.cibc.com),(DOMAIN-SUFFIX,anwb.webpower.eu),(DOMAIN-SUFFIX,ap01.records.in.treasuredata.com),(DOMAIN-SUFFIX,api.ads.tvb.com),(DOMAIN-SUFFIX,api.docodoco.jp),(DOMAIN-SUFFIX,api.karte.io),(DOMAIN-SUFFIX,app-advertise.zhihuishu.com),(DOMAIN-SUFFIX,app.adjust.com),(DOMAIN-SUFFIX,app.appsflyer.com),(DOMAIN-SUFFIX,artifactory.appodeal.com),(DOMAIN-SUFFIX,awin1.com),(DOMAIN-SUFFIX,banner.dna.fi),(DOMAIN-SUFFIX,belgium.wolterskluwer.com),(DOMAIN-SUFFIX,c.office.com),(DOMAIN-SUFFIX,captcha.su.baidu.com),(DOMAIN-SUFFIX,catchup.thisisdax.com),(DOMAIN-SUFFIX,cbsi.map.fastly.net),(DOMAIN-SUFFIX,cdn.atmedia.hu),(DOMAIN-SUFFIX,cdn.datatables.net),(DOMAIN-SUFFIX,cdn.duurzaam.greenchoice.nl),(DOMAIN-SUFFIX,cdn.rozetka.com.ua),(DOMAIN-SUFFIX,chaturbate.com),(DOMAIN-SUFFIX,cindyholbrook.lpages.co),(DOMAIN-SUFFIX,citiintl.122.2o7.net),(DOMAIN-SUFFIX,cj.dotomi.com),(DOMAIN-SUFFIX,cl.link-ag.net),(DOMAIN-SUFFIX,classliving.lpages.co),(DOMAIN-SUFFIX,click.appcast.io),(DOMAIN-SUFFIX,click.avs.io),(DOMAIN-SUFFIX,click.cptrack.de),(DOMAIN-SUFFIX,click.simba.taobao.com),(DOMAIN-SUFFIX,click.trafficguard.ai),(DOMAIN-SUFFIX,click.virt.exacttarget.com),(DOMAIN-SUFFIX,clickattr.wayup.com),(DOMAIN-SUFFIX,cm-beacon.nakanohito.jp),(DOMAIN-SUFFIX,cm-widget.nakanohito.jp),(DOMAIN-SUFFIX,cmp.inmobi.com),(DOMAIN-SUFFIX,cmp.osano.com),(DOMAIN-SUFFIX,content.ingbank.pl),(DOMAIN-SUFFIX,content.viralize.tv),(DOMAIN-SUFFIX,crm-cdn.peek-cloppenburg.com),(DOMAIN-SUFFIX,cs.silverpop.com),(DOMAIN-SUFFIX,cutcaptcha.com),(DOMAIN-SUFFIX,daikoku.ebis.ne.jp),(DOMAIN-SUFFIX,data.digital.costco.ca),(DOMAIN-SUFFIX,data.digital.costco.com),(DOMAIN-SUFFIX,data.email.premierleague.com),(DOMAIN-SUFFIX,data.notify.macys.com),(DOMAIN-SUFFIX,data.orders.costco.ca),(DOMAIN-SUFFIX,data.orders.costco.com),(DOMAIN-SUFFIX,data.promo.timhortons.ca),(DOMAIN-SUFFIX,developers.google.com),(DOMAIN-SUFFIX,download.adguard.com),(DOMAIN-SUFFIX,e.customeriomail.com),(DOMAIN-SUFFIX,email.awscloud.com),(DOMAIN-SUFFIX,email.elitedangerous.com),(DOMAIN-SUFFIX,emails.educause.edu),(DOMAIN-SUFFIX,f-gear.ec-optimizer.com),(DOMAIN-SUFFIX,feed.adrelayer.com),(DOMAIN-SUFFIX,forum.notebookreview.com),(DOMAIN-SUFFIX,gate.first-id.fr),(DOMAIN-SUFFIX,get.neofinancial.com),(DOMAIN-SUFFIX,go.adjust.com),(DOMAIN-SUFFIX,go.redirectingat.com),(DOMAIN-SUFFIX,go.scorptec.com.au),(DOMAIN-SUFFIX,goto.target.com),(DOMAIN-SUFFIX,goto.walmart.com),(DOMAIN-SUFFIX,grp07.ias.rakuten.co.jp),(DOMAIN-SUFFIX,gs.statcounter.com),(DOMAIN-SUFFIX,hb.afl.rakuten.co.jp),(DOMAIN-SUFFIX,health.halodoc.com),(DOMAIN-SUFFIX,hidive.com),(DOMAIN-SUFFIX,home.focusatwill.com),(DOMAIN-SUFFIX,href.li),(DOMAIN-SUFFIX,ia.hit.interia.pl),(DOMAIN-SUFFIX,id.i2i.jp),(DOMAIN-SUFFIX,img.ads.tvb.com),(DOMAIN-SUFFIX,infra-api.newrelic.com),(DOMAIN-SUFFIX,injections.adguard.org),(DOMAIN-SUFFIX,intersport.peerius.com),(DOMAIN-SUFFIX,itoya.ec-optimizer.com),(DOMAIN-SUFFIX,js.monitor.azure.com),(DOMAIN-SUFFIX,learn.khanacademy.org),(DOMAIN-SUFFIX,link.meet5.net),(DOMAIN-SUFFIX,link.morningbrew.com),(DOMAIN-SUFFIX,link.sylikes.com),(DOMAIN-SUFFIX,linka.page),(DOMAIN-SUFFIX,links.e.theatlantic.com),(DOMAIN-SUFFIX,links.getblueshift.com),(DOMAIN-SUFFIX,local.adguard.org),(DOMAIN-SUFFIX,log.mmstat.com),(DOMAIN-SUFFIX,logentries.com),(DOMAIN-SUFFIX,login.gaijin.net),(DOMAIN-SUFFIX,login.sendpulse.com),(DOMAIN-SUFFIX,ma135-r.analytics.edgekey.net),(DOMAIN-SUFFIX,manwa.me),(DOMAIN-SUFFIX,marketing.net.idealo-partner.com),(DOMAIN-SUFFIX,media-consumer365.desigual.com),(DOMAIN-SUFFIX,my.tealiumiq.com),(DOMAIN-SUFFIX,netatmo.commander1.com),(DOMAIN-SUFFIX,news.warhammer.com),(DOMAIN-SUFFIX,nineto5mac-d.openx.net),(DOMAIN-SUFFIX,oa.tr.line.me),(DOMAIN-SUFFIX,obituaries.startribune.com),(DOMAIN-SUFFIX,obituaries.therecord.com),(DOMAIN-SUFFIX,obituaries.thestar.com),(DOMAIN-SUFFIX,obituaries.toacorn.com),(DOMAIN-SUFFIX,official.paymaya.com),(DOMAIN-SUFFIX,om-ssl.consorsbank.de),(DOMAIN-SUFFIX,omniture.walmart.com),(DOMAIN-SUFFIX,omsc.kpn.com),(DOMAIN-SUFFIX,oneline.nextday.media),(DOMAIN-SUFFIX,onl.bz),(DOMAIN-SUFFIX,pagead.l.doubleclick.net),(DOMAIN-SUFFIX,partner.everydays.de),(DOMAIN-SUFFIX,partner.o2online.de),(DOMAIN-SUFFIX,pgpartner.com),(DOMAIN-SUFFIX,pics.porn300.com),(DOMAIN-SUFFIX,prod.impartner.live),(DOMAIN-SUFFIX,promo.gramedia.com),(DOMAIN-SUFFIX,proto2ad.durasite.net),(DOMAIN-SUFFIX,pt.afl.rakuten.co.jp),(DOMAIN-SUFFIX,public-cis.exponea.com),(DOMAIN-SUFFIX,puma.112.2o7.net),(DOMAIN-SUFFIX,puzzles-games-api.gp-prod.conde.digital),(DOMAIN-SUFFIX,px.a8.net),(DOMAIN-SUFFIX,radiofrance.targetspot.com),(DOMAIN-SUFFIX,rd.bizrate.com),(DOMAIN-SUFFIX,recommender.scarabresearch.com),(DOMAIN-SUFFIX,redir.ownpage.fr),(DOMAIN-SUFFIX,redirect.appmetrica.yandex.com),(DOMAIN-SUFFIX,redirect.disqus.com),(DOMAIN-SUFFIX,ref.rbauction.com),(DOMAIN-SUFFIX,refer.discover.com),(DOMAIN-SUFFIX,remembering.ca),(DOMAIN-SUFFIX,reports.adguard.com),(DOMAIN-SUFFIX,res.ads.nicovideo.jp),(DOMAIN-SUFFIX,s.bluecore.com),(DOMAIN-SUFFIX,s.optnx.com),(DOMAIN-SUFFIX,s1.wp.com),(DOMAIN-SUFFIX,sax.sina.com.cn),(DOMAIN-SUFFIX,sbs.demdex.net),(DOMAIN-SUFFIX,secureimage.securedataimages.com),(DOMAIN-SUFFIX,sedge.nfl.com),(DOMAIN-SUFFIX,sgqcvfjvr.onet.pl),(DOMAIN-SUFFIX,smtp.focusgroupresearch.com),(DOMAIN-SUFFIX,sobot.com),(DOMAIN-SUFFIX,spartaindependent.com),(DOMAIN-SUFFIX,ssai.aniview.com),(DOMAIN-SUFFIX,stash.roistat.com),(DOMAIN-SUFFIX,stats.britishbaseball.org.uk),(DOMAIN-SUFFIX,str.hit.gemius.pl),(DOMAIN-SUFFIX,support-beacon.nakanohito.jp),(DOMAIN-SUFFIX,support-widget.nakanohito.jp),(DOMAIN-SUFFIX,surveymyopinion.researchnow.com),(DOMAIN-SUFFIX,swasc.homedepot.com),(DOMAIN-SUFFIX,tags.crwdcntrl.net),(DOMAIN-SUFFIX,taiga.maven.io),(DOMAIN-SUFFIX,tlh.gedidigital.it),(DOMAIN-SUFFIX,tms.capitalone.com),(DOMAIN-SUFFIX,torimochi.line-apps.com),(DOMAIN-SUFFIX,tr.rdrtr.com),(DOMAIN-SUFFIX,track.rutarget.ru),(DOMAIN-SUFFIX,track.webgains.com),(DOMAIN-SUFFIX,trk.ecomm.lenovo.com),(DOMAIN-SUFFIX,unsubscribe.email.premierleague.com),(DOMAIN-SUFFIX,unsubscribe.lhinsights.com),(DOMAIN-SUFFIX,used.ca),(DOMAIN-SUFFIX,validate.perfdrive.com),(DOMAIN-SUFFIX,vcentry2.valuecommerce.ne.jp),(DOMAIN-SUFFIX,vcentry3.valuecommerce.ne.jp),(DOMAIN-SUFFIX,vitacost.122.2o7.net),(DOMAIN-SUFFIX,wan.douyu.com),(DOMAIN-SUFFIX,webstatic.nero.com),(DOMAIN-SUFFIX,www.datadoghq-browser-agent.com),(DOMAIN-SUFFIX,www.dogpile.com),(DOMAIN-SUFFIX,www.googleadservices.com),(DOMAIN-SUFFIX,www.jdoqocy.com),(DOMAIN-SUFFIX,www.statcounter.com),(DOMAIN-SUFFIX,wwwimage-tve.cbsstatic.com),(DOMAIN-SUFFIX,x2.ifengimg.com))))))`

### broad-17e042b669fefbe2

New pattern, IP or compiled exception rule

- 目标：clash_block
- 规则：`AND,((IP-CIDR,182.254.116.116/32,no-resolve),(NOT,((OR,((DOMAIN-SUFFIX,5471782.fls.doubleclick.net),(DOMAIN-SUFFIX,79423.analytics.edgekey.net),(DOMAIN-SUFFIX,a.sellpoint.net),(DOMAIN-SUFFIX,aax-fe.amazon.co.jp),(DOMAIN-SUFFIX,ac.ebis.ne.jp),(DOMAIN-SUFFIX,acs-m.daraz.com.bd),(DOMAIN-SUFFIX,acs-m.daraz.pk),(DOMAIN-SUFFIX,action.metaffiliation.com),(DOMAIN-SUFFIX,ad.kazakinfo.com),(DOMAIN-SUFFIX,ad.ourgame.com),(DOMAIN-SUFFIX,adblock.adguard.com),(DOMAIN-SUFFIX,admin.dable.io),(DOMAIN-SUFFIX,admin.mailchimp.com),(DOMAIN-SUFFIX,adv.bloop.info),(DOMAIN-SUFFIX,advert.kf5.com),(DOMAIN-SUFFIX,afi-b.com),(DOMAIN-SUFFIX,alllaw.112.2o7.net),(DOMAIN-SUFFIX,analytics.amplitude.com),(DOMAIN-SUFFIX,analytics.cibc.com),(DOMAIN-SUFFIX,anwb.webpower.eu),(DOMAIN-SUFFIX,ap01.records.in.treasuredata.com),(DOMAIN-SUFFIX,api.ads.tvb.com),(DOMAIN-SUFFIX,api.docodoco.jp),(DOMAIN-SUFFIX,api.karte.io),(DOMAIN-SUFFIX,app-advertise.zhihuishu.com),(DOMAIN-SUFFIX,app.adjust.com),(DOMAIN-SUFFIX,app.appsflyer.com),(DOMAIN-SUFFIX,artifactory.appodeal.com),(DOMAIN-SUFFIX,awin1.com),(DOMAIN-SUFFIX,banner.dna.fi),(DOMAIN-SUFFIX,belgium.wolterskluwer.com),(DOMAIN-SUFFIX,c.office.com),(DOMAIN-SUFFIX,captcha.su.baidu.com),(DOMAIN-SUFFIX,catchup.thisisdax.com),(DOMAIN-SUFFIX,cbsi.map.fastly.net),(DOMAIN-SUFFIX,cdn.atmedia.hu),(DOMAIN-SUFFIX,cdn.datatables.net),(DOMAIN-SUFFIX,cdn.duurzaam.greenchoice.nl),(DOMAIN-SUFFIX,cdn.rozetka.com.ua),(DOMAIN-SUFFIX,chaturbate.com),(DOMAIN-SUFFIX,cindyholbrook.lpages.co),(DOMAIN-SUFFIX,citiintl.122.2o7.net),(DOMAIN-SUFFIX,cj.dotomi.com),(DOMAIN-SUFFIX,cl.link-ag.net),(DOMAIN-SUFFIX,classliving.lpages.co),(DOMAIN-SUFFIX,click.appcast.io),(DOMAIN-SUFFIX,click.avs.io),(DOMAIN-SUFFIX,click.cptrack.de),(DOMAIN-SUFFIX,click.simba.taobao.com),(DOMAIN-SUFFIX,click.trafficguard.ai),(DOMAIN-SUFFIX,click.virt.exacttarget.com),(DOMAIN-SUFFIX,clickattr.wayup.com),(DOMAIN-SUFFIX,cm-beacon.nakanohito.jp),(DOMAIN-SUFFIX,cm-widget.nakanohito.jp),(DOMAIN-SUFFIX,cmp.inmobi.com),(DOMAIN-SUFFIX,cmp.osano.com),(DOMAIN-SUFFIX,content.ingbank.pl),(DOMAIN-SUFFIX,content.viralize.tv),(DOMAIN-SUFFIX,crm-cdn.peek-cloppenburg.com),(DOMAIN-SUFFIX,cs.silverpop.com),(DOMAIN-SUFFIX,cutcaptcha.com),(DOMAIN-SUFFIX,daikoku.ebis.ne.jp),(DOMAIN-SUFFIX,data.digital.costco.ca),(DOMAIN-SUFFIX,data.digital.costco.com),(DOMAIN-SUFFIX,data.email.premierleague.com),(DOMAIN-SUFFIX,data.notify.macys.com),(DOMAIN-SUFFIX,data.orders.costco.ca),(DOMAIN-SUFFIX,data.orders.costco.com),(DOMAIN-SUFFIX,data.promo.timhortons.ca),(DOMAIN-SUFFIX,developers.google.com),(DOMAIN-SUFFIX,download.adguard.com),(DOMAIN-SUFFIX,e.customeriomail.com),(DOMAIN-SUFFIX,email.awscloud.com),(DOMAIN-SUFFIX,email.elitedangerous.com),(DOMAIN-SUFFIX,emails.educause.edu),(DOMAIN-SUFFIX,f-gear.ec-optimizer.com),(DOMAIN-SUFFIX,feed.adrelayer.com),(DOMAIN-SUFFIX,forum.notebookreview.com),(DOMAIN-SUFFIX,gate.first-id.fr),(DOMAIN-SUFFIX,get.neofinancial.com),(DOMAIN-SUFFIX,go.adjust.com),(DOMAIN-SUFFIX,go.redirectingat.com),(DOMAIN-SUFFIX,go.scorptec.com.au),(DOMAIN-SUFFIX,goto.target.com),(DOMAIN-SUFFIX,goto.walmart.com),(DOMAIN-SUFFIX,grp07.ias.rakuten.co.jp),(DOMAIN-SUFFIX,gs.statcounter.com),(DOMAIN-SUFFIX,hb.afl.rakuten.co.jp),(DOMAIN-SUFFIX,health.halodoc.com),(DOMAIN-SUFFIX,hidive.com),(DOMAIN-SUFFIX,home.focusatwill.com),(DOMAIN-SUFFIX,href.li),(DOMAIN-SUFFIX,ia.hit.interia.pl),(DOMAIN-SUFFIX,id.i2i.jp),(DOMAIN-SUFFIX,img.ads.tvb.com),(DOMAIN-SUFFIX,infra-api.newrelic.com),(DOMAIN-SUFFIX,injections.adguard.org),(DOMAIN-SUFFIX,intersport.peerius.com),(DOMAIN-SUFFIX,itoya.ec-optimizer.com),(DOMAIN-SUFFIX,js.monitor.azure.com),(DOMAIN-SUFFIX,learn.khanacademy.org),(DOMAIN-SUFFIX,link.meet5.net),(DOMAIN-SUFFIX,link.morningbrew.com),(DOMAIN-SUFFIX,link.sylikes.com),(DOMAIN-SUFFIX,linka.page),(DOMAIN-SUFFIX,links.e.theatlantic.com),(DOMAIN-SUFFIX,links.getblueshift.com),(DOMAIN-SUFFIX,local.adguard.org),(DOMAIN-SUFFIX,log.mmstat.com),(DOMAIN-SUFFIX,logentries.com),(DOMAIN-SUFFIX,login.gaijin.net),(DOMAIN-SUFFIX,login.sendpulse.com),(DOMAIN-SUFFIX,ma135-r.analytics.edgekey.net),(DOMAIN-SUFFIX,manwa.me),(DOMAIN-SUFFIX,marketing.net.idealo-partner.com),(DOMAIN-SUFFIX,media-consumer365.desigual.com),(DOMAIN-SUFFIX,my.tealiumiq.com),(DOMAIN-SUFFIX,netatmo.commander1.com),(DOMAIN-SUFFIX,news.warhammer.com),(DOMAIN-SUFFIX,nineto5mac-d.openx.net),(DOMAIN-SUFFIX,oa.tr.line.me),(DOMAIN-SUFFIX,obituaries.startribune.com),(DOMAIN-SUFFIX,obituaries.therecord.com),(DOMAIN-SUFFIX,obituaries.thestar.com),(DOMAIN-SUFFIX,obituaries.toacorn.com),(DOMAIN-SUFFIX,official.paymaya.com),(DOMAIN-SUFFIX,om-ssl.consorsbank.de),(DOMAIN-SUFFIX,omniture.walmart.com),(DOMAIN-SUFFIX,omsc.kpn.com),(DOMAIN-SUFFIX,oneline.nextday.media),(DOMAIN-SUFFIX,onl.bz),(DOMAIN-SUFFIX,pagead.l.doubleclick.net),(DOMAIN-SUFFIX,partner.everydays.de),(DOMAIN-SUFFIX,partner.o2online.de),(DOMAIN-SUFFIX,pgpartner.com),(DOMAIN-SUFFIX,pics.porn300.com),(DOMAIN-SUFFIX,prod.impartner.live),(DOMAIN-SUFFIX,promo.gramedia.com),(DOMAIN-SUFFIX,proto2ad.durasite.net),(DOMAIN-SUFFIX,pt.afl.rakuten.co.jp),(DOMAIN-SUFFIX,public-cis.exponea.com),(DOMAIN-SUFFIX,puma.112.2o7.net),(DOMAIN-SUFFIX,puzzles-games-api.gp-prod.conde.digital),(DOMAIN-SUFFIX,px.a8.net),(DOMAIN-SUFFIX,radiofrance.targetspot.com),(DOMAIN-SUFFIX,rd.bizrate.com),(DOMAIN-SUFFIX,recommender.scarabresearch.com),(DOMAIN-SUFFIX,redir.ownpage.fr),(DOMAIN-SUFFIX,redirect.appmetrica.yandex.com),(DOMAIN-SUFFIX,redirect.disqus.com),(DOMAIN-SUFFIX,ref.rbauction.com),(DOMAIN-SUFFIX,refer.discover.com),(DOMAIN-SUFFIX,remembering.ca),(DOMAIN-SUFFIX,reports.adguard.com),(DOMAIN-SUFFIX,res.ads.nicovideo.jp),(DOMAIN-SUFFIX,s.bluecore.com),(DOMAIN-SUFFIX,s.optnx.com),(DOMAIN-SUFFIX,s1.wp.com),(DOMAIN-SUFFIX,sax.sina.com.cn),(DOMAIN-SUFFIX,sbs.demdex.net),(DOMAIN-SUFFIX,secureimage.securedataimages.com),(DOMAIN-SUFFIX,sedge.nfl.com),(DOMAIN-SUFFIX,sgqcvfjvr.onet.pl),(DOMAIN-SUFFIX,smtp.focusgroupresearch.com),(DOMAIN-SUFFIX,sobot.com),(DOMAIN-SUFFIX,spartaindependent.com),(DOMAIN-SUFFIX,ssai.aniview.com),(DOMAIN-SUFFIX,stash.roistat.com),(DOMAIN-SUFFIX,stats.britishbaseball.org.uk),(DOMAIN-SUFFIX,str.hit.gemius.pl),(DOMAIN-SUFFIX,support-beacon.nakanohito.jp),(DOMAIN-SUFFIX,support-widget.nakanohito.jp),(DOMAIN-SUFFIX,surveymyopinion.researchnow.com),(DOMAIN-SUFFIX,swasc.homedepot.com),(DOMAIN-SUFFIX,tags.crwdcntrl.net),(DOMAIN-SUFFIX,taiga.maven.io),(DOMAIN-SUFFIX,tlh.gedidigital.it),(DOMAIN-SUFFIX,tms.capitalone.com),(DOMAIN-SUFFIX,torimochi.line-apps.com),(DOMAIN-SUFFIX,tr.rdrtr.com),(DOMAIN-SUFFIX,track.rutarget.ru),(DOMAIN-SUFFIX,track.webgains.com),(DOMAIN-SUFFIX,trk.ecomm.lenovo.com),(DOMAIN-SUFFIX,unsubscribe.email.premierleague.com),(DOMAIN-SUFFIX,unsubscribe.lhinsights.com),(DOMAIN-SUFFIX,used.ca),(DOMAIN-SUFFIX,validate.perfdrive.com),(DOMAIN-SUFFIX,vcentry2.valuecommerce.ne.jp),(DOMAIN-SUFFIX,vcentry3.valuecommerce.ne.jp),(DOMAIN-SUFFIX,vitacost.122.2o7.net),(DOMAIN-SUFFIX,wan.douyu.com),(DOMAIN-SUFFIX,webstatic.nero.com),(DOMAIN-SUFFIX,www.datadoghq-browser-agent.com),(DOMAIN-SUFFIX,www.dogpile.com),(DOMAIN-SUFFIX,www.googleadservices.com),(DOMAIN-SUFFIX,www.jdoqocy.com),(DOMAIN-SUFFIX,www.statcounter.com),(DOMAIN-SUFFIX,wwwimage-tve.cbsstatic.com),(DOMAIN-SUFFIX,x2.ifengimg.com))))))`

### broad-8af501922b036a53

New pattern, IP or compiled exception rule

- 目标：clash_block
- 规则：`AND,((IP-CIDR,203.205.137.89/32,no-resolve),(NOT,((OR,((DOMAIN-SUFFIX,5471782.fls.doubleclick.net),(DOMAIN-SUFFIX,79423.analytics.edgekey.net),(DOMAIN-SUFFIX,a.sellpoint.net),(DOMAIN-SUFFIX,aax-fe.amazon.co.jp),(DOMAIN-SUFFIX,ac.ebis.ne.jp),(DOMAIN-SUFFIX,acs-m.daraz.com.bd),(DOMAIN-SUFFIX,acs-m.daraz.pk),(DOMAIN-SUFFIX,action.metaffiliation.com),(DOMAIN-SUFFIX,ad.kazakinfo.com),(DOMAIN-SUFFIX,ad.ourgame.com),(DOMAIN-SUFFIX,adblock.adguard.com),(DOMAIN-SUFFIX,admin.dable.io),(DOMAIN-SUFFIX,admin.mailchimp.com),(DOMAIN-SUFFIX,adv.bloop.info),(DOMAIN-SUFFIX,advert.kf5.com),(DOMAIN-SUFFIX,afi-b.com),(DOMAIN-SUFFIX,alllaw.112.2o7.net),(DOMAIN-SUFFIX,analytics.amplitude.com),(DOMAIN-SUFFIX,analytics.cibc.com),(DOMAIN-SUFFIX,anwb.webpower.eu),(DOMAIN-SUFFIX,ap01.records.in.treasuredata.com),(DOMAIN-SUFFIX,api.ads.tvb.com),(DOMAIN-SUFFIX,api.docodoco.jp),(DOMAIN-SUFFIX,api.karte.io),(DOMAIN-SUFFIX,app-advertise.zhihuishu.com),(DOMAIN-SUFFIX,app.adjust.com),(DOMAIN-SUFFIX,app.appsflyer.com),(DOMAIN-SUFFIX,artifactory.appodeal.com),(DOMAIN-SUFFIX,awin1.com),(DOMAIN-SUFFIX,banner.dna.fi),(DOMAIN-SUFFIX,belgium.wolterskluwer.com),(DOMAIN-SUFFIX,c.office.com),(DOMAIN-SUFFIX,captcha.su.baidu.com),(DOMAIN-SUFFIX,catchup.thisisdax.com),(DOMAIN-SUFFIX,cbsi.map.fastly.net),(DOMAIN-SUFFIX,cdn.atmedia.hu),(DOMAIN-SUFFIX,cdn.datatables.net),(DOMAIN-SUFFIX,cdn.duurzaam.greenchoice.nl),(DOMAIN-SUFFIX,cdn.rozetka.com.ua),(DOMAIN-SUFFIX,chaturbate.com),(DOMAIN-SUFFIX,cindyholbrook.lpages.co),(DOMAIN-SUFFIX,citiintl.122.2o7.net),(DOMAIN-SUFFIX,cj.dotomi.com),(DOMAIN-SUFFIX,cl.link-ag.net),(DOMAIN-SUFFIX,classliving.lpages.co),(DOMAIN-SUFFIX,click.appcast.io),(DOMAIN-SUFFIX,click.avs.io),(DOMAIN-SUFFIX,click.cptrack.de),(DOMAIN-SUFFIX,click.simba.taobao.com),(DOMAIN-SUFFIX,click.trafficguard.ai),(DOMAIN-SUFFIX,click.virt.exacttarget.com),(DOMAIN-SUFFIX,clickattr.wayup.com),(DOMAIN-SUFFIX,cm-beacon.nakanohito.jp),(DOMAIN-SUFFIX,cm-widget.nakanohito.jp),(DOMAIN-SUFFIX,cmp.inmobi.com),(DOMAIN-SUFFIX,cmp.osano.com),(DOMAIN-SUFFIX,content.ingbank.pl),(DOMAIN-SUFFIX,content.viralize.tv),(DOMAIN-SUFFIX,crm-cdn.peek-cloppenburg.com),(DOMAIN-SUFFIX,cs.silverpop.com),(DOMAIN-SUFFIX,cutcaptcha.com),(DOMAIN-SUFFIX,daikoku.ebis.ne.jp),(DOMAIN-SUFFIX,data.digital.costco.ca),(DOMAIN-SUFFIX,data.digital.costco.com),(DOMAIN-SUFFIX,data.email.premierleague.com),(DOMAIN-SUFFIX,data.notify.macys.com),(DOMAIN-SUFFIX,data.orders.costco.ca),(DOMAIN-SUFFIX,data.orders.costco.com),(DOMAIN-SUFFIX,data.promo.timhortons.ca),(DOMAIN-SUFFIX,developers.google.com),(DOMAIN-SUFFIX,download.adguard.com),(DOMAIN-SUFFIX,e.customeriomail.com),(DOMAIN-SUFFIX,email.awscloud.com),(DOMAIN-SUFFIX,email.elitedangerous.com),(DOMAIN-SUFFIX,emails.educause.edu),(DOMAIN-SUFFIX,f-gear.ec-optimizer.com),(DOMAIN-SUFFIX,feed.adrelayer.com),(DOMAIN-SUFFIX,forum.notebookreview.com),(DOMAIN-SUFFIX,gate.first-id.fr),(DOMAIN-SUFFIX,get.neofinancial.com),(DOMAIN-SUFFIX,go.adjust.com),(DOMAIN-SUFFIX,go.redirectingat.com),(DOMAIN-SUFFIX,go.scorptec.com.au),(DOMAIN-SUFFIX,goto.target.com),(DOMAIN-SUFFIX,goto.walmart.com),(DOMAIN-SUFFIX,grp07.ias.rakuten.co.jp),(DOMAIN-SUFFIX,gs.statcounter.com),(DOMAIN-SUFFIX,hb.afl.rakuten.co.jp),(DOMAIN-SUFFIX,health.halodoc.com),(DOMAIN-SUFFIX,hidive.com),(DOMAIN-SUFFIX,home.focusatwill.com),(DOMAIN-SUFFIX,href.li),(DOMAIN-SUFFIX,ia.hit.interia.pl),(DOMAIN-SUFFIX,id.i2i.jp),(DOMAIN-SUFFIX,img.ads.tvb.com),(DOMAIN-SUFFIX,infra-api.newrelic.com),(DOMAIN-SUFFIX,injections.adguard.org),(DOMAIN-SUFFIX,intersport.peerius.com),(DOMAIN-SUFFIX,itoya.ec-optimizer.com),(DOMAIN-SUFFIX,js.monitor.azure.com),(DOMAIN-SUFFIX,learn.khanacademy.org),(DOMAIN-SUFFIX,link.meet5.net),(DOMAIN-SUFFIX,link.morningbrew.com),(DOMAIN-SUFFIX,link.sylikes.com),(DOMAIN-SUFFIX,linka.page),(DOMAIN-SUFFIX,links.e.theatlantic.com),(DOMAIN-SUFFIX,links.getblueshift.com),(DOMAIN-SUFFIX,local.adguard.org),(DOMAIN-SUFFIX,log.mmstat.com),(DOMAIN-SUFFIX,logentries.com),(DOMAIN-SUFFIX,login.gaijin.net),(DOMAIN-SUFFIX,login.sendpulse.com),(DOMAIN-SUFFIX,ma135-r.analytics.edgekey.net),(DOMAIN-SUFFIX,manwa.me),(DOMAIN-SUFFIX,marketing.net.idealo-partner.com),(DOMAIN-SUFFIX,media-consumer365.desigual.com),(DOMAIN-SUFFIX,my.tealiumiq.com),(DOMAIN-SUFFIX,netatmo.commander1.com),(DOMAIN-SUFFIX,news.warhammer.com),(DOMAIN-SUFFIX,nineto5mac-d.openx.net),(DOMAIN-SUFFIX,oa.tr.line.me),(DOMAIN-SUFFIX,obituaries.startribune.com),(DOMAIN-SUFFIX,obituaries.therecord.com),(DOMAIN-SUFFIX,obituaries.thestar.com),(DOMAIN-SUFFIX,obituaries.toacorn.com),(DOMAIN-SUFFIX,official.paymaya.com),(DOMAIN-SUFFIX,om-ssl.consorsbank.de),(DOMAIN-SUFFIX,omniture.walmart.com),(DOMAIN-SUFFIX,omsc.kpn.com),(DOMAIN-SUFFIX,oneline.nextday.media),(DOMAIN-SUFFIX,onl.bz),(DOMAIN-SUFFIX,pagead.l.doubleclick.net),(DOMAIN-SUFFIX,partner.everydays.de),(DOMAIN-SUFFIX,partner.o2online.de),(DOMAIN-SUFFIX,pgpartner.com),(DOMAIN-SUFFIX,pics.porn300.com),(DOMAIN-SUFFIX,prod.impartner.live),(DOMAIN-SUFFIX,promo.gramedia.com),(DOMAIN-SUFFIX,proto2ad.durasite.net),(DOMAIN-SUFFIX,pt.afl.rakuten.co.jp),(DOMAIN-SUFFIX,public-cis.exponea.com),(DOMAIN-SUFFIX,puma.112.2o7.net),(DOMAIN-SUFFIX,puzzles-games-api.gp-prod.conde.digital),(DOMAIN-SUFFIX,px.a8.net),(DOMAIN-SUFFIX,radiofrance.targetspot.com),(DOMAIN-SUFFIX,rd.bizrate.com),(DOMAIN-SUFFIX,recommender.scarabresearch.com),(DOMAIN-SUFFIX,redir.ownpage.fr),(DOMAIN-SUFFIX,redirect.appmetrica.yandex.com),(DOMAIN-SUFFIX,redirect.disqus.com),(DOMAIN-SUFFIX,ref.rbauction.com),(DOMAIN-SUFFIX,refer.discover.com),(DOMAIN-SUFFIX,remembering.ca),(DOMAIN-SUFFIX,reports.adguard.com),(DOMAIN-SUFFIX,res.ads.nicovideo.jp),(DOMAIN-SUFFIX,s.bluecore.com),(DOMAIN-SUFFIX,s.optnx.com),(DOMAIN-SUFFIX,s1.wp.com),(DOMAIN-SUFFIX,sax.sina.com.cn),(DOMAIN-SUFFIX,sbs.demdex.net),(DOMAIN-SUFFIX,secureimage.securedataimages.com),(DOMAIN-SUFFIX,sedge.nfl.com),(DOMAIN-SUFFIX,sgqcvfjvr.onet.pl),(DOMAIN-SUFFIX,smtp.focusgroupresearch.com),(DOMAIN-SUFFIX,sobot.com),(DOMAIN-SUFFIX,spartaindependent.com),(DOMAIN-SUFFIX,ssai.aniview.com),(DOMAIN-SUFFIX,stash.roistat.com),(DOMAIN-SUFFIX,stats.britishbaseball.org.uk),(DOMAIN-SUFFIX,str.hit.gemius.pl),(DOMAIN-SUFFIX,support-beacon.nakanohito.jp),(DOMAIN-SUFFIX,support-widget.nakanohito.jp),(DOMAIN-SUFFIX,surveymyopinion.researchnow.com),(DOMAIN-SUFFIX,swasc.homedepot.com),(DOMAIN-SUFFIX,tags.crwdcntrl.net),(DOMAIN-SUFFIX,taiga.maven.io),(DOMAIN-SUFFIX,tlh.gedidigital.it),(DOMAIN-SUFFIX,tms.capitalone.com),(DOMAIN-SUFFIX,torimochi.line-apps.com),(DOMAIN-SUFFIX,tr.rdrtr.com),(DOMAIN-SUFFIX,track.rutarget.ru),(DOMAIN-SUFFIX,track.webgains.com),(DOMAIN-SUFFIX,trk.ecomm.lenovo.com),(DOMAIN-SUFFIX,unsubscribe.email.premierleague.com),(DOMAIN-SUFFIX,unsubscribe.lhinsights.com),(DOMAIN-SUFFIX,used.ca),(DOMAIN-SUFFIX,validate.perfdrive.com),(DOMAIN-SUFFIX,vcentry2.valuecommerce.ne.jp),(DOMAIN-SUFFIX,vcentry3.valuecommerce.ne.jp),(DOMAIN-SUFFIX,vitacost.122.2o7.net),(DOMAIN-SUFFIX,wan.douyu.com),(DOMAIN-SUFFIX,webstatic.nero.com),(DOMAIN-SUFFIX,www.datadoghq-browser-agent.com),(DOMAIN-SUFFIX,www.dogpile.com),(DOMAIN-SUFFIX,www.googleadservices.com),(DOMAIN-SUFFIX,www.jdoqocy.com),(DOMAIN-SUFFIX,www.statcounter.com),(DOMAIN-SUFFIX,wwwimage-tve.cbsstatic.com),(DOMAIN-SUFFIX,x2.ifengimg.com))))))`

### broad-8acac55fccd271da

New pattern, IP or compiled exception rule

- 目标：clash_block
- 规则：`AND,((IP-CIDR,218.77.192.51/32,no-resolve),(NOT,((OR,((DOMAIN-SUFFIX,5471782.fls.doubleclick.net),(DOMAIN-SUFFIX,79423.analytics.edgekey.net),(DOMAIN-SUFFIX,a.sellpoint.net),(DOMAIN-SUFFIX,aax-fe.amazon.co.jp),(DOMAIN-SUFFIX,ac.ebis.ne.jp),(DOMAIN-SUFFIX,acs-m.daraz.com.bd),(DOMAIN-SUFFIX,acs-m.daraz.pk),(DOMAIN-SUFFIX,action.metaffiliation.com),(DOMAIN-SUFFIX,ad.kazakinfo.com),(DOMAIN-SUFFIX,ad.ourgame.com),(DOMAIN-SUFFIX,adblock.adguard.com),(DOMAIN-SUFFIX,admin.dable.io),(DOMAIN-SUFFIX,admin.mailchimp.com),(DOMAIN-SUFFIX,adv.bloop.info),(DOMAIN-SUFFIX,advert.kf5.com),(DOMAIN-SUFFIX,afi-b.com),(DOMAIN-SUFFIX,alllaw.112.2o7.net),(DOMAIN-SUFFIX,analytics.amplitude.com),(DOMAIN-SUFFIX,analytics.cibc.com),(DOMAIN-SUFFIX,anwb.webpower.eu),(DOMAIN-SUFFIX,ap01.records.in.treasuredata.com),(DOMAIN-SUFFIX,api.ads.tvb.com),(DOMAIN-SUFFIX,api.docodoco.jp),(DOMAIN-SUFFIX,api.karte.io),(DOMAIN-SUFFIX,app-advertise.zhihuishu.com),(DOMAIN-SUFFIX,app.adjust.com),(DOMAIN-SUFFIX,app.appsflyer.com),(DOMAIN-SUFFIX,artifactory.appodeal.com),(DOMAIN-SUFFIX,awin1.com),(DOMAIN-SUFFIX,banner.dna.fi),(DOMAIN-SUFFIX,belgium.wolterskluwer.com),(DOMAIN-SUFFIX,c.office.com),(DOMAIN-SUFFIX,captcha.su.baidu.com),(DOMAIN-SUFFIX,catchup.thisisdax.com),(DOMAIN-SUFFIX,cbsi.map.fastly.net),(DOMAIN-SUFFIX,cdn.atmedia.hu),(DOMAIN-SUFFIX,cdn.datatables.net),(DOMAIN-SUFFIX,cdn.duurzaam.greenchoice.nl),(DOMAIN-SUFFIX,cdn.rozetka.com.ua),(DOMAIN-SUFFIX,chaturbate.com),(DOMAIN-SUFFIX,cindyholbrook.lpages.co),(DOMAIN-SUFFIX,citiintl.122.2o7.net),(DOMAIN-SUFFIX,cj.dotomi.com),(DOMAIN-SUFFIX,cl.link-ag.net),(DOMAIN-SUFFIX,classliving.lpages.co),(DOMAIN-SUFFIX,click.appcast.io),(DOMAIN-SUFFIX,click.avs.io),(DOMAIN-SUFFIX,click.cptrack.de),(DOMAIN-SUFFIX,click.simba.taobao.com),(DOMAIN-SUFFIX,click.trafficguard.ai),(DOMAIN-SUFFIX,click.virt.exacttarget.com),(DOMAIN-SUFFIX,clickattr.wayup.com),(DOMAIN-SUFFIX,cm-beacon.nakanohito.jp),(DOMAIN-SUFFIX,cm-widget.nakanohito.jp),(DOMAIN-SUFFIX,cmp.inmobi.com),(DOMAIN-SUFFIX,cmp.osano.com),(DOMAIN-SUFFIX,content.ingbank.pl),(DOMAIN-SUFFIX,content.viralize.tv),(DOMAIN-SUFFIX,crm-cdn.peek-cloppenburg.com),(DOMAIN-SUFFIX,cs.silverpop.com),(DOMAIN-SUFFIX,cutcaptcha.com),(DOMAIN-SUFFIX,daikoku.ebis.ne.jp),(DOMAIN-SUFFIX,data.digital.costco.ca),(DOMAIN-SUFFIX,data.digital.costco.com),(DOMAIN-SUFFIX,data.email.premierleague.com),(DOMAIN-SUFFIX,data.notify.macys.com),(DOMAIN-SUFFIX,data.orders.costco.ca),(DOMAIN-SUFFIX,data.orders.costco.com),(DOMAIN-SUFFIX,data.promo.timhortons.ca),(DOMAIN-SUFFIX,developers.google.com),(DOMAIN-SUFFIX,download.adguard.com),(DOMAIN-SUFFIX,e.customeriomail.com),(DOMAIN-SUFFIX,email.awscloud.com),(DOMAIN-SUFFIX,email.elitedangerous.com),(DOMAIN-SUFFIX,emails.educause.edu),(DOMAIN-SUFFIX,f-gear.ec-optimizer.com),(DOMAIN-SUFFIX,feed.adrelayer.com),(DOMAIN-SUFFIX,forum.notebookreview.com),(DOMAIN-SUFFIX,gate.first-id.fr),(DOMAIN-SUFFIX,get.neofinancial.com),(DOMAIN-SUFFIX,go.adjust.com),(DOMAIN-SUFFIX,go.redirectingat.com),(DOMAIN-SUFFIX,go.scorptec.com.au),(DOMAIN-SUFFIX,goto.target.com),(DOMAIN-SUFFIX,goto.walmart.com),(DOMAIN-SUFFIX,grp07.ias.rakuten.co.jp),(DOMAIN-SUFFIX,gs.statcounter.com),(DOMAIN-SUFFIX,hb.afl.rakuten.co.jp),(DOMAIN-SUFFIX,health.halodoc.com),(DOMAIN-SUFFIX,hidive.com),(DOMAIN-SUFFIX,home.focusatwill.com),(DOMAIN-SUFFIX,href.li),(DOMAIN-SUFFIX,ia.hit.interia.pl),(DOMAIN-SUFFIX,id.i2i.jp),(DOMAIN-SUFFIX,img.ads.tvb.com),(DOMAIN-SUFFIX,infra-api.newrelic.com),(DOMAIN-SUFFIX,injections.adguard.org),(DOMAIN-SUFFIX,intersport.peerius.com),(DOMAIN-SUFFIX,itoya.ec-optimizer.com),(DOMAIN-SUFFIX,js.monitor.azure.com),(DOMAIN-SUFFIX,learn.khanacademy.org),(DOMAIN-SUFFIX,link.meet5.net),(DOMAIN-SUFFIX,link.morningbrew.com),(DOMAIN-SUFFIX,link.sylikes.com),(DOMAIN-SUFFIX,linka.page),(DOMAIN-SUFFIX,links.e.theatlantic.com),(DOMAIN-SUFFIX,links.getblueshift.com),(DOMAIN-SUFFIX,local.adguard.org),(DOMAIN-SUFFIX,log.mmstat.com),(DOMAIN-SUFFIX,logentries.com),(DOMAIN-SUFFIX,login.gaijin.net),(DOMAIN-SUFFIX,login.sendpulse.com),(DOMAIN-SUFFIX,ma135-r.analytics.edgekey.net),(DOMAIN-SUFFIX,manwa.me),(DOMAIN-SUFFIX,marketing.net.idealo-partner.com),(DOMAIN-SUFFIX,media-consumer365.desigual.com),(DOMAIN-SUFFIX,my.tealiumiq.com),(DOMAIN-SUFFIX,netatmo.commander1.com),(DOMAIN-SUFFIX,news.warhammer.com),(DOMAIN-SUFFIX,nineto5mac-d.openx.net),(DOMAIN-SUFFIX,oa.tr.line.me),(DOMAIN-SUFFIX,obituaries.startribune.com),(DOMAIN-SUFFIX,obituaries.therecord.com),(DOMAIN-SUFFIX,obituaries.thestar.com),(DOMAIN-SUFFIX,obituaries.toacorn.com),(DOMAIN-SUFFIX,official.paymaya.com),(DOMAIN-SUFFIX,om-ssl.consorsbank.de),(DOMAIN-SUFFIX,omniture.walmart.com),(DOMAIN-SUFFIX,omsc.kpn.com),(DOMAIN-SUFFIX,oneline.nextday.media),(DOMAIN-SUFFIX,onl.bz),(DOMAIN-SUFFIX,pagead.l.doubleclick.net),(DOMAIN-SUFFIX,partner.everydays.de),(DOMAIN-SUFFIX,partner.o2online.de),(DOMAIN-SUFFIX,pgpartner.com),(DOMAIN-SUFFIX,pics.porn300.com),(DOMAIN-SUFFIX,prod.impartner.live),(DOMAIN-SUFFIX,promo.gramedia.com),(DOMAIN-SUFFIX,proto2ad.durasite.net),(DOMAIN-SUFFIX,pt.afl.rakuten.co.jp),(DOMAIN-SUFFIX,public-cis.exponea.com),(DOMAIN-SUFFIX,puma.112.2o7.net),(DOMAIN-SUFFIX,puzzles-games-api.gp-prod.conde.digital),(DOMAIN-SUFFIX,px.a8.net),(DOMAIN-SUFFIX,radiofrance.targetspot.com),(DOMAIN-SUFFIX,rd.bizrate.com),(DOMAIN-SUFFIX,recommender.scarabresearch.com),(DOMAIN-SUFFIX,redir.ownpage.fr),(DOMAIN-SUFFIX,redirect.appmetrica.yandex.com),(DOMAIN-SUFFIX,redirect.disqus.com),(DOMAIN-SUFFIX,ref.rbauction.com),(DOMAIN-SUFFIX,refer.discover.com),(DOMAIN-SUFFIX,remembering.ca),(DOMAIN-SUFFIX,reports.adguard.com),(DOMAIN-SUFFIX,res.ads.nicovideo.jp),(DOMAIN-SUFFIX,s.bluecore.com),(DOMAIN-SUFFIX,s.optnx.com),(DOMAIN-SUFFIX,s1.wp.com),(DOMAIN-SUFFIX,sax.sina.com.cn),(DOMAIN-SUFFIX,sbs.demdex.net),(DOMAIN-SUFFIX,secureimage.securedataimages.com),(DOMAIN-SUFFIX,sedge.nfl.com),(DOMAIN-SUFFIX,sgqcvfjvr.onet.pl),(DOMAIN-SUFFIX,smtp.focusgroupresearch.com),(DOMAIN-SUFFIX,sobot.com),(DOMAIN-SUFFIX,spartaindependent.com),(DOMAIN-SUFFIX,ssai.aniview.com),(DOMAIN-SUFFIX,stash.roistat.com),(DOMAIN-SUFFIX,stats.britishbaseball.org.uk),(DOMAIN-SUFFIX,str.hit.gemius.pl),(DOMAIN-SUFFIX,support-beacon.nakanohito.jp),(DOMAIN-SUFFIX,support-widget.nakanohito.jp),(DOMAIN-SUFFIX,surveymyopinion.researchnow.com),(DOMAIN-SUFFIX,swasc.homedepot.com),(DOMAIN-SUFFIX,tags.crwdcntrl.net),(DOMAIN-SUFFIX,taiga.maven.io),(DOMAIN-SUFFIX,tlh.gedidigital.it),(DOMAIN-SUFFIX,tms.capitalone.com),(DOMAIN-SUFFIX,torimochi.line-apps.com),(DOMAIN-SUFFIX,tr.rdrtr.com),(DOMAIN-SUFFIX,track.rutarget.ru),(DOMAIN-SUFFIX,track.webgains.com),(DOMAIN-SUFFIX,trk.ecomm.lenovo.com),(DOMAIN-SUFFIX,unsubscribe.email.premierleague.com),(DOMAIN-SUFFIX,unsubscribe.lhinsights.com),(DOMAIN-SUFFIX,used.ca),(DOMAIN-SUFFIX,validate.perfdrive.com),(DOMAIN-SUFFIX,vcentry2.valuecommerce.ne.jp),(DOMAIN-SUFFIX,vcentry3.valuecommerce.ne.jp),(DOMAIN-SUFFIX,vitacost.122.2o7.net),(DOMAIN-SUFFIX,wan.douyu.com),(DOMAIN-SUFFIX,webstatic.nero.com),(DOMAIN-SUFFIX,www.datadoghq-browser-agent.com),(DOMAIN-SUFFIX,www.dogpile.com),(DOMAIN-SUFFIX,www.googleadservices.com),(DOMAIN-SUFFIX,www.jdoqocy.com),(DOMAIN-SUFFIX,www.statcounter.com),(DOMAIN-SUFFIX,wwwimage-tve.cbsstatic.com),(DOMAIN-SUFFIX,x2.ifengimg.com))))))`

### broad-a1116e2b9fa88062

New pattern, IP or compiled exception rule

- 目标：clash_block
- 规则：`AND,((IP-CIDR,38.190.225.166/32,no-resolve),(NOT,((OR,((DOMAIN-SUFFIX,5471782.fls.doubleclick.net),(DOMAIN-SUFFIX,79423.analytics.edgekey.net),(DOMAIN-SUFFIX,a.sellpoint.net),(DOMAIN-SUFFIX,aax-fe.amazon.co.jp),(DOMAIN-SUFFIX,ac.ebis.ne.jp),(DOMAIN-SUFFIX,acs-m.daraz.com.bd),(DOMAIN-SUFFIX,acs-m.daraz.pk),(DOMAIN-SUFFIX,action.metaffiliation.com),(DOMAIN-SUFFIX,ad.kazakinfo.com),(DOMAIN-SUFFIX,ad.ourgame.com),(DOMAIN-SUFFIX,adblock.adguard.com),(DOMAIN-SUFFIX,admin.dable.io),(DOMAIN-SUFFIX,admin.mailchimp.com),(DOMAIN-SUFFIX,adv.bloop.info),(DOMAIN-SUFFIX,advert.kf5.com),(DOMAIN-SUFFIX,afi-b.com),(DOMAIN-SUFFIX,alllaw.112.2o7.net),(DOMAIN-SUFFIX,analytics.amplitude.com),(DOMAIN-SUFFIX,analytics.cibc.com),(DOMAIN-SUFFIX,anwb.webpower.eu),(DOMAIN-SUFFIX,ap01.records.in.treasuredata.com),(DOMAIN-SUFFIX,api.ads.tvb.com),(DOMAIN-SUFFIX,api.docodoco.jp),(DOMAIN-SUFFIX,api.karte.io),(DOMAIN-SUFFIX,app-advertise.zhihuishu.com),(DOMAIN-SUFFIX,app.adjust.com),(DOMAIN-SUFFIX,app.appsflyer.com),(DOMAIN-SUFFIX,artifactory.appodeal.com),(DOMAIN-SUFFIX,awin1.com),(DOMAIN-SUFFIX,banner.dna.fi),(DOMAIN-SUFFIX,belgium.wolterskluwer.com),(DOMAIN-SUFFIX,c.office.com),(DOMAIN-SUFFIX,captcha.su.baidu.com),(DOMAIN-SUFFIX,catchup.thisisdax.com),(DOMAIN-SUFFIX,cbsi.map.fastly.net),(DOMAIN-SUFFIX,cdn.atmedia.hu),(DOMAIN-SUFFIX,cdn.datatables.net),(DOMAIN-SUFFIX,cdn.duurzaam.greenchoice.nl),(DOMAIN-SUFFIX,cdn.rozetka.com.ua),(DOMAIN-SUFFIX,chaturbate.com),(DOMAIN-SUFFIX,cindyholbrook.lpages.co),(DOMAIN-SUFFIX,citiintl.122.2o7.net),(DOMAIN-SUFFIX,cj.dotomi.com),(DOMAIN-SUFFIX,cl.link-ag.net),(DOMAIN-SUFFIX,classliving.lpages.co),(DOMAIN-SUFFIX,click.appcast.io),(DOMAIN-SUFFIX,click.avs.io),(DOMAIN-SUFFIX,click.cptrack.de),(DOMAIN-SUFFIX,click.simba.taobao.com),(DOMAIN-SUFFIX,click.trafficguard.ai),(DOMAIN-SUFFIX,click.virt.exacttarget.com),(DOMAIN-SUFFIX,clickattr.wayup.com),(DOMAIN-SUFFIX,cm-beacon.nakanohito.jp),(DOMAIN-SUFFIX,cm-widget.nakanohito.jp),(DOMAIN-SUFFIX,cmp.inmobi.com),(DOMAIN-SUFFIX,cmp.osano.com),(DOMAIN-SUFFIX,content.ingbank.pl),(DOMAIN-SUFFIX,content.viralize.tv),(DOMAIN-SUFFIX,crm-cdn.peek-cloppenburg.com),(DOMAIN-SUFFIX,cs.silverpop.com),(DOMAIN-SUFFIX,cutcaptcha.com),(DOMAIN-SUFFIX,daikoku.ebis.ne.jp),(DOMAIN-SUFFIX,data.digital.costco.ca),(DOMAIN-SUFFIX,data.digital.costco.com),(DOMAIN-SUFFIX,data.email.premierleague.com),(DOMAIN-SUFFIX,data.notify.macys.com),(DOMAIN-SUFFIX,data.orders.costco.ca),(DOMAIN-SUFFIX,data.orders.costco.com),(DOMAIN-SUFFIX,data.promo.timhortons.ca),(DOMAIN-SUFFIX,developers.google.com),(DOMAIN-SUFFIX,download.adguard.com),(DOMAIN-SUFFIX,e.customeriomail.com),(DOMAIN-SUFFIX,email.awscloud.com),(DOMAIN-SUFFIX,email.elitedangerous.com),(DOMAIN-SUFFIX,emails.educause.edu),(DOMAIN-SUFFIX,f-gear.ec-optimizer.com),(DOMAIN-SUFFIX,feed.adrelayer.com),(DOMAIN-SUFFIX,forum.notebookreview.com),(DOMAIN-SUFFIX,gate.first-id.fr),(DOMAIN-SUFFIX,get.neofinancial.com),(DOMAIN-SUFFIX,go.adjust.com),(DOMAIN-SUFFIX,go.redirectingat.com),(DOMAIN-SUFFIX,go.scorptec.com.au),(DOMAIN-SUFFIX,goto.target.com),(DOMAIN-SUFFIX,goto.walmart.com),(DOMAIN-SUFFIX,grp07.ias.rakuten.co.jp),(DOMAIN-SUFFIX,gs.statcounter.com),(DOMAIN-SUFFIX,hb.afl.rakuten.co.jp),(DOMAIN-SUFFIX,health.halodoc.com),(DOMAIN-SUFFIX,hidive.com),(DOMAIN-SUFFIX,home.focusatwill.com),(DOMAIN-SUFFIX,href.li),(DOMAIN-SUFFIX,ia.hit.interia.pl),(DOMAIN-SUFFIX,id.i2i.jp),(DOMAIN-SUFFIX,img.ads.tvb.com),(DOMAIN-SUFFIX,infra-api.newrelic.com),(DOMAIN-SUFFIX,injections.adguard.org),(DOMAIN-SUFFIX,intersport.peerius.com),(DOMAIN-SUFFIX,itoya.ec-optimizer.com),(DOMAIN-SUFFIX,js.monitor.azure.com),(DOMAIN-SUFFIX,learn.khanacademy.org),(DOMAIN-SUFFIX,link.meet5.net),(DOMAIN-SUFFIX,link.morningbrew.com),(DOMAIN-SUFFIX,link.sylikes.com),(DOMAIN-SUFFIX,linka.page),(DOMAIN-SUFFIX,links.e.theatlantic.com),(DOMAIN-SUFFIX,links.getblueshift.com),(DOMAIN-SUFFIX,local.adguard.org),(DOMAIN-SUFFIX,log.mmstat.com),(DOMAIN-SUFFIX,logentries.com),(DOMAIN-SUFFIX,login.gaijin.net),(DOMAIN-SUFFIX,login.sendpulse.com),(DOMAIN-SUFFIX,ma135-r.analytics.edgekey.net),(DOMAIN-SUFFIX,manwa.me),(DOMAIN-SUFFIX,marketing.net.idealo-partner.com),(DOMAIN-SUFFIX,media-consumer365.desigual.com),(DOMAIN-SUFFIX,my.tealiumiq.com),(DOMAIN-SUFFIX,netatmo.commander1.com),(DOMAIN-SUFFIX,news.warhammer.com),(DOMAIN-SUFFIX,nineto5mac-d.openx.net),(DOMAIN-SUFFIX,oa.tr.line.me),(DOMAIN-SUFFIX,obituaries.startribune.com),(DOMAIN-SUFFIX,obituaries.therecord.com),(DOMAIN-SUFFIX,obituaries.thestar.com),(DOMAIN-SUFFIX,obituaries.toacorn.com),(DOMAIN-SUFFIX,official.paymaya.com),(DOMAIN-SUFFIX,om-ssl.consorsbank.de),(DOMAIN-SUFFIX,omniture.walmart.com),(DOMAIN-SUFFIX,omsc.kpn.com),(DOMAIN-SUFFIX,oneline.nextday.media),(DOMAIN-SUFFIX,onl.bz),(DOMAIN-SUFFIX,pagead.l.doubleclick.net),(DOMAIN-SUFFIX,partner.everydays.de),(DOMAIN-SUFFIX,partner.o2online.de),(DOMAIN-SUFFIX,pgpartner.com),(DOMAIN-SUFFIX,pics.porn300.com),(DOMAIN-SUFFIX,prod.impartner.live),(DOMAIN-SUFFIX,promo.gramedia.com),(DOMAIN-SUFFIX,proto2ad.durasite.net),(DOMAIN-SUFFIX,pt.afl.rakuten.co.jp),(DOMAIN-SUFFIX,public-cis.exponea.com),(DOMAIN-SUFFIX,puma.112.2o7.net),(DOMAIN-SUFFIX,puzzles-games-api.gp-prod.conde.digital),(DOMAIN-SUFFIX,px.a8.net),(DOMAIN-SUFFIX,radiofrance.targetspot.com),(DOMAIN-SUFFIX,rd.bizrate.com),(DOMAIN-SUFFIX,recommender.scarabresearch.com),(DOMAIN-SUFFIX,redir.ownpage.fr),(DOMAIN-SUFFIX,redirect.appmetrica.yandex.com),(DOMAIN-SUFFIX,redirect.disqus.com),(DOMAIN-SUFFIX,ref.rbauction.com),(DOMAIN-SUFFIX,refer.discover.com),(DOMAIN-SUFFIX,remembering.ca),(DOMAIN-SUFFIX,reports.adguard.com),(DOMAIN-SUFFIX,res.ads.nicovideo.jp),(DOMAIN-SUFFIX,s.bluecore.com),(DOMAIN-SUFFIX,s.optnx.com),(DOMAIN-SUFFIX,s1.wp.com),(DOMAIN-SUFFIX,sax.sina.com.cn),(DOMAIN-SUFFIX,sbs.demdex.net),(DOMAIN-SUFFIX,secureimage.securedataimages.com),(DOMAIN-SUFFIX,sedge.nfl.com),(DOMAIN-SUFFIX,sgqcvfjvr.onet.pl),(DOMAIN-SUFFIX,smtp.focusgroupresearch.com),(DOMAIN-SUFFIX,sobot.com),(DOMAIN-SUFFIX,spartaindependent.com),(DOMAIN-SUFFIX,ssai.aniview.com),(DOMAIN-SUFFIX,stash.roistat.com),(DOMAIN-SUFFIX,stats.britishbaseball.org.uk),(DOMAIN-SUFFIX,str.hit.gemius.pl),(DOMAIN-SUFFIX,support-beacon.nakanohito.jp),(DOMAIN-SUFFIX,support-widget.nakanohito.jp),(DOMAIN-SUFFIX,surveymyopinion.researchnow.com),(DOMAIN-SUFFIX,swasc.homedepot.com),(DOMAIN-SUFFIX,tags.crwdcntrl.net),(DOMAIN-SUFFIX,taiga.maven.io),(DOMAIN-SUFFIX,tlh.gedidigital.it),(DOMAIN-SUFFIX,tms.capitalone.com),(DOMAIN-SUFFIX,torimochi.line-apps.com),(DOMAIN-SUFFIX,tr.rdrtr.com),(DOMAIN-SUFFIX,track.rutarget.ru),(DOMAIN-SUFFIX,track.webgains.com),(DOMAIN-SUFFIX,trk.ecomm.lenovo.com),(DOMAIN-SUFFIX,unsubscribe.email.premierleague.com),(DOMAIN-SUFFIX,unsubscribe.lhinsights.com),(DOMAIN-SUFFIX,used.ca),(DOMAIN-SUFFIX,validate.perfdrive.com),(DOMAIN-SUFFIX,vcentry2.valuecommerce.ne.jp),(DOMAIN-SUFFIX,vcentry3.valuecommerce.ne.jp),(DOMAIN-SUFFIX,vitacost.122.2o7.net),(DOMAIN-SUFFIX,wan.douyu.com),(DOMAIN-SUFFIX,webstatic.nero.com),(DOMAIN-SUFFIX,www.datadoghq-browser-agent.com),(DOMAIN-SUFFIX,www.dogpile.com),(DOMAIN-SUFFIX,www.googleadservices.com),(DOMAIN-SUFFIX,www.jdoqocy.com),(DOMAIN-SUFFIX,www.statcounter.com),(DOMAIN-SUFFIX,wwwimage-tve.cbsstatic.com),(DOMAIN-SUFFIX,x2.ifengimg.com))))))`

### scope-3209f8458adc62c6

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,1120.com.tw`

### scope-062914fc7e44b647

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,2012dvd.com`

### scope-64056794fd9e4463

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,25lq2mqfzukik8tm37g7tip7.cyou`

### scope-b97f0883fcf82ab0

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,4380c19a916c.com`

### scope-bd6030e68d4d3791

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,6888.site`

### scope-38815ac1d98333c4

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,87298ce120.com`

### scope-b0e6e772f12e31a2

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,9ex2cznm9qyfmh5m8rvo222iylvnf.cyou`

### scope-ef9f4fb9e8497a3d

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,a440.miilu.fi`

### scope-37eb204c076d2e1c

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,ab7898962261.net`

### scope-0e583f7fce8fee72

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,ab8965471225.net`

### scope-82eafb3c59b8f2fb

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,ab8965471225.vip`

### scope-057ec20973392377

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,ab8967892354.com`

### scope-0786a4504d3bc58f

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,abc.anexshopbd.com`

### scope-ce6cecf37530756c

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,abc.soothie.farm`

### scope-ceb96fb890d0ba9c

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,abc.tweewieleracademy.nl`

### scope-811b58004eac4a96

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,abcjmp.com`

### scope-d5e09978fed57638

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,aboaus.com`

### scope-449d2ef1e0cfaa72

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,academy.com.ua`

### scope-a985b0d79aa234b2

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,acadv.net`

### scope-f92541d8cd274f3a

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,ad.intl.xiaomi.com.edgesuite.net`

### scope-c4321293036bd22a

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,ad.intl.xiaomi.com.ksyna.net`

### scope-3f9aa14ec83a8a56

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,adgaterewards.com`

### scope-03eca8dfda966e98

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,admin.net.anwalt.de`

### scope-9f3b099dfc55327e

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,adnet.abudhabi.ae`

### scope-04953959caf776a0

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,adnetmedia.lt`

### scope-e700a9c7aa9a600f

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,adnuro.com`

### scope-fcbca407f6363bbe

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,ads-service.tiktok.com`

### scope-a911249a5eabfa86

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,ads.nonprod.webservices.mozgcp.net`

### scope-7d4e1388714875fd

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,ads.warnerbros.com`

### scope-16e0a37c74d0b2ab

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,adsdone.com`

### scope-772fa44c51f75c14

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,adspro.name`

### scope-b064fac05c687b27

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,adten.de`

### scope-4975923195cb9262

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,advenueplatform.com`

### scope-a2db41fffb977f61

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,adverfly.de`

### scope-e6d302c085394105

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,adverline.com`

### scope-9759143ad35d8d48

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,advrstcdn.com`

### scope-335712fd5e5cb4b4

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,advtraining-ads.it`

### scope-8ab17c1be08b0d37

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,aeronautica.gob.pa`

### scope-79be65e4d25acbb8

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,affiliatefuture.co.uk`

### scope-1b8acd77a27c7bba

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,after-noon.jp`

### scope-c797ec68fb4efaf3

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,ajrkm.link`

### scope-13d0feaf53cd131c

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,all360.aboveitall360.com`

### scope-1bbdea61a15353eb

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,alpen-leicht.de`

### scope-94c691da01735d83

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,alpha.kbloom.sk`

### scope-0da7afbcfbbbfd85

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,analytics.apptoro.agency`

### scope-6496190dd85e41fe

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,analytics.brand202.com`

### scope-ad23b5da2955974a

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,analytics.in-reach.de`

### scope-24c94296ca65202e

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,analytics.matrixorbital.com`

### scope-2fcc558d7f4667a9

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,analytics.med-refill.com`

### scope-9db21f8953b12cb5

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,analytics.networksurvey.app`

### scope-96c5d66fa30ea0e5

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,analytics.niklasjordan.com`

### scope-237f52563bb4f5f5

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,analytics.omnitok.com`

### scope-9d897cea5eaf7537

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,analytics.onisr.securite-routiere.interieur.gouv.fr`

### scope-d00b323542d42003

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,analytics.setlist-app.com`

### scope-a7adaac93281802c

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,analytics.tapped.io`

### scope-5014f93621151259

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,and.co.uk`

### scope-1c491a72c6609eac

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,api.arkrix.com`

### scope-95fb1e155a9aae98

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,api.igrovers.com`

### scope-7b46d7963ed0d06e

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,api.scrinko.com`

### scope-62cb8bee9158fc2e

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,apikit.jorgepenillo.com.br`

### scope-e56581c340ccb11f

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,asdf.route66auctions.com`

### scope-242eff5b042fdb4c

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,at.palso.se`

### scope-bce5e86d4da59f07

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,at.theclinic.dk`

### scope-65a9df54b6a236b6

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,at.tunercult.com`

### scope-1115e7cb41b446d9

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,autohotkey.top.pages.dnsoe4.com`

### scope-b8f918be98895593

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,ballotsbacksaw.qpon`

### scope-fb3a26fc341a703e

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,banghornylocals.com`

### scope-5cdcfaa2e63b2ced

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,beri-vita.com`

### scope-58c0facd3a35e8c3

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,bids.ws`

### scope-e0a392009211b4b7

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,bluesq.com`

### scope-e755274e9f17f789

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,breathyluggies.cfd`

### scope-ebbed65a57fc2e60

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,buglife.com`

### scope-e0b9bcca62b6f20e

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,c4af99d202e5a3526817eafe353ba8230aeb3b7687a7508d22e68f32.com`

### scope-e14c12766988e976

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,cafe.lonardistribuidora.com.br`

### scope-78b0ee7a110526c9

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,canadiantire.ca.data.adobedc.net`

### scope-a03499b6a634f038

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,canttouchme.cielodesigns.nl`

### scope-ddf7d356a2d43b77

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,canttouchme.zorg-wijs.nl`

### scope-fbaf0344c97ebaeb

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,cc4008001935.cn`

### scope-b078e5bf76d55455

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,cdn.surf.inc`

### scope-4b6295ffc8ef8ee0

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,cdntm.vioma.de`

### scope-6555cf0d3dd28bcb

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,centertrack.com`

### scope-61c51f9d5e5d5979

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,chilipiper.com`

### scope-ebaed76e76e87d72

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,cimiermacacos.cyou`

### scope-f6c80a4cbff03fcc

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,cloud-services.carplanner.com`

### scope-df60285f9c81f6b3

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,cm.carolinamarcelino.com`

### scope-45449ed8beb1cd40

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,coffee.coreamyserum.store`

### scope-a3e359a293e94319

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,colatv88xb.cc`

### scope-4ab71fcf39964fe8

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,colombiaonline.com`

### scope-b62efbd6222f4ca2

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,computingx.pl`

### scope-6149fb214ed6b8d8

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,consumerpilot.zyrahomeplus.com`

### scope-5b7d79fb16bc11a7

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,conver2clickapp.com`

### scope-34bad14183d2ca1f

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,crackingcity.com`

### scope-e3475866865135bd

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,crowncoinscasino.com`

### scope-4c7dff10240d9ffd

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,custom.daniela-petrova.com`

### scope-3cb64d3b16bd6a22

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,custom.novito.no`

### scope-3bbfce1c2895fc28

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,custom.smartstickers.se`

### scope-0ebfcb34141d5974

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,custom.thegalobart.us`

### scope-e26f301603020f6a

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,cz.cc`

### scope-d33191437a433f69

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,d.janarajones.com`

### scope-b36bd4a37e3b534d

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,d.miro-reisen.ch`

### scope-fab74cefbe65a00e

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,dados.clcmoveisplanejados.com.br`

### scope-e0531b327b5bce01

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,dane.tymienieckiego33.pl`

### scope-2ab451cdf8f50267

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,darley.co.uk`

### scope-1d29628f5b84443a

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,data-api.gratka.pl`

### scope-6fe1ffb7a659f97f

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,data-sst.realviking.nl`

### scope-37bf657a939c79ee

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,data.dalaguldsmide.se`

### scope-fdc34c5f5574c3a1

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,data.eagleextend.pl`

### scope-4d14f1661fb7b27d

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,data.laglappen.fr`

### scope-c237b80bae908b39

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,data.mobilepctablet.com`

### scope-c5ce9c0c3fc3c899

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,data.siftstack.com`

### scope-53f747e5d2337a06

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,data.toczekcounselling.net`

### scope-0953ad75afdc32f7

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,dennec-systems.de`

### scope-2da0738c0b75059c

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,desimms.site`

### scope-8a1846a1fda22f5c

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,dev.eurotech.com.au`

### scope-9cf1ee4e3e294823

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,dfdghrgb.restaurantklokken.dk`

### scope-634e7f511974baf6

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,dgx.mprezagency.com`

### scope-d2f615ad4e909dc2

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,dhpjhrud.skisport.hu`

### scope-67cb021c48b79feb

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,dhstr.hirschsprung.dk`

### scope-e20321964264b847

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,documentmanagerpdfdocxlssale.live`

### scope-02b54e7ae0ea402b

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,dogfootpalmo.cfd`

### scope-bfb7deeb93ff8e72

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,dong247.com`

### scope-e198b0bcdf5e636d

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,dsp.com`

### scope-2c45644df6e93cb9

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,e483.pielisjokiseutu.fi`

### scope-224796de2a8e5e54

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,edirectory.co.uk`

### scope-7d820ac00735631f

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,ee99654712225.com`

### scope-8b0f9076d4a8b378

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,ee99678923512.com`

### scope-7cfb401f835cc1c2

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,ee99678929865.vip`

### scope-fbed158675783d57

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,ehonline.eu`

### scope-689ab7f23c95f148

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,elnnap.com`

### scope-edc21ca8df2e021d

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,enleensitcom.cfd`

### scope-286ba378e2d53fac

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,erdev2.eulerian.io`

### scope-8dd6a7d68ebce30e

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,erdev5.eulerian.io`

### scope-9b1ee3c6bea6cbf1

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,eu.cc`

### scope-20b557dd1c76d71c

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,eve.wearever.pl`

### scope-358b05e84e3cad4e

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,f1.stilmma.gr`

### scope-4a15f7d6e96037af

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,f444.lansi-uusimaa.fi`

### scope-3509608adb0558c8

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,f816.juvanlehti.fi`

### scope-9e3d6b230a02d22d

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,fascparbate.com`

### scope-c35c566c444ac52b

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,fast.paraisoloja.com`

### scope-98bde1f729921167

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,feddanseldom.com`

### scope-a3e89819cb84d172

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,fenomenologyphotoartgallery.eu`

### scope-fad95bb3bc6766cd

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,fine-days.net`

### scope-54df5f72283e99b5

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,fine.mondaymuseskin.com`

### scope-ef22932b98a5c3e7

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,first.crowncapitalgold.com`

### scope-63ccccce628f1d20

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,first.vanboort.nl`

### scope-ac784b3b04b42791

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,flow.newhealthsociety.com`

### scope-3d23d83f6f2d63fb

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,fooyc.com`

### scope-30243af6fb9f1835

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,forcedgifting.com`

### scope-c8993bd1400865a7

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,formalytics.dev`

### scope-e0e9bb8597d0cbc1

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,freecounters.co.uk`

### scope-100ba52e836abeec

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,freeotp.cn.pages.dnsoe6.com`

### scope-35f6d4eff6f8ac4a

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,fricacestruse.com`

### scope-08380cce81b2323c

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,fubavavibosuta.com`

### scope-25883785c514216a

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,g501.kangasniemenlehti.fi`

### scope-f3c994b250837468

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,g690.heinavedenlehti.fi`

### scope-c18781b1306f38ae

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,g793.viispiikkinen.fi`

### scope-1f7147697b563d07

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,gayoliver.com`

### scope-176d5a96fa769d8e

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,gdrytrk.com`

### scope-4f8cb0531b43e97a

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,get.ukg.com`

### scope-52a1239bb2ab2a40

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,gfsrv.net`

### scope-caac33dd70f9a042

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,glucinasatori.com`

### scope-d966b4dc8713d340

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,gneyjsdv.com`

### scope-e73868244a7a47e3

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,goonyzingara.com`

### scope-d113213e476f3bab

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,gtm.aljabrinternationalschool.com`

### scope-4e27491095afabc6

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,gtm.bagsandmore.lt`

### scope-1806a823721c8676

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,gtm.berendsohn.it`

### scope-2046f3f1fee445d8

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,gtm.briliaa.com`

### scope-191a5f39c73018d5

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,gtm.etunnel.it`

### scope-f3ba148f7b8ce666

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,gtm.falkogbille.dk`

### scope-251bec1dcf3183c6

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,gtm.hairborn.cz`

### scope-cfd36d5e12d75be7

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,gtm.madura.com`

### scope-4192d0747f6359a0

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,gtm.parquetdelborgo.it`

### scope-8059bf35d99f616e

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,gtm.topseguro.pt`

### scope-0c923c1e9a52e677

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,gtm.villavilla.se`

### scope-20b6122644109099

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,gtmserver.formulaprf.com.br`

### scope-20790607bb4d8d72

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,gtmssi.silverskin.it`

### scope-f45811706846b720

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,h407.hankasalmensanomat.fi`

### scope-400dae63ab5d6e09

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,h567.lieksanlehti.fi`

### scope-e9d1866a61922cbd

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,hawkisharf.com`

### scope-d81ead03675153cd

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,hi1222.com`

### scope-643110709104c637

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,hitotsuma.net`

### scope-ef4eafee0329e0e1

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,hornycupids.com`

### scope-84cab38a34003eda

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,hosting.thisisdax.com`

### scope-37ed5e4c52957ee5

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,hub.jobsinslovenia.eu`

### scope-2edaba7dc3a0277a

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,hub.roast-era.com`

### scope-6936c8c4faa99af9

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,humpeaig.amaxgas.com`

### scope-90401441c0555bea

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,i.cdn.cnn.com`

### scope-9bed45276e93b5fa

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,i138.keski-hame.fi`

### scope-dd1e2dd755cb5d08

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,i857.joroistenlehti.fi`

### scope-2727059cc16f49a6

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,i902.lopenlehti.fi`

### scope-17e10c20c434564b

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,iampedi4.live`

### scope-f8d4f7644dfa5cd1

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,iampedi5.live`

### scope-6a82179a55e3cdf9

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,incentivenetworks2.com`

### scope-3ad42ed8aac2a844

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,info-chatdome.com`

### scope-e686789ca5c0da11

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,info.jjproperty.com.sg`

### scope-6f382fec1865b753

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,innovation.oostlandmini.nl`

### scope-f54d9cc3d4dadb7a

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,insight.rakuten.co.id`

### scope-e41cc7cb810bae72

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,insight.rakuten.co.in`

### scope-66e6624daf9b8c08

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,insight.rakuten.co.th`

### scope-7006fbaebe1fafc0

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,insight.rakuten.com.my`

### scope-8f2e3899e0f785a7

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,insight.rakuten.com.ph`

### scope-f20f0e973a3fea9b

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,insight.rakuten.com.sg`

### scope-a9a6fed9f0ccd087

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,insight.rakuten.com.tw`

### scope-317da40469a6aa58

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,insight.rakuten.com.vn`

### scope-14cd5ccfed786d2d

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,insight.rakuten.kr`

### scope-a0cf491a338e2080

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,insights.kruizinga.se`

### scope-e144218146c80199

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,iqmining.com`

### scope-bb9085aea520c1c9

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,izu.co.jp`

### scope-da27971be60cd1fc

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,j427.sisasuomenlehti.fi`

### scope-df2349740d399653

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,jeans-store.cz`

### scope-728b91e584012c54

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,job592.com`

### scope-b54c55e9e4d2691a

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,jqdqgirb.lesdeux.se`

### scope-f850c6902d954744

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,k953.mattijaliisa.fi`

### scope-f90ded4cbe673479

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,kamagrajellyshop.com`

### scope-b460dafa266fb0d4

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,kfuiprtjuqntp.com`

### scope-d12c18bbd9e0b1cf

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,kids.senner-music.com`

### scope-7a5319be0854a3a7

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,kit.fpvshop.cz`

### scope-e3529dc35740c143

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,kitabersatu.pro`

### scope-222170d3daf16a49

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,kjfhenoqfyfljo.com`

### scope-5123bb6c3ab7dd82

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,ks.kidzstations.com`

### scope-f420cac491a2f5f4

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,kt1pq.mini-wasmachine.nl`

### scope-3bea088a96e31e3d

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,kuluji.xyz`

### scope-163c85d092216190

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,l630.warkaudenlehti.fi`

### scope-b367460311ff5dd0

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,l708.luumaenlehti.fi`

### scope-c9756a99ecc3004c

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,l789.pogostansanomat.fi`

### scope-2b665217f27b0b7c

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,lean.cierpa.nl`

### scope-20c3cb68a456caff

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,leasedrowte.com`

### scope-1200c9eec2440fe0

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,lemon.meinefestanstellung-hymn.com`

### scope-c72223069515bff5

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,linableincuse.qpon`

### scope-3cda570778a71c3f

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,linkz.net`

### scope-1cd26357b7db83c1

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,linkzb.net`

### scope-59fe292cb5761189

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,llss.lambakaifotismos.gr`

### scope-d1c873e4941cb50e

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,llss.lampatasvitlo.com`

### scope-ac6ac2a91875e292

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,load.corvineparis.fr`

### scope-3d536b3b492c69c8

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,long.tv`

### scope-2c5c4a8f55dd0ce2

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,looker.duvet-koenig.ch`

### scope-2a77936a0a385ad8

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,lottomeca.com`

### scope-7b297b6e7e10a589

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,lytics.beyable.com`

### scope-bc22dc8656c24349

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,m.yourbabyacademy.ca`

### scope-8974049bcf9d44c0

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,m121.pitajanuutiset.fi`

### scope-456d5271d354120c

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,m641.pielavesi-keitele.fi`

### scope-6973b09cb72a0d32

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,m866.prsanomat.fi`

### scope-5aea43bca862918a

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,maillotsretro.fr`

### scope-d823edf44b55a275

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,mango.aviorio.com`

### scope-ec5345f3816a254f

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,manisteenews.com`

### scope-9ecd3a386fabfb41

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,matomo.agencealbum.com`

### scope-db44caf32aaef458

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,matomo.job-physio.de`

### scope-a6945db14569570e

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,matomo.naheimst.info`

### scope-7b1a230981954790

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,matomo.suendenfrei.tv`

### scope-686f370cec799bcc

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,matomo02.stratis.pro`

### scope-1ae42d8014e34dea

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,mecrowdstrikesnowstandalone.azurewebsites.net`

### scope-2d3b41714d794fb9

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,mediaget.com`

### scope-8a931b48eb6a4603

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,medyagundem.com`

### scope-ed77617dd47ec7d8

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,meer.newwavecatering.nl`

### scope-2cbeb7e0b4ec6743

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,mega-p2p.net`

### scope-c54987f2a3b376d4

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,mention-me.email`

### scope-523f611e15cb8da0

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,mes.avita.at`

### scope-ab980d6b136ca6d2

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,metaadserving.com`

### scope-cddc2fffbe12c278

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,metrics.codbox-cz.com`

### scope-99e3b8bdad830bd4

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,metrics.mercyships.fr`

### scope-35dc841dd39630a3

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,metrics.moretechinstitute.edu`

### scope-59025f697b6961ec

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,metrics.nextlevelbros.com`

### scope-f5908e642c1944df

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,metrics.notipl.com`

### scope-db95120138191b41

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,metrics.planetoutdoorcooking.it`

### scope-6b2f313b85326167

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,metrics.webbyshop.it`

### scope-fc35a4c769ebb64a

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,mibi.xiaomi.com`

### scope-8e6044ff1c9f7fe8

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,milfme.com`

### scope-04f62e26927a6974

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,mind.body-supplies.nl`

### scope-7a6e3c61894290e2

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,mito-pharma.pl`

### scope-be0dc375f2e63661

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,miyazaki-catv.ne.jp`

### scope-07241ad34a5b7539

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,mnbvcxzq.com`

### scope-d2d0c22a5b44ae0d

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,movable-ink-2183.com`

### scope-e774c69ebef860fb

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,mspy.com`

### scope-34cb35e721dd7793

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,mtgs.turnago.sk`

### scope-7495935612a8e62f

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,mundi.ardenzan.com`

### scope-e7ebcf5afb175a5b

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,mundi.pracierre.com`

### scope-d3665e789c04eafa

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,mundi.tuploor.com`

### scope-ebabe4ac88272b3f

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,n564.puruvesi.net`

### scope-355e091930a01446

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,nas-k.co.jp`

### scope-9ac73b52c6149f2d

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,native123.com`

### scope-360948c8c960e7d4

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,naviroxaloveronjx.com`

### scope-6d7d7b515cec805b

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,nebula-collector.huawei.com`

### scope-ca7d8dc02758f123

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,newvaluetool.de`

### scope-e2b627093476c708

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,nextleveltracking.eu`

### scope-04ad10118139a194

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,nfescaor.fetaldna.it`

### scope-95408ca8403b11d5

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,nordics.easeformula.se`

### scope-c3fffcb9867f48ff

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,nordics.movanze.de`

### scope-0a6aa016c6ba31fa

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,noyanceborer.com`

### scope-40b99a7619897d40

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,octodekipper.com`

### scope-10f4d32591799ccd

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,onad.eu`

### scope-c348eb5664f5105e

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,onlyxnude.com`

### scope-968215cd3b366511

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,oofierkouroi.qpon`

### scope-8b3e836650767523

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,opay.heytapmobile.com`

### scope-b7b851db99175b26

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,orbit.tm-awx.com`

### scope-47d5c013f1e8b3ff

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,orxbkni8u3fkx46g.cyou`

### scope-837685157aae61bd

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,oyisho.com`

### scope-10d604f631766f0e

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,p108.laukaa-konnevesi.fi`

### scope-6b83f1ecd514a789

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,p204.joutsenolehti.fi`

### scope-121bb46b2d4fbdb1

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,p615.soisalonseutu.fi`

### scope-49e073c620bc63cf

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,payeessarif.com`

### scope-76f3549f9c492744

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,peponidwhilend.cfd`

### scope-ba65960da946414d

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,pesktop.com`

### scope-f9e71519348ac629

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,piwik.zici.fr`

### scope-489b7c14349ab6ed

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,pixels.ai`

### scope-786509eae94083f7

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,plusat.speelgoedcamera.nl`

### scope-a415773573363643

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,po6o4mxkqfwvit5.cyou`

### scope-d87e47a04590326e

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,polandvending.pl`

### scope-bec3520e7913f2a8

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,powers-electric.com`

### scope-a80b80f6888b8b8f

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,pro.showerdoormasters.com`

### scope-aaa3cc275cdeb130

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,pro.xceleratoronline.com.au`

### scope-cb9715dece5620d4

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,proxy.net.mydays.de`

### scope-4785ef621f31fe79

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,pureadsltd.com`

### scope-1467f9fcae1577a6

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,q116.pieksamaenlehti.fi`

### scope-ca7955ea427a7815

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,qgr.ph`

### scope-c80410f4820ed5d0

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,r209.ylakarjala.fi`

### scope-9852a0596e8d16a4

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,raisefx.com`

### scope-ad58d76def0c311e

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,rajatoto.com`

### scope-7f125248be4b91a0

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,rastreamento.pratesdelimapsiquiatria.com.br`

### scope-ff13bd68851a9064

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,rcvgoods.com`

### scope-4b99364ffdb9eba5

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,rebelmouse.net`

### scope-d96a34805f5c4619

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,receivefreesms.co.uk`

### scope-bcce700509f711d9

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,reward-hunt.com`

### scope-391808762d27b177

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,ribsiuds.qpon`

### scope-3f716f1e2e039c4e

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,ribzubacrche.cfd`

### scope-a4f16ae50955dfca

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,rjtpnsou.curvii.se`

### scope-dc745bcce2205735

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,rosseladvertising.be`

### scope-965f87d31e695b8f

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,rsbrjk4ik.com`

### scope-e22b2e6a84a567f1

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,rt.familie.de`

### scope-931760d1cc54324d

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,rt.watson.de`

### scope-447a5908447d5c6a

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,rucbr3ftxjbczhro.cyou`

### scope-fc59390af0a05110

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,ruggersnevome.com`

### scope-bd0e13fc3e88b960

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,rwt.ledreclamebords.nl`

### scope-414d96c9dbf9517b

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,rwztx.xait.com`

### scope-ddd08b45223e9bfd

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,s.myoticon.de`

### scope-300cc3334865eb7b

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,s2.carmedia24.fr`

### scope-d38c7febcc46d949

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,s2.netlizing.hu`

### scope-231435b813c57440

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,s2.plazmacsepel.hu`

### scope-1d6819808c5712cf

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,s2.pompomnatur.com`

### scope-7dee5c6ba422bb90

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,s981.pitajalainen.fi`

### scope-f24271d8de758528

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sc.heytapmobile.com`

### scope-c36cd969d278e2a8

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sca.samsung.com`

### scope-953c7a502f0e04e6

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,scaleneredebit.com`

### scope-46899fcdaf6a7649

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,scentedcaracoa.com`

### scope-2066e0f246a8eb42

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,schmoesnutcake.com`

### scope-4b8dc4260983dd4b

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,securetrackingnode.com`

### scope-cca4329bd324fb51

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,securewalle.com`

### scope-cf3c566919d9c614

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sentry.qoves.com`

### scope-58cd449d06a9a80c

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sentry.shinhancard.com`

### scope-97e733fd85de7e73

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,server.aldorr.dk`

### scope-2d8c95a7834c27b2

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,server.apexrx.com`

### scope-260e39753607fd9a

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,server.buildersstirling.co.uk`

### scope-f54989d7caed044f

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,server.cgpacademie.fr`

### scope-03e8b1639aa3dfd1

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,server.custompresentes.com.br`

### scope-66906207db7be6be

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,server.empreender40mais.com`

### scope-a7f966e9df431866

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,server.feelutopia.co`

### scope-a26b1796451e6196

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,server.haraminmart.com`

### scope-f0ad59db7133c20c

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,server.rohailpt.com`

### scope-c8ba6ca20b2513e1

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,server.shadedoctoratlanta.shadeprodigital.com`

### scope-3dbff852bd5514be

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,server.tradestarslatan.com`

### scope-461800e8a86475ea

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,server2.fcperformancedigital.com`

### scope-53b3bb250357123e

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sgtm.aiphotomaster.com`

### scope-d40dfe8f340d0a86

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sgtm.alegriaconceptstore.com`

### scope-af9d8519be5b82f2

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sgtm.de.mondaine.com`

### scope-f5c102ea1d0edbf7

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sgtm.everskin.app`

### scope-358cfb55936a146d

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sgtm.fathomhq.com`

### scope-6db323443a3b0800

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sgtm.frcreationshop.com`

### scope-47416feca78ac62e

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sgtm.hof-mock-el.com`

### scope-7a147f7a1a5d19bd

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sgtm.jeruzalemska4.cz`

### scope-a4c001eba090483b

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sgtm.jkhealthylife.shop`

### scope-b1194176b826f86b

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sgtm.purecurepk.com`

### scope-b00bafd2244b2fdd

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sgtm.rimska34.cz`

### scope-480a0fef71e2cec7

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sgtm.titancontainers.nl`

### scope-f682938016c92c37

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sgtm.tranquilstreams.com`

### scope-47b6ffb3a8b961ba

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sgtm.vaqore.com`

### scope-6dc91f9e1f9bf13d

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sgtm.viking.de`

### scope-c95d059ef0c64b6d

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sgtm.vikingdirect.nl`

### scope-19c46516dd69e8af

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sgtm.vikingdirekt.ch`

### scope-af4fe82dccc3886a

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sgtm.vitasunn.com`

### scope-b7383006822195ba

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,shopeneo.network`

### scope-73cffa4f876ada77

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,silkspan.com`

### scope-17d4de1d1daef935

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sky-net.or.jp`

### scope-ae91714d01600c1c

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,snatchamilf.com`

### scope-8d83cdd0825a0597

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,soldes-velos.com`

### scope-3a0f884b922ee124

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,soloqmyl.tefcold.si`

### scope-b7efe60402292e4c

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,solvexi.sbs`

### scope-41d0bb21c09f6759

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,somos.cod-king.co`

### scope-84f3313796252b5b

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,srvtag.luisotaviopsicanalista.com.br`

### scope-ea7d5ccf5850703a

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,ss.altafitgymclub.com`

### scope-c5191e5aa3a97e54

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,ss.aprgarden.com.br`

### scope-42d1007b10a30c15

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,ss.beyondresthawthorn.com.au`

### scope-5e63019c8c64b56e

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,ss.boardwalkcleaning.com`

### scope-749190a0f45ff6e1

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,ss.certifiedtranslations.be`

### scope-bb0db57030b9f587

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,ss.chengzeinc.com`

### scope-8c739c4bc4ed7f68

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,ss.coleartbackdrops.com`

### scope-8674349419f066b4

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,ss.contribe.io`

### scope-4bbde0e19072ea66

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,ss.devloerbroers.nl`

### scope-0f767c05bef375f7

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,ss.fieracosmetics.co.uk`

### scope-56de4c0fa369ab1b

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,ss.gaho.sk`

### scope-9e9575216cfe9c67

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,ss.georgiancollege.ca`

### scope-5d7e26c5a08918af

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,ss.handyhand.dk`

### scope-85e157642c787dc7

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,ss.letslevitate.com`

### scope-9596725d65657272

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,ss.luxuracover.com`

### scope-99c09c7a04326a60

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,ss.mandofinal.es`

### scope-c9a34b052622b556

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,ss.nurafix.com`

### scope-41f8aa41b7ee0071

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,ss.trusmile-now.com`

### scope-85694eb4ee531d98

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sst.e-visa.org`

### scope-70de71f574b41c2d

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sst.eataly.de`

### scope-bfecc1ee5fe1128a

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sst.italiandelionline.co.za`

### scope-211299665a49ba3e

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sst.kremio.sk`

### scope-44ad1b9d26f6d18a

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sstms.medi-call.be`

### scope-fad9e07d11630f62

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sstr.sela.info`

### scope-3869720240f1fddf

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sstracking.cutebabytreasures.com`

### scope-c2aed3ad86fb2215

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,stanley1913.com`

### scope-f462b6146461b8e6

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,stape.drafernandapsiquiatra.com.br`

### scope-51cf87f692371452

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,stape.eskritor.com`

### scope-7adf7a0da16a9252

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,stape.flowdoeditor.com.br`

### scope-f2fd063775c656b0

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,stape.greaterchangehealth.com`

### scope-658ee6d15be8b228

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,stape.vetviral.com.br`

### scope-e2bdaab8857b66fc

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,statistics.tobii.com`

### scope-13baef92d7a3a0d5

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,statistics.zoo2go.app`

### scope-8c400ba9fae7c22e

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,statistik.swhd.de`

### scope-97c6912f9f998dc7

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,stp.dakraamgordijnen.nl`

### scope-dcf5fd9c29c59a00

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,stp.extroshop.it`

### scope-4ecb2d6bcf3fafb8

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,stpio.hype-shoes.com`

### scope-87ac361a88e1a122

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sun-inet.or.jp`

### scope-244190b6ae2376ad

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,swaymanlim.win`

### scope-422a4de0b1167f38

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,swiftstreamhub.com`

### scope-6aa8101fa1d31a0d

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sxytp.qplexity.com`

### scope-016038031aa151b2

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,t.lucafaloni.com`

### scope-25bf6bea278998a0

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,t.starplay.pa`

### scope-a1a9ef9b5195abc0

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,t.tokno.com`

### scope-c77664d6db92b657

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,t.werkenbijbruil.nl`

### scope-ad47633d2949163a

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,t293.sisa-savolehti.fi`

### scope-bdcb1de2d1649194

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,tag.zcraftops.com`

### scope-a2596a12b08a36a6

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,tagging.kozijnplan.nl`

### scope-3272ccd52a71a8a7

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,tagging.pvctischdeckenshop.de`

### scope-21964d7c5f9331d4

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,taradinhos.com`

### scope-ae151bfcb2425a60

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,tatu.letseatit.com.br`

### scope-d69551c7a201b729

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,tbllem.com`

### scope-7f1f4520797869a6

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,techtracker.com`

### scope-2a99a2e427b91107

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,tetmpeq9tpwtlqznpxn1v9.cyou`

### scope-16aece81e8667dc9

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,thaiwebhunter.com`

### scope-b47a6f92d07a7270

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,thtadnet.com`

### scope-b0180292feb57eef

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,tirinavoxolano.com`

### scope-8759490ba9e7ceef

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,tliveapp.com`

### scope-d80dfe9b80849672

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,tm42.sleepandglow.de`

### scope-35009a50194c3065

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,togglevpn.app`

### scope-e5380a02b734eac1

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,tookbysacki.cyou`

### scope-ee45645059fb50bd

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,top-banners.com`

### scope-f1f989d6b4d96fc1

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,traceless.me`

### scope-ff08964b41300609

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,track.gabonimilano.com.br`

### scope-5d62a00daf58d98c

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,track.garnius.de`

### scope-5f258aa4b1edae5e

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,tracking.hvd-bb.de`

### scope-1ebbc3e04c938403

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,trackinghome.de`

### scope-3c6e730a80614213

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,trailberg.com`

### scope-54d56c6496ba02a0

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,ttt777.com`

### scope-2ea9645974a4c62f

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,txkwgkz9kh2yqkk6w.cyou`

### scope-1a78deb1bbe58ae0

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,u576.koillis-savo.fi`

### scope-ba76964884888aee

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,u625.sampolehti.fi`

### scope-c9c9d87cd19c7478

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,uc.heytapmobile.com`

### scope-587567cf3fa1d692

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,uk-mums.com`

### scope-3750e8cf735ff480

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,untrimuncover.qpon`

### scope-f966ed8c61073afb

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,uodoo.com`

### scope-70e59673f5131862

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,ussp.io`

### scope-087db574b495893f

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,vafbmmsda.com`

### scope-79f9b64ef54e10a8

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,varellamotos.com.br`

### scope-92855053b5055b46

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,veloxity.net`

### scope-f476da94f8a23427

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,volomedia.com`

### scope-9a6f164c960dd48e

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,vp21atrk.com`

### scope-bc8c56e33f1d708e

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,vtvdigital.vn`

### scope-971220a2c55f6fb1

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,w096.lansisaimaa.fi`

### scope-1470821e38fcffc9

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,w913.viitasaarenseutu.fi`

### scope-8263c33cf59fff2c

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,wakan.shop`

### scope-a5dcb8a79410b38e

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,web3000.co.uk`

### scope-441fc151ebbb88d7

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,webads.co.uk`

### scope-2df60acdd51e450f

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,webanalytics.bpce.fr`

### scope-b3782b3e3a684456

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,webanalytics.eprimo.de`

### scope-9676d11b2f67c193

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,webprivacysearchtool.com`

### scope-41e2cf8639695bea

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,weplayer.cc`

### scope-c342922d0f506c1f

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,westpac.co.nz.data.adobedc.net`

### scope-5c5aaece5970acb9

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,wetracker.azurewebsites.net`

### scope-0d47254bd5948ca4

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,wstats.top`

### scope-14e0dcf99718a3bf

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,wu5fyol71lmrpftq.cyou`

### scope-92c2789f0dff2d40

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,wx.net.anwalt.de`

### scope-d165c4410ea98899

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,x2ef1wfjk2xc9xp67.cyou`

### scope-4291b96cc06f0b94

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,xtds3.com`

### scope-c86a4f3aa42f6bc6

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,xyz.padinvestors.com`

### scope-31c1d45e52e2c0e5

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,xzdgnviv.try-releaf.co.uk`

### scope-3cb467c78e926d09

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,yerbalist.moodshine.com`

### scope-6e5eecdf1ac6a1aa

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,yieldwrapper.com`

### scope-dedea3b0450213ac

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,yooeiiqrbwm86x61.cyou`

### scope-33a0a5d30861cdae

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,yule.360.com`

### scope-ec7d22464329d9b8

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,z359.kaakonkulma.fi`

### scope-460f8f4638ca0276

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,zamunda.net`

### scope-bbf1bb193deedd7e

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,zline0.com`

### scope-dcd4baa7ce198683

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,zlinkb.com`

### scope-fbb69da2ab11fb88

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,zlinkt.com`

### scope-18da448f716a80af

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,zya.me`

### allow-change-clash_allow

Allow scope changed

### scope-ef72a0c47af97045

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||1120.com.tw^`

### scope-0218b5c8ec68d059

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||2012dvd.com^`

### scope-f8b0066e8aa0b0d8

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||25lq2mqfzukik8tm37g7tip7.cyou^`

### scope-0c6b4a2cc86698cd

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||4380c19a916c.com^`

### scope-465aeae8b96cfc47

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||6888.site^`

### scope-a2a182d287f5965f

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||87298ce120.com^`

### scope-4ca8c1672fb1ce97

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||9ex2cznm9qyfmh5m8rvo222iylvnf.cyou^`

### scope-58f9e1e514c77fa0

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||a440.miilu.fi^`

### scope-cd45c08cb75b8f67

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||ab7898962261.net^`

### scope-f4ff0f846ef196d1

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||ab8965471225.net^`

### scope-9bf7ac0e3d00b70d

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||ab8965471225.vip^`

### scope-d6cfd67cb13df1f7

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||ab8967892354.com^`

### scope-0790a9fae1bc0391

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||abc.anexshopbd.com^`

### scope-8902defcaba6935c

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||abc.soothie.farm^`

### scope-06cdf34924d144f9

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||abc.tweewieleracademy.nl^`

### scope-db6189416f09826f

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||abcjmp.com^`

### scope-c60a948a9c5e597a

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||aboaus.com^`

### scope-f3dc3b135627a4b4

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||academy.com.ua^`

### scope-c29a741394f688db

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||acadv.net^`

### scope-a516624dff1963b4

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||ad.intl.xiaomi.com.edgesuite.net^`

### scope-dd2e16dcbe6d98ef

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||ad.intl.xiaomi.com.ksyna.net^`

### scope-203f0826ce17f84a

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||adgaterewards.com^`

### scope-d58344aea0e0575a

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||admin.net.anwalt.de^`

### scope-db1309d98f044cd3

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||adnet.abudhabi.ae^`

### scope-ea25a2621e7e9d4f

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||adnetmedia.lt^`

### scope-d0f2a86996b24f62

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||adnuro.com^`

### scope-0ba28a964dcdf236

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||ads-service.tiktok.com^`

### scope-dec071ab9c1b75fb

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||ads.nonprod.webservices.mozgcp.net^`

### scope-7297c54e8dba2947

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||ads.warnerbros.com^`

### scope-fc9f8d4887b828d2

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||adsdone.com^`

### scope-1fd520c0d430851d

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||adspro.name^`

### scope-454228e91ae5e62a

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||adten.de^`

### scope-770c72d8488a9b15

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||advenueplatform.com^`

### scope-449175035967a825

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||adverfly.de^`

### scope-71e0a6a2abc9ed76

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||adverline.com^`

### scope-ce155efcf9742e72

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||advrstcdn.com^`

### scope-8392f3b2d57e05b0

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||advtraining-ads.it^`

### scope-9b6cc8eca3fc96ba

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||aeronautica.gob.pa^`

### scope-26ebd0fffc9d1aa6

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||affiliatefuture.co.uk^`

### scope-c1c0edaa723b69b3

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||after-noon.jp^`

### scope-e24df0a8338b71fb

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||ajrkm.link^`

### scope-9966244938ef97d2

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||all360.aboveitall360.com^`

### scope-18c74d1a5bc7fc4c

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||alpen-leicht.de^`

### scope-5a46423dbe7518bd

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||alpha.kbloom.sk^`

### scope-77f83967929bff9f

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||analytics.apptoro.agency^`

### scope-ca1bd817f3cc8f51

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||analytics.brand202.com^`

### scope-8d5aec7b85ee1c48

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||analytics.in-reach.de^`

### scope-1aefb9ce990bfbc1

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||analytics.matrixorbital.com^`

### scope-0d7db1ad05c60737

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||analytics.med-refill.com^`

### scope-82f3f583eca5a910

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||analytics.networksurvey.app^`

### scope-39c283f480893a49

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||analytics.niklasjordan.com^`

### scope-802f5f00ddd280a9

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||analytics.omnitok.com^`

### scope-2adc767fa1d56fb8

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||analytics.onisr.securite-routiere.interieur.gouv.fr^`

### scope-abb705504f5f2446

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||analytics.setlist-app.com^`

### scope-1e408f006678a8e3

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||analytics.tapped.io^`

### scope-d2175acc338db2e7

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||and.co.uk^`

### scope-55342b950afb3660

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||api.arkrix.com^`

### scope-8cb02a9900f4f4c1

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||api.igrovers.com^`

### scope-dd3d37f3cd5f8dea

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||api.scrinko.com^`

### scope-47103f1ab2bd8a6f

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||apikit.jorgepenillo.com.br^`

### scope-c48e2ea709ffe640

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||asdf.route66auctions.com^`

### scope-e1f172283b64dd73

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||at.palso.se^`

### scope-3671851578c421c7

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||at.theclinic.dk^`

### scope-5434ba2734139115

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||at.tunercult.com^`

### scope-fede3a2c81a29908

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||autohotkey.top.pages.dnsoe4.com^`

### scope-a262c301ef06c198

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||ballotsbacksaw.qpon^`

### scope-5e022cae25bbb41f

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||banghornylocals.com^`

### scope-2ef4a981ce3f5860

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||beri-vita.com^`

### scope-d9cfe7e0af0e9212

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||bids.ws^`

### scope-815c39cfa915165e

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||bluesq.com^`

### scope-0b5ead869a8bc608

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||breathyluggies.cfd^`

### scope-38b71233d62559b5

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||buglife.com^`

### scope-5318a1482bcd39c0

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||c4af99d202e5a3526817eafe353ba8230aeb3b7687a7508d22e68f32.com^`

### scope-2cfbd7ce8979bc07

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||cafe.lonardistribuidora.com.br^`

### scope-18ab22b4b0b703f0

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||canadiantire.ca.data.adobedc.net^`

### scope-1f42ba93cf582b34

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||canttouchme.cielodesigns.nl^`

### scope-92bcfc6869863280

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||canttouchme.zorg-wijs.nl^`

### scope-4352c430dac4a477

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||cc4008001935.cn^`

### scope-e6e3669a39a89e8f

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||cdn.surf.inc^`

### scope-cc6c580739629bb4

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||cdntm.vioma.de^`

### scope-59e35bc991737a3f

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||centertrack.com^`

### scope-be3568b5a889ec45

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||chilipiper.com^`

### scope-c0709fa3692a20bd

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||cimiermacacos.cyou^`

### scope-0c63da7a21703c61

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||cloud-services.carplanner.com^`

### scope-5a9edc9bac32b995

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||cm.carolinamarcelino.com^`

### scope-5a3e106396c683aa

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||coffee.coreamyserum.store^`

### scope-4c3646add4da1a0f

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||colatv88xb.cc^`

### scope-023cae318f6f0b43

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||colombiaonline.com^`

### scope-1770da29049cb78e

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||computingx.pl^`

### scope-9acb3074052a6c8f

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||consumerpilot.zyrahomeplus.com^`

### scope-1aa1cc71d9a487e1

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||conver2clickapp.com^`

### scope-470770ad491f394e

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||crackingcity.com^`

### scope-25d2e5c2934ef108

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||crowncoinscasino.com^`

### scope-7102024f0e6a58a1

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||custom.daniela-petrova.com^`

### scope-43346e6689ef8786

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||custom.novito.no^`

### scope-84ae500b605cd0df

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||custom.smartstickers.se^`

### scope-13a6f315ea5e4ecb

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||custom.thegalobart.us^`

### scope-13de90c9b1a2cda7

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||cz.cc^`

### scope-0bf0226c9a98fd80

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||d.janarajones.com^`

### scope-7d9b03efef9687fe

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||d.miro-reisen.ch^`

### scope-c6a0cca709ae3e29

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||dados.clcmoveisplanejados.com.br^`

### scope-b6da65e8dff5081f

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||dane.tymienieckiego33.pl^`

### scope-dbab11a024ccb5a2

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||darley.co.uk^`

### scope-00151f9555a271f3

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||data-api.gratka.pl^`

### scope-248622f2203c2e5e

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||data-sst.realviking.nl^`

### scope-0760708d47584d5a

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||data.dalaguldsmide.se^`

### scope-4adefccce26af678

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||data.eagleextend.pl^`

### scope-9f342937bb1b291e

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||data.laglappen.fr^`

### scope-18b083c165670344

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||data.mobilepctablet.com^`

### scope-95690705755f7907

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||data.siftstack.com^`

### scope-5418dda621592c83

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||data.toczekcounselling.net^`

### scope-829ae38801bc9128

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||dennec-systems.de^`

### scope-6285340ad7598112

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||desimms.site^`

### scope-a331a6f0c6fab5e9

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||dev.eurotech.com.au^`

### scope-c0e62295bd9f17d4

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||dfdghrgb.restaurantklokken.dk^`

### scope-a41f39832f0a2ecd

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||dgx.mprezagency.com^`

### scope-489d67aafec04629

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||dhpjhrud.skisport.hu^`

### scope-037f5fac84e2343e

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||dhstr.hirschsprung.dk^`

### scope-478116a1c97eaf55

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||documentmanagerpdfdocxlssale.live^`

### scope-8688cc5508000bad

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||dogfootpalmo.cfd^`

### scope-e015a341214a2e96

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||dong247.com^`

### scope-337c8209516504fe

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||dsp.com^`

### scope-07772dd384a6678d

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||e483.pielisjokiseutu.fi^`

### scope-4a076d30b5216c26

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||edirectory.co.uk^`

### scope-d5b39613549b1d68

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||ee99654712225.com^`

### scope-9a86ff63badca2fc

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||ee99678923512.com^`

### scope-7e148c58c466fe7e

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||ee99678929865.vip^`

### scope-0640111fdd48091e

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||ehonline.eu^`

### scope-d994e40ab70c6427

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||elnnap.com^`

### scope-cc6f7c9576cf2cc0

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||enleensitcom.cfd^`

### scope-791d7e49806e690c

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||erdev2.eulerian.io^`

### scope-40f20ebb527d2050

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||erdev5.eulerian.io^`

### scope-0d1193bc54ca3c09

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||eu.cc^`

### scope-d7a93f9ea0b97234

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||eve.wearever.pl^`

### scope-505a74e4865465b3

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||f1.stilmma.gr^`

### scope-c0c61fa3dd0e594c

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||f444.lansi-uusimaa.fi^`

### scope-afb80c76c723e505

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||f816.juvanlehti.fi^`

### scope-d5cc6050b0974e18

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||fascparbate.com^`

### scope-62a4315f198334ef

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||fast.paraisoloja.com^`

### scope-0b2063536369b000

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||feddanseldom.com^`

### scope-8fb99378b48e9428

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||fenomenologyphotoartgallery.eu^`

### scope-7953e7a33eab9e50

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||fine-days.net^`

### scope-dde00a3ee1de3375

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||fine.mondaymuseskin.com^`

### scope-751e0500aa027aa0

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||first.crowncapitalgold.com^`

### scope-09bffe6803028a92

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||first.vanboort.nl^`

### scope-50864e7bb22988a1

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||flow.newhealthsociety.com^`

### scope-78e410cde6b8503f

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||fooyc.com^`

### scope-72d3100b242c0ab4

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||forcedgifting.com^`

### scope-de349819e1ddbf21

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||formalytics.dev^`

### scope-6bf3dbf4fd31ddf8

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||freecounters.co.uk^`

### scope-5da7fd0768d36229

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||freeotp.cn.pages.dnsoe6.com^`

### scope-fa831bf65ef2cafe

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||fricacestruse.com^`

### scope-6957539ffd4edb3b

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||fubavavibosuta.com^`

### scope-aa8794c9c16bc706

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||g501.kangasniemenlehti.fi^`

### scope-3e521d4e570a123a

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||g690.heinavedenlehti.fi^`

### scope-563f4155841dff54

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||g793.viispiikkinen.fi^`

### scope-bf247814dc857c35

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||gayoliver.com^`

### scope-f32eef794093a20f

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||gdrytrk.com^`

### scope-7b1bada97032f9d2

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||get.ukg.com^`

### scope-43ccdfc317012d35

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||gfsrv.net^`

### scope-a2c4c254bbe62ef2

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||glucinasatori.com^`

### scope-5b9e13343ce543a5

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||gneyjsdv.com^`

### scope-27c28520c6e3ef67

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||goonyzingara.com^`

### scope-e62f69892478d0c0

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||gtm.aljabrinternationalschool.com^`

### scope-7f708f8ce8ee053b

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||gtm.bagsandmore.lt^`

### scope-a788173ec095c90e

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||gtm.berendsohn.it^`

### scope-3e4a469346fdd0c4

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||gtm.briliaa.com^`

### scope-bf10c185f489e9dc

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||gtm.etunnel.it^`

### scope-584a881fdc8a71f0

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||gtm.falkogbille.dk^`

### scope-58cbd974128efa4b

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||gtm.hairborn.cz^`

### scope-e81f6e86bad920bc

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||gtm.madura.com^`

### scope-451fb9fb04355717

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||gtm.parquetdelborgo.it^`

### scope-81265fa047c58e24

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||gtm.topseguro.pt^`

### scope-3db617fbef549548

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||gtm.villavilla.se^`

### scope-12924f1faae9bef3

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||gtmserver.formulaprf.com.br^`

### scope-779526ea34f6b247

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||gtmssi.silverskin.it^`

### scope-86f6727d6bd59a41

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||h407.hankasalmensanomat.fi^`

### scope-3704a8d297a01b64

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||h567.lieksanlehti.fi^`

### scope-c96774bf2d4250d6

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||hawkisharf.com^`

### scope-d3aca0f875e0e8d9

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||hi1222.com^`

### scope-b993d1715f2a57e0

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||hitotsuma.net^`

### scope-14ef28f60df12357

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||hornycupids.com^`

### scope-05f7ddd8fc01c89f

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||hosting.thisisdax.com^`

### scope-2b59102092f6a28d

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||hub.jobsinslovenia.eu^`

### scope-555ba74142f6c6d6

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||hub.roast-era.com^`

### scope-c7f5c543b2fb32d0

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||humpeaig.amaxgas.com^`

### scope-e279646d3e793890

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||i.cdn.cnn.com^`

### scope-912a867cb1f46559

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||i138.keski-hame.fi^`

### scope-ce6e95dd27416d01

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||i857.joroistenlehti.fi^`

### scope-953113ca00047061

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||i902.lopenlehti.fi^`

### scope-ea35b87ff0e84a3e

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||iampedi4.live^`

### scope-2f9bf67d061b8344

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||iampedi5.live^`

### scope-c115b7483b9f15d4

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||incentivenetworks2.com^`

### scope-cf023bc9ff53fcaf

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||info-chatdome.com^`

### scope-e1f69befd0c38cd4

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||info.jjproperty.com.sg^`

### scope-e9fab24adebb708d

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||innovation.oostlandmini.nl^`

### scope-fce809203264b230

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||insight.rakuten.co.id^`

### scope-2e172b9a5118c98c

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||insight.rakuten.co.in^`

### scope-ec595b5640de6a70

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||insight.rakuten.co.th^`

### scope-d2b17689a8c09185

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||insight.rakuten.com.my^`

### scope-3850309f7f2e3ffe

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||insight.rakuten.com.ph^`

### scope-ae9f66af06882d3c

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||insight.rakuten.com.sg^`

### scope-02ffe2cc5bee1255

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||insight.rakuten.com.tw^`

### scope-eb6f1375d9785f44

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||insight.rakuten.com.vn^`

### scope-bbfd49ebd83ac0d6

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||insight.rakuten.kr^`

### scope-4f12435e9f7198aa

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||insights.kruizinga.se^`

### scope-9c025b8f816832d8

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||iqmining.com^`

### scope-f59243fd8ab895c8

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||izu.co.jp^`

### scope-4318ef587edac6d3

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||j427.sisasuomenlehti.fi^`

### scope-75e2f953a25abfd6

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||jeans-store.cz^`

### scope-0878ed28e4c886d1

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||job592.com^`

### scope-eb87bd5101e95d15

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||jqdqgirb.lesdeux.se^`

### scope-a6fa4c4b244c3288

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||k953.mattijaliisa.fi^`

### scope-788a54691c219fe2

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||kamagrajellyshop.com^`

### scope-7928ab8c9df18f18

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||kfuiprtjuqntp.com^`

### scope-2bfcb1fa99f5e8a1

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||kids.senner-music.com^`

### scope-89f949aca8b94320

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||kit.fpvshop.cz^`

### scope-5ef0df5b999f8ae3

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||kitabersatu.pro^`

### scope-46cda54761aebdee

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||kjfhenoqfyfljo.com^`

### scope-15d9f1c50a0c133d

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||ks.kidzstations.com^`

### scope-e2986840ee33b6b8

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||kt1pq.mini-wasmachine.nl^`

### scope-0e69f33e98e385b7

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||kuluji.xyz^`

### scope-db5c39decf94f47c

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||l630.warkaudenlehti.fi^`

### scope-b4efb84e2c213c9b

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||l708.luumaenlehti.fi^`

### scope-de611ff952067d36

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||l789.pogostansanomat.fi^`

### scope-b9ec5055e105ee7a

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||lean.cierpa.nl^`

### scope-3375ad89fc562e5c

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||leasedrowte.com^`

### scope-62200b425d0e619f

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||lemon.meinefestanstellung-hymn.com^`

### scope-aeba3ad4f7dc3f45

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||linableincuse.qpon^`

### scope-c27a2a63245f866e

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||linkz.net^`

### scope-b94659e49cd5c991

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||linkzb.net^`

### scope-19fe8a9d08f77392

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||llss.lambakaifotismos.gr^`

### scope-2adb6b89c940e5e6

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||llss.lampatasvitlo.com^`

### scope-e601d83a74aedec6

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||load.corvineparis.fr^`

### scope-3f46361c74893768

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||long.tv^`

### scope-09e938ecf1d7a3dd

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||looker.duvet-koenig.ch^`

### scope-7469f661a6bc2f20

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||lottomeca.com^`

### scope-b26447285bb7c1db

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||lytics.beyable.com^`

### scope-441ff440596286c8

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||m.yourbabyacademy.ca^`

### scope-242e7022fed35f2f

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||m121.pitajanuutiset.fi^`

### scope-33835073d6277578

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||m641.pielavesi-keitele.fi^`

### scope-f8fd74de30cc84ad

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||m866.prsanomat.fi^`

### scope-c4cda25b38ce63cc

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||maillotsretro.fr^`

### scope-3333a87f993a13ee

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||mango.aviorio.com^`

### scope-efc5413223ecafbd

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||manisteenews.com^`

### scope-17608b50c2f62d5b

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||matomo.agencealbum.com^`

### scope-487d8ff2e179c914

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||matomo.job-physio.de^`

### scope-991f40d5962de089

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||matomo.naheimst.info^`

### scope-7e5ea33b367df097

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||matomo.suendenfrei.tv^`

### scope-55aa56fe1d233617

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||matomo02.stratis.pro^`

### scope-f9c4127fa16a0336

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||mecrowdstrikesnowstandalone.azurewebsites.net^`

### scope-055380c1f6fe231b

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||mediaget.com^`

### scope-f6eaf6a5cd9d8a5d

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||medyagundem.com^`

### scope-5a926197896b02bd

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||meer.newwavecatering.nl^`

### scope-ccb9277a3f2a5ad7

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||mega-p2p.net^`

### scope-8f504cf9b2b08390

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||mention-me.email^`

### scope-bae73a2099631caf

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||mes.avita.at^`

### scope-84e79728b891ea2d

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||metaadserving.com^`

### scope-c595f7bef60a4807

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||metrics.codbox-cz.com^`

### scope-0d7146b2012abb13

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||metrics.mercyships.fr^`

### scope-1793e0b0b0023f39

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||metrics.moretechinstitute.edu^`

### scope-b93541602fee0310

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||metrics.nextlevelbros.com^`

### scope-e04e9fe528c9368a

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||metrics.notipl.com^`

### scope-e9da475ed4802103

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||metrics.planetoutdoorcooking.it^`

### scope-c7c00d281f6ba493

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||metrics.webbyshop.it^`

### scope-f1bfd1282d2eb5e8

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||mibi.xiaomi.com^`

### scope-7d3b5b0c874e1071

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||milfme.com^`

### scope-d090d51f4b0bc8e4

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||mind.body-supplies.nl^`

### scope-880eab59ffe867e2

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||mito-pharma.pl^`

### scope-3a3c3a3d4a1a1d89

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||miyazaki-catv.ne.jp^`

### scope-36f28bccd7ab4593

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||mnbvcxzq.com^`

### scope-9ae2d6cbf502f4c6

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||movable-ink-2183.com^`

### scope-dc8877ae93f58787

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||mspy.com^`

### scope-f06ce456d3691e0a

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||mtgs.turnago.sk^`

### scope-f361a09820675b19

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||mundi.ardenzan.com^`

### scope-0cc14572019f8a97

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||mundi.pracierre.com^`

### scope-627514a3b4ae8fea

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||mundi.tuploor.com^`

### scope-9836e7963d11fdf2

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||n564.puruvesi.net^`

### scope-f9466d27383e6ba5

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||nas-k.co.jp^`

### scope-fde6f7d7b75640ce

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||native123.com^`

### scope-7c4a1c6501560260

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||naviroxaloveronjx.com^`

### scope-8b986a32527c6588

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||nebula-collector.huawei.com^`

### scope-9f5286a1ce5ac6fd

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||newvaluetool.de^`

### scope-d36bbb8d091a28d9

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||nextleveltracking.eu^`

### scope-e5c12a8f9913a5ea

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||nfescaor.fetaldna.it^`

### scope-c5f934881e7f98f7

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||nordics.easeformula.se^`

### scope-dd3c6afb17868760

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||nordics.movanze.de^`

### scope-9c51fd0989b2c434

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||noyanceborer.com^`

### scope-6ca7324a2f1bd12d

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||octodekipper.com^`

### scope-90ac323273fcd591

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||onad.eu^`

### scope-cdc26641431d8020

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||onlyxnude.com^`

### scope-2c56746bc192e0fe

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||oofierkouroi.qpon^`

### scope-122b1a25bd515179

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||opay.heytapmobile.com^`

### scope-ea2c7ba60b55ead1

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||orbit.tm-awx.com^`

### scope-241c378375edbfba

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||orxbkni8u3fkx46g.cyou^`

### scope-c49cfcc39bcffd95

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||oyisho.com^`

### scope-7917552c48e48f17

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||p108.laukaa-konnevesi.fi^`

### scope-9052ab8567044c3a

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||p204.joutsenolehti.fi^`

### scope-ff3e5f69b6d32364

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||p615.soisalonseutu.fi^`

### scope-c1b65fe259fa5610

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||payeessarif.com^`

### scope-d1ef2d993d798a32

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||peponidwhilend.cfd^`

### scope-b089792790036d34

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||pesktop.com^`

### scope-91738a0e6960f3fb

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||piwik.zici.fr^`

### scope-631eac59004b19c0

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||pixels.ai^`

### scope-56b88c86779e4166

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||plusat.speelgoedcamera.nl^`

### scope-e9c2592626518567

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||po6o4mxkqfwvit5.cyou^`

### scope-f96248f4ea0bac2b

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||polandvending.pl^`

### scope-52f850bddf5dfab6

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||powers-electric.com^`

### scope-1a9eb20ce4acca06

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||pro.showerdoormasters.com^`

### scope-47f2cde74ac988cb

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||pro.xceleratoronline.com.au^`

### scope-2a9e18e8758392aa

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||proxy.net.mydays.de^`

### scope-2fab5beac249e9e8

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||pureadsltd.com^`

### scope-fce26acf20bd511d

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||q116.pieksamaenlehti.fi^`

### scope-69d987d857e3e56d

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||qgr.ph^`

### scope-2c9446e4b4b0a040

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||r209.ylakarjala.fi^`

### scope-a17680502e4a5015

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||raisefx.com^`

### scope-ae672264a3bf8647

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||rajatoto.com^`

### scope-5b83723d485a418f

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||rastreamento.pratesdelimapsiquiatria.com.br^`

### scope-0b55e5146c29decf

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||rcvgoods.com^`

### scope-459e8d359f4afb55

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||rebelmouse.net^`

### scope-ecda77a7ff560586

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||receivefreesms.co.uk^`

### scope-7070f0e6f8663bd8

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||reward-hunt.com^`

### scope-ad15fc7a24a31e3e

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||ribsiuds.qpon^`

### scope-ab7ea3e360052578

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||ribzubacrche.cfd^`

### scope-087b977efbdf8f05

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||rjtpnsou.curvii.se^`

### scope-d68ff3a0cbaf49cc

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||rosseladvertising.be^`

### scope-b952c6e869adf789

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||rsbrjk4ik.com^`

### scope-c6cad5409d26e79f

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||rt.familie.de^`

### scope-d25a8e052c0a08a7

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||rt.watson.de^`

### scope-18274c3345e326b9

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||rucbr3ftxjbczhro.cyou^`

### scope-123212fca3974442

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||ruggersnevome.com^`

### scope-e9cdc88c0161c1f2

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||rwt.ledreclamebords.nl^`

### scope-6ae95a0e8e2330ef

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||rwztx.xait.com^`

### scope-4350da1786d58671

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||s.myoticon.de^`

### scope-74ac2a206eba4b6d

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||s2.carmedia24.fr^`

### scope-472840cddda5ea49

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||s2.netlizing.hu^`

### scope-20b25508f3e1a610

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||s2.plazmacsepel.hu^`

### scope-5036eff0be3d9dbc

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||s2.pompomnatur.com^`

### scope-45a97ec810fc3ad6

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||s981.pitajalainen.fi^`

### scope-806d434b723eaa60

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sc.heytapmobile.com^`

### scope-488469bf3a437bd9

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sca.samsung.com^`

### scope-d07fc572706c11c8

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||scaleneredebit.com^`

### scope-991c6995a336dcb3

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||scentedcaracoa.com^`

### scope-485ec39119c1825b

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||schmoesnutcake.com^`

### scope-e0a33627f9c7d1a9

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||securetrackingnode.com^`

### scope-cc9c8117e2b54ca0

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||securewalle.com^`

### scope-69c40f0878b66c63

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sentry.qoves.com^`

### scope-ef14dd4f64a9e23e

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sentry.shinhancard.com^`

### scope-4a4b5ebfd4c71a0d

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||server.aldorr.dk^`

### scope-bed8a44564c46cf1

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||server.apexrx.com^`

### scope-985dbff87e4d13a8

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||server.buildersstirling.co.uk^`

### scope-b8a23f74afc2df8c

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||server.cgpacademie.fr^`

### scope-d619fe85e309811b

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||server.custompresentes.com.br^`

### scope-37d7e743bbace05a

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||server.empreender40mais.com^`

### scope-ff75accd369acc96

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||server.feelutopia.co^`

### scope-8044e9dcbb2f3a5f

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||server.haraminmart.com^`

### scope-64e6d39d6777364a

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||server.rohailpt.com^`

### scope-46b93204d7940a01

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||server.shadedoctoratlanta.shadeprodigital.com^`

### scope-48357fcc5e893f29

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||server.tradestarslatan.com^`

### scope-638e0d030d7c829f

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||server2.fcperformancedigital.com^`

### scope-2957fdd6740be2e3

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sgtm.aiphotomaster.com^`

### scope-6e4397e67fb431ac

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sgtm.alegriaconceptstore.com^`

### scope-6a0f531eda6956a8

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sgtm.de.mondaine.com^`

### scope-a45fe028f4b772de

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sgtm.everskin.app^`

### scope-de2768f585872dde

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sgtm.fathomhq.com^`

### scope-7b6be15042c61fc5

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sgtm.frcreationshop.com^`

### scope-3a4aea3564069d4d

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sgtm.hof-mock-el.com^`

### scope-cca11c75f755d3fe

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sgtm.jeruzalemska4.cz^`

### scope-0e910be286c5f7ef

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sgtm.jkhealthylife.shop^`

### scope-3627ee2d40197ef5

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sgtm.purecurepk.com^`

### scope-f95c739f66c41f4a

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sgtm.rimska34.cz^`

### scope-54089f67da446bfb

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sgtm.titancontainers.nl^`

### scope-552372f72d7243fe

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sgtm.tranquilstreams.com^`

### scope-7f7e03251707e3fd

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sgtm.vaqore.com^`

### scope-8e6634ecff2a8fb3

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sgtm.viking.de^`

### scope-cbaee7a2b8b7f172

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sgtm.vikingdirect.nl^`

### scope-e9c7ef08ae1714b0

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sgtm.vikingdirekt.ch^`

### scope-22f1638c9b62d21d

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sgtm.vitasunn.com^`

### scope-6c5b77a3de5ad90f

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||shopeneo.network^`

### scope-a33877ebdc7df880

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||silkspan.com^`

### scope-c010bf460b415fe3

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sky-net.or.jp^`

### scope-2f3945d41189dae5

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||snatchamilf.com^`

### scope-fd1a75c5124bafca

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||soldes-velos.com^`

### scope-f44e871714d5a312

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||soloqmyl.tefcold.si^`

### scope-9346cedaa4df5021

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||solvexi.sbs^`

### scope-f0d29eb4b4682a27

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||somos.cod-king.co^`

### scope-bdf4c5c3203b340d

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||srvtag.luisotaviopsicanalista.com.br^`

### scope-f1e71ce42d36fe4b

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||ss.altafitgymclub.com^`

### scope-829fc59f7096ed82

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||ss.aprgarden.com.br^`

### scope-6474511ba320cb06

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||ss.beyondresthawthorn.com.au^`

### scope-23672cf3d62141b3

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||ss.boardwalkcleaning.com^`

### scope-92771effbd80e645

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||ss.certifiedtranslations.be^`

### scope-f52544bb54467078

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||ss.chengzeinc.com^`

### scope-9a2c9fa351888f41

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||ss.coleartbackdrops.com^`

### scope-f5f6cd566f0edbeb

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||ss.contribe.io^`

### scope-4b1dd91550a7ab8e

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||ss.devloerbroers.nl^`

### scope-861ecd486999d125

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||ss.fieracosmetics.co.uk^`

### scope-94d8fac791f831f6

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||ss.gaho.sk^`

### scope-f807d3c5bfb40b40

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||ss.georgiancollege.ca^`

### scope-148e3bf8fbba0b1f

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||ss.handyhand.dk^`

### scope-1ecc96afad72e6b6

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||ss.letslevitate.com^`

### scope-359e04cd08e4479b

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||ss.luxuracover.com^`

### scope-f601811d71f33c57

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||ss.mandofinal.es^`

### scope-fdcb340565750c9f

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||ss.nurafix.com^`

### scope-0e0cc8f813030763

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||ss.trusmile-now.com^`

### scope-ae319f4a266180de

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sst.e-visa.org^`

### scope-40dd088e11022f98

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sst.eataly.de^`

### scope-890a913c3560ca1c

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sst.italiandelionline.co.za^`

### scope-88489d51ec14c1c1

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sst.kremio.sk^`

### scope-5b539c6928dae76e

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sstms.medi-call.be^`

### scope-8df485e23beb85b3

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sstr.sela.info^`

### scope-eac7098187b46996

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sstracking.cutebabytreasures.com^`

### scope-efa62f4916cb2d25

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||stanley1913.com^`

### scope-87723f977b3b1f6f

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||stape.drafernandapsiquiatra.com.br^`

### scope-8d6c65c77ee952b0

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||stape.eskritor.com^`

### scope-7341d47e3fc1871c

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||stape.flowdoeditor.com.br^`

### scope-5935e043d485547c

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||stape.greaterchangehealth.com^`

### scope-69d32e6fb9b12d57

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||stape.vetviral.com.br^`

### scope-274a65b222df744d

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||statistics.tobii.com^`

### scope-81e2d742e546ac0d

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||statistics.zoo2go.app^`

### scope-1c7fa94bbd4952ff

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||statistik.swhd.de^`

### scope-c6b8b6568719920d

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||stp.dakraamgordijnen.nl^`

### scope-6e12f066f4e653ba

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||stp.extroshop.it^`

### scope-3e5f081c809ae191

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||stpio.hype-shoes.com^`

### scope-fee69a70b510ea67

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sun-inet.or.jp^`

### scope-0e26833895864ce3

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||swaymanlim.win^`

### scope-df7d8fbef3b90ffe

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||swiftstreamhub.com^`

### scope-f28edcc1b38a3882

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sxytp.qplexity.com^`

### scope-eee385a76d030c2d

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||t.lucafaloni.com^`

### scope-4b1e08528940e6b7

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||t.starplay.pa^`

### scope-444ecbf653816b93

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||t.tokno.com^`

### scope-e9d32b6b7867e4aa

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||t.werkenbijbruil.nl^`

### scope-0133284088b4a670

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||t293.sisa-savolehti.fi^`

### scope-4bf3313b09a8476c

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||tag.zcraftops.com^`

### scope-2539e1d99758412d

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||tagging.kozijnplan.nl^`

### scope-08d19e1334d31e1d

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||tagging.pvctischdeckenshop.de^`

### scope-2c624da24c828e87

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||taradinhos.com^`

### scope-7b31326d52f98ce8

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||tatu.letseatit.com.br^`

### scope-cf66a4dbd1a0348b

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||tbllem.com^`

### scope-7e6373301783abbd

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||techtracker.com^`

### scope-be0026b65252e5ee

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||tetmpeq9tpwtlqznpxn1v9.cyou^`

### scope-38a562975b4b48c6

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||thaiwebhunter.com^`

### scope-d1ff43e06b6358e3

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||thtadnet.com^`

### scope-bcf11a3c4d629ad0

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||tirinavoxolano.com^`

### scope-6d2d204d4931fa42

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||tliveapp.com^`

### scope-588ef2c3d21719e3

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||tm42.sleepandglow.de^`

### scope-9d355b491a51549c

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||togglevpn.app^`

### scope-a5ecca286e3dfe3b

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||tookbysacki.cyou^`

### scope-d55d83c816f21bb2

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||top-banners.com^`

### scope-448886e09ddbf2a6

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||traceless.me^`

### scope-b1dacff43a86c874

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||track.gabonimilano.com.br^`

### scope-8b1f5095cbcad011

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||track.garnius.de^`

### scope-24be305bf6bcf6d4

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||tracking.hvd-bb.de^`

### scope-8875053e180517dd

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||trackinghome.de^`

### scope-65be2a843d805e22

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||trailberg.com^`

### scope-cb155c65e771b997

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||ttt777.com^`

### scope-9445aea6c49edcbb

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||txkwgkz9kh2yqkk6w.cyou^`

### scope-ad2cb7e6e4ea396f

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||u576.koillis-savo.fi^`

### scope-8f0bed8f78b20419

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||u625.sampolehti.fi^`

### scope-8e6e49cf977478ed

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||uc.heytapmobile.com^`

### scope-a80111bd7502a89f

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||uk-mums.com^`

### scope-9549e6b4c40dbf03

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||untrimuncover.qpon^`

### scope-0bbfef4fca965c18

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||uodoo.com^`

### scope-4554a766391b0343

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||ussp.io^`

### scope-5347e818014a314c

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||vafbmmsda.com^`

### scope-003b4b60510b3b3e

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||varellamotos.com.br^`

### scope-f2e36d59ba0e0680

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||veloxity.net^`

### scope-527e6bd8ffefba83

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||volomedia.com^`

### scope-3c651b507f7e6e21

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||vp21atrk.com^`

### scope-8985f63fe58bc3cb

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||vtvdigital.vn^`

### scope-51c00d19bb106a21

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||w096.lansisaimaa.fi^`

### scope-0d6041c2aa07c7c1

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||w913.viitasaarenseutu.fi^`

### scope-a89b0de634ebce8a

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||wakan.shop^`

### scope-821ba6a9ed8bc313

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||web3000.co.uk^`

### scope-43828737fd3ca66c

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||webads.co.uk^`

### scope-2005a611ef7df749

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||webanalytics.bpce.fr^`

### scope-2f72a355da41fee0

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||webanalytics.eprimo.de^`

### scope-6076df30d7cc7f28

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||webprivacysearchtool.com^`

### scope-d18c550010a5fe40

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||weplayer.cc^`

### scope-d48f974f01964e78

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||westpac.co.nz.data.adobedc.net^`

### scope-280b8e693c7c14bf

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||wetracker.azurewebsites.net^`

### scope-5a578bfb01bd1537

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||wstats.top^`

### scope-360b86bb63294a26

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||wu5fyol71lmrpftq.cyou^`

### scope-f1c6e9818764b125

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||wx.net.anwalt.de^`

### scope-2fe2cc1f60e9a594

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||x2ef1wfjk2xc9xp67.cyou^`

### scope-bf908fdcfc384f58

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||xtds3.com^`

### scope-b081c2844787d602

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||xyz.padinvestors.com^`

### scope-8137c46c82ec0499

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||xzdgnviv.try-releaf.co.uk^`

### scope-7c02181785438c91

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||yerbalist.moodshine.com^`

### scope-0886c01e5ce1a2c2

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||yieldwrapper.com^`

### scope-39a96e4881b5f61c

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||yooeiiqrbwm86x61.cyou^`

### scope-0c4a88f366476cc8

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||yule.360.com^`

### scope-41e983557a4f59ef

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||z359.kaakonkulma.fi^`

### scope-6d3d038fa81339ba

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||zamunda.net^`

### scope-7e977e47f4119190

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||zline0.com^`

### scope-4967076e44517d56

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||zlinkb.com^`

### scope-b2137f346a36ded8

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||zlinkt.com^`

### scope-929a23c0de7eb671

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||zya.me^`

### allow-change-adguard_allow

Allow scope changed

### volume-heidai-dns

Source change exceeds threshold

### impact-a9185f2d4867f333

Pattern can intersect protected suffixes; synthetic witnesses are not real app evidence

- 目标：clash
- 规则：`DOMAIN-KEYWORD,-ad.sm.cn`
- 来源：awa-clash，sources/awa-clash.txt:1006
- gecko-service：`probe-ad.sm.cn.gecko.snssdk.com`（合成样例，不是实机请求）
- risk-control：`probe-ad.sm.cn.is.snssdk.com`（合成样例，不是实机请求）
- xiaomi-service：`probe-ad.sm.cn.tz.sec.xiaomi.com`（合成样例，不是实机请求）

### impact-0082db7e5e882fb3

Pattern can intersect protected suffixes; synthetic witnesses are not real app evidence

- 目标：clash
- 规则：`DOMAIN-KEYWORD,-ad.video.yximgs.com`
- 来源：awa-clash，sources/awa-clash.txt:1007
- gecko-service：`probe-ad.video.yximgs.com.gecko.snssdk.com`（合成样例，不是实机请求）
- risk-control：`probe-ad.video.yximgs.com.is.snssdk.com`（合成样例，不是实机请求）
- xiaomi-service：`probe-ad.video.yximgs.com.tz.sec.xiaomi.com`（合成样例，不是实机请求）

### impact-dbd8efd29647f375

Pattern can intersect protected suffixes; synthetic witnesses are not real app evidence

- 目标：clash
- 规则：`DOMAIN-KEYWORD,-ad.wtzw.com`
- 来源：awa-clash，sources/awa-clash.txt:1008
- gecko-service：`probe-ad.wtzw.com.gecko.snssdk.com`（合成样例，不是实机请求）
- risk-control：`probe-ad.wtzw.com.is.snssdk.com`（合成样例，不是实机请求）
- xiaomi-service：`probe-ad.wtzw.com.tz.sec.xiaomi.com`（合成样例，不是实机请求）

### impact-b153447f90355ff4

Pattern can intersect protected suffixes; synthetic witnesses are not real app evidence

- 目标：clash
- 规则：`DOMAIN-KEYWORD,-be-pack-sign.pglstatp-toutiao.com`
- 来源：awa-clash，sources/awa-clash.txt:1009
- gecko-service：`probe-be-pack-sign.pglstatp-toutiao.com.gecko.snssdk.com`（合成样例，不是实机请求）
- risk-control：`probe-be-pack-sign.pglstatp-toutiao.com.is.snssdk.com`（合成样例，不是实机请求）
- xiaomi-service：`probe-be-pack-sign.pglstatp-toutiao.com.tz.sec.xiaomi.com`（合成样例，不是实机请求）

### impact-5d5d95388b56e77a

Destination IP can affect protected traffic; domain policy alone cannot prove separation

- 目标：clash
- 规则：`IP-CIDR,111.20.26.186/32,no-resolve`
- 来源：awa-clash，sources/awa-clash.txt:13
- 待核对：路由器连接目标 IP 与实际命中规则；no-resolve 不代表绝不会影响域名连接。

### impact-d124d4898fd8e189

Destination IP can affect protected traffic; domain policy alone cannot prove separation

- 目标：clash
- 规则：`IP-CIDR,112.84.130.73/32,no-resolve`
- 来源：awa-clash，sources/awa-clash.txt:14
- 待核对：路由器连接目标 IP 与实际命中规则；no-resolve 不代表绝不会影响域名连接。

### impact-dfd3b325acb20d08

Destination IP can affect protected traffic; domain policy alone cannot prove separation

- 目标：clash
- 规则：`IP-CIDR,116.142.251.100/32,no-resolve`
- 来源：awa-clash，sources/awa-clash.txt:15
- 待核对：路由器连接目标 IP 与实际命中规则；no-resolve 不代表绝不会影响域名连接。

### impact-378df5d643363f35

Destination IP can affect protected traffic; domain policy alone cannot prove separation

- 目标：clash
- 规则：`IP-CIDR,116.177.251.215/32,no-resolve`
- 来源：awa-clash，sources/awa-clash.txt:16
- 待核对：路由器连接目标 IP 与实际命中规则；no-resolve 不代表绝不会影响域名连接。

### impact-0ccd30ef7d5ace26

Destination IP can affect protected traffic; domain policy alone cannot prove separation

- 目标：clash
- 规则：`IP-CIDR,120.77.173.114/32,no-resolve`
- 来源：awa-clash，sources/awa-clash.txt:17
- 待核对：路由器连接目标 IP 与实际命中规则；no-resolve 不代表绝不会影响域名连接。

### impact-212ab678a2830d83

Destination IP can affect protected traffic; domain policy alone cannot prove separation

- 目标：clash
- 规则：`IP-CIDR,123.56.23.22/32,no-resolve`
- 来源：awa-clash，sources/awa-clash.txt:18
- 待核对：路由器连接目标 IP 与实际命中规则；no-resolve 不代表绝不会影响域名连接。

### impact-6e875846585264aa

Destination IP can affect protected traffic; domain policy alone cannot prove separation

- 目标：clash
- 规则：`IP-CIDR,14.29.101.160/32,no-resolve`
- 来源：awa-clash，sources/awa-clash.txt:19
- 待核对：路由器连接目标 IP 与实际命中规则；no-resolve 不代表绝不会影响域名连接。

### impact-1b9db71a2b48199a

Destination IP can affect protected traffic; domain policy alone cannot prove separation

- 目标：clash
- 规则：`IP-CIDR,14.29.101.168/32,no-resolve`
- 来源：awa-clash，sources/awa-clash.txt:20
- 待核对：路由器连接目标 IP 与实际命中规则；no-resolve 不代表绝不会影响域名连接。

### impact-5e66fb371ad71cc3

Destination IP can affect protected traffic; domain policy alone cannot prove separation

- 目标：clash
- 规则：`IP-CIDR,14.29.101.169/32,no-resolve`
- 来源：awa-clash，sources/awa-clash.txt:21
- 待核对：路由器连接目标 IP 与实际命中规则；no-resolve 不代表绝不会影响域名连接。

### impact-1a79e533d8631f04

Destination IP can affect protected traffic; domain policy alone cannot prove separation

- 目标：clash
- 规则：`IP-CIDR,182.254.116.116/32,no-resolve`
- 来源：awa-clash，sources/awa-clash.txt:22
- 待核对：路由器连接目标 IP 与实际命中规则；no-resolve 不代表绝不会影响域名连接。

### impact-f56141b995daac45

Destination IP can affect protected traffic; domain policy alone cannot prove separation

- 目标：clash
- 规则：`IP-CIDR,203.205.137.89/32,no-resolve`
- 来源：awa-clash，sources/awa-clash.txt:23
- 待核对：路由器连接目标 IP 与实际命中规则；no-resolve 不代表绝不会影响域名连接。

### impact-a51869ec69d8467a

Destination IP can affect protected traffic; domain policy alone cannot prove separation

- 目标：clash
- 规则：`IP-CIDR,218.77.192.51/32,no-resolve`
- 来源：awa-clash，sources/awa-clash.txt:24
- 待核对：路由器连接目标 IP 与实际命中规则；no-resolve 不代表绝不会影响域名连接。

### impact-06589875c3f1fab0

Destination IP can affect protected traffic; domain policy alone cannot prove separation

- 目标：clash
- 规则：`IP-CIDR,38.190.225.166/32,no-resolve`
- 来源：awa-clash，sources/awa-clash.txt:25
- 待核对：路由器连接目标 IP 与实际命中规则；no-resolve 不代表绝不会影响域名连接。

### impact-4ced1257045e303a

Pattern can intersect protected suffixes; synthetic witnesses are not real app evidence

- 目标：adguard
- 规则：`*-ad.sm.cn*`
- 来源：awa-dns，sources/awa-dns.txt:992
- gecko-service：`probe-ad.sm.cn.gecko.snssdk.com`（合成样例，不是实机请求）
- risk-control：`probe-ad.sm.cn.is.snssdk.com`（合成样例，不是实机请求）
- xiaomi-service：`probe-ad.sm.cn.tz.sec.xiaomi.com`（合成样例，不是实机请求）

### impact-7499d33337faa518

Pattern can intersect protected suffixes; synthetic witnesses are not real app evidence

- 目标：adguard
- 规则：`*-ad.video.yximgs.com*`
- 来源：awa-dns，sources/awa-dns.txt:993
- gecko-service：`probe-ad.video.yximgs.com.gecko.snssdk.com`（合成样例，不是实机请求）
- risk-control：`probe-ad.video.yximgs.com.is.snssdk.com`（合成样例，不是实机请求）
- xiaomi-service：`probe-ad.video.yximgs.com.tz.sec.xiaomi.com`（合成样例，不是实机请求）

### impact-863c64916b43c713

Pattern can intersect protected suffixes; synthetic witnesses are not real app evidence

- 目标：adguard
- 规则：`*-ad.wtzw.com*`
- 来源：awa-dns，sources/awa-dns.txt:994
- gecko-service：`probe-ad.wtzw.com.gecko.snssdk.com`（合成样例，不是实机请求）
- risk-control：`probe-ad.wtzw.com.is.snssdk.com`（合成样例，不是实机请求）
- xiaomi-service：`probe-ad.wtzw.com.tz.sec.xiaomi.com`（合成样例，不是实机请求）

### impact-078083ab522df9cb

Pattern can intersect protected suffixes; synthetic witnesses are not real app evidence

- 目标：adguard
- 规则：`*-be-pack-sign.pglstatp-toutiao.com*`
- 来源：awa-dns，sources/awa-dns.txt:995
- gecko-service：`probe-be-pack-sign.pglstatp-toutiao.com.gecko.snssdk.com`（合成样例，不是实机请求）
- risk-control：`probe-be-pack-sign.pglstatp-toutiao.com.is.snssdk.com`（合成样例，不是实机请求）
- xiaomi-service：`probe-be-pack-sign.pglstatp-toutiao.com.tz.sec.xiaomi.com`（合成样例，不是实机请求）


完整变更见 validation.json，处理与原文位置见 decisions.json、rules.jsonl.gz。
