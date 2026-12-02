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

### scope-03eca8dfda966e98

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,admin.net.anwalt.de`

### scope-fcbca407f6363bbe

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,ads-service.tiktok.com`

### scope-8ab17c1be08b0d37

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,aeronautica.gob.pa`

### scope-79be65e4d25acbb8

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,affiliatefuture.co.uk`

### scope-13d0feaf53cd131c

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,all360.aboveitall360.com`

### scope-94c691da01735d83

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,alpha.kbloom.sk`

### scope-dec47c03467f1e88

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,analytics.trackad.ai`

### scope-b8ab2080f2f64c8b

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,anthem.com.data.adobedc.net`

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

### scope-c2cf6aa773693f05

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,aquarabiaqiddiyacity.com.data.adobedc.net`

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

### scope-92ae2fac080a36ca

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,bridge.intermundial.com.mx`

### scope-e14c12766988e976

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,cafe.lonardistribuidora.com.br`

### scope-a03499b6a634f038

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,canttouchme.cielodesigns.nl`

### scope-ddf7d356a2d43b77

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,canttouchme.zorg-wijs.nl`

### scope-b078e5bf76d55455

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,cdn.surf.inc`

### scope-4b6295ffc8ef8ee0

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,cdntm.vioma.de`

### scope-3e694be458521659

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,chvfszwf.solarpris.dk`

### scope-b270fcb4d42828fc

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,cl.healthy-orthopedics.com`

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

### scope-e1b8fa988cca2149

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,dcsg.com.data.adobedc.net`

### scope-0953ad75afdc32f7

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,dennec-systems.de`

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

### scope-2fb0b1697f09e726

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,dt.baer-shoes.com`

### scope-4088de503e959b6a

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,dwga.dacut-mi.store`

### scope-cfe4c239763a346d

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,dwga.fitzroy-travel.com`

### scope-bc59037d25f6cee1

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,dwga.sportschule-kubis.de`

### scope-9bb36e6e1a358ae6

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,edge.net.jumia.com.gh`

### scope-224796de2a8e5e54

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,edirectory.co.uk`

### scope-fc2ceaefaa61d863

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,eeoyzzeg.casece.com`

### scope-cc6b8f3f4a40bd47

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,email-favorita.com.data.adobedc.net`

### scope-d87364f7aa69b470

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,enablementadobe.com.data.adobedc.net`

### scope-286ba378e2d53fac

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,erdev2.eulerian.io`

### scope-8dd6a7d68ebce30e

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,erdev5.eulerian.io`

### scope-20b557dd1c76d71c

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,eve.wearever.pl`

### scope-358b05e84e3cad4e

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,f1.stilmma.gr`

### scope-c35c566c444ac52b

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,fast.paraisoloja.com`

### scope-a3e89819cb84d172

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,fenomenologyphotoartgallery.eu`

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

### scope-c8993bd1400865a7

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,formalytics.dev`

### scope-e0e9bb8597d0cbc1

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,freecounters.co.uk`

### scope-591b4ee66d853740

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,g.genusswald.de`

### scope-4f8cb0531b43e97a

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,get.ukg.com`

### scope-52a1239bb2ab2a40

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,gfsrv.net`

### scope-95284024efc5e9a3

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,ggl.plafonniermoderne.com`

### scope-7b97455227997c5f

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,ggl.tendance-jeans.com`

### scope-bc4fedf4a61a8889

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,ggl.univers-plaid.com`

### scope-5331e18b04275806

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,ggl.univers-viking.com`

### scope-d5f6f92ffc53a07a

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,go.drkrollcares.com`

### scope-50052117268defcb

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,gtag.lifetreehealth.com`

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

### scope-cab240428eabb1d7

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,gtm.ethika.com`

### scope-191a5f39c73018d5

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,gtm.etunnel.it`

### scope-f3ba148f7b8ce666

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,gtm.falkogbille.dk`

### scope-fedcd260ff198b55

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,gtm.greenup.lt`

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

### scope-97b45617393ead2e

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,gtm.sticlatermorezistenta.ro`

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

### scope-e686789ca5c0da11

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,info.jjproperty.com.sg`

### scope-6f382fec1865b753

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,innovation.oostlandmini.nl`

### scope-a0cf491a338e2080

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,insights.kruizinga.se`

### scope-bb9085aea520c1c9

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,izu.co.jp`

### scope-b54c55e9e4d2691a

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,jqdqgirb.lesdeux.se`

### scope-d12c18bbd9e0b1cf

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,kids.senner-music.com`

### scope-7a5319be0854a3a7

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,kit.fpvshop.cz`

### scope-494b290c5bdb3dd0

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,kpmg.data.adobedc.net`

### scope-5123bb6c3ab7dd82

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,ks.kidzstations.com`

### scope-f420cac491a2f5f4

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,kt1pq.mini-wasmachine.nl`

### scope-2b665217f27b0b7c

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,lean.cierpa.nl`

### scope-1200c9eec2440fe0

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,lemon.meinefestanstellung-hymn.com`

### scope-eb5b88cc540fa8dc

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,lids.com.data.adobedc.net`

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

### scope-2c5c4a8f55dd0ce2

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,looker.duvet-koenig.ch`

### scope-bc22dc8656c24349

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,m.yourbabyacademy.ca`

### scope-d823edf44b55a275

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,mango.aviorio.com`

### scope-686f370cec799bcc

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,matomo02.stratis.pro`

### scope-ed77617dd47ec7d8

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,meer.newwavecatering.nl`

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

### scope-04f62e26927a6974

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,mind.body-supplies.nl`

### scope-be0dc375f2e63661

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,miyazaki-catv.ne.jp`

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

### scope-837685157aae61bd

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,oyisho.com`

### scope-9a4e84d12436d91b

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,peida.baddecisions.studio`

### scope-dc23b1aeae76f810

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,perficientdemo.com.data.adobedc.net`

### scope-786509eae94083f7

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,plusat.speelgoedcamera.nl`

### scope-d87e47a04590326e

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,polandvending.pl`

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

### scope-ca7955ea427a7815

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,qgr.ph`

### scope-7f125248be4b91a0

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,rastreamento.pratesdelimapsiquiatria.com.br`

### scope-a4f16ae50955dfca

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,rjtpnsou.curvii.se`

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

### scope-4b8dc4260983dd4b

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,securetrackingnode.com`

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

### scope-52c5d84004b97286

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,server.moestshop.dk`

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

### scope-23d1019f0b55f90f

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sgtm.argotswim.com`

### scope-2c1f0e85152f269f

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sgtm.auroracucine.it`

### scope-50d78d94079ce662

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sgtm.beerdrinkersofamerica.org`

### scope-149c9c5ae7d3fd14

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sgtm.biskupcova27.cz`

### scope-72746207491bcbbf

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sgtm.cafe-mountain.com`

### scope-af9d8519be5b82f2

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sgtm.de.mondaine.com`

### scope-d733afa9a6c52dfa

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sgtm.elektroplein.2thenext.nl`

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

### scope-9376bfe02f1ad494

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sgtm.kosstom.com`

### scope-91d0b1fbcf0c8ddc

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sgtm.ldr.co.il`

### scope-313905f0d7d4588f

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sgtm.luminosdate.com`

### scope-6bf36d1fd461967f

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sgtm.mangopeopleofficial.com`

### scope-31b3ba126e570c2c

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sgtm.noshirt.co.uk`

### scope-73c1e1a123594f92

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sgtm.pahaza.hr`

### scope-4b941e9f92e01297

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sgtm.parfimo.hr`

### scope-6419aa539613a7f0

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sgtm.parfimo.si`

### scope-731860546dabe541

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sgtm.pivotree.com`

### scope-b1194176b826f86b

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sgtm.purecurepk.com`

### scope-4df4c5617e48fdbc

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sgtm.redmoringa.de`

### scope-b00bafd2244b2fdd

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sgtm.rimska34.cz`

### scope-ba6187673377ff09

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sgtm.titancontainers.com.au`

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

### scope-af4fe82dccc3886a

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sgtm.vitasunn.com`

### scope-64ba4855143fcaa5

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sgtm.westernmahemp.com`

### scope-84741b89552bd2fc

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,side.centrofisiomedic.it`

### scope-ff1c07f379da9c44

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,side.lafontanahotel.com`

### scope-17d4de1d1daef935

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sky-net.or.jp`

### scope-3d78af7bc5349334

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,smart-97282.cfd`

### scope-8cfb52eaa1eb939a

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,snap.vintagephotolab.com`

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

### scope-f3f38cdf15a61a7c

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,spookylinks.com`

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

### scope-cefb511eda69e476

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,ss.freecountry.com`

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

### scope-3b992292c87e97f3

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,ss.hardparty.ru`

### scope-37d234ab69bea846

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,ss.heatsense.dk`

### scope-1a2259c0ec853252

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,ss.jasongregory.co.za`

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

### scope-299eff2107b4ec7b

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,ss.oekomarkt.co`

### scope-36e4b058b7238332

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,ss.parvum.es`

### scope-598e0e2ec61e6aaf

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,ss.parvum.it`

### scope-b13fa117ce57ac16

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,ss.plottersachen.de`

### scope-4df763fb98b45695

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,ss.rarecoloreddiamonds.com`

### scope-a85744a0ebb814f0

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,ss.ratesuper.com`

### scope-bd7367611eec1487

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,ss.reconectaoficial.org`

### scope-7770d650bf4683f0

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,ss.remodelinggrowth.systems`

### scope-3912509e2fcc01c3

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,ss.toptrainers.app`

### scope-0a11a2f6bbd2e407

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,ss.traductionscertifiees.lu`

### scope-41f8aa41b7ee0071

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,ss.trusmile-now.com`

### scope-a0b71a1333c05757

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,ss.vetguardrx.com`

### scope-2afe0bcfc8e96f83

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,ss.victoriavalenza.com`

### scope-461f4ba06c2aeae2

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,ssace.allcolourenvelopes.co.uk`

### scope-4d32e426ebe01405

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,ssc-us.halfmoonseminars.org`

### scope-c9db62dc096f4751

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,ssc-us.pesipublishing.com`

### scope-50fc580ddd8dfbad

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,ssc.krudtteltet.dk`

### scope-a8b47b3b94cc36e5

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sskv2.isic.nl`

### scope-175bfcbd3c3eb946

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,ssplay.matchbingo.co.uk`

### scope-4a92b6345ed48771

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sst.apexpertsenpatrimoine.fr`

### scope-ea98bda97dd84264

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sst.atkestanesurubu.com`

### scope-f03547ab54f97807

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sst.bioboostlabsllc.com`

### scope-a14f284ca6eb57c3

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sst.canyonranch.com`

### scope-85694eb4ee531d98

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sst.e-visa.org`

### scope-70de71f574b41c2d

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sst.eataly.de`

### scope-2380684dcfbb0922

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sst.frogmouthponds.com.au`

### scope-bfecc1ee5fe1128a

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sst.italiandelionline.co.za`

### scope-211299665a49ba3e

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sst.kremio.sk`

### scope-973ce2f4bc766667

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sst.linnetdrum.com`

### scope-f4f8eb13cadf0bef

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sst.maisoonofficefurniture.com`

### scope-dc1aa0ccfdfa760d

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sst.managementfmp.com`

### scope-ecdffe2637ca9229

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sst.maximumkonferencia.hu`

### scope-8b0dac15b23f8656

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sst.medibilje.rs`

### scope-45b3f3cb191e933c

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sst.nicolasschmit.eu`

### scope-ac45436dc586c0e2

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sst.nieuw-allardsoog.nl`

### scope-a614377ebd8a7ecb

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sst.noctera.no`

### scope-344ee2bf8b4ebc59

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sst.oldmoneylabel.com`

### scope-4e3ab4f068ad12bb

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sst.payoff.ch`

### scope-c504877d918371e1

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sst.pot-verhuizingen.nl`

### scope-2244f280db364895

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sst.pranarestaurant.co.uk`

### scope-5854a734292a19ac

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sst.ramcricket.co.uk`

### scope-323ef45cdbd0aff2

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sst.surfacescare.com.au`

### scope-c5d71da72c615af2

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sst.taxwire.com`

### scope-aab7bfb59fa0e563

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sst.travel4med.com`

### scope-30384ab9e10b28be

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sst.trazos.de`

### scope-edf6c135fd790389

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sst.xtrons.co.jp`

### scope-1564325181b4d1d8

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sst.yogadrummondville.com`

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

### scope-6516378a9c1bf709

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sta.marianasachett.com.br`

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

### scope-635c74ccfc0eff92

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,static.bnsn.ai`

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

### scope-dc41412ded9b330e

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,svt.soamazing.com`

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

### scope-ae151bfcb2425a60

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,tatu.letseatit.com.br`

### scope-d69551c7a201b729

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,tbllem.com`

### scope-b47a6f92d07a7270

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,thtadnet.com`

### scope-b0180292feb57eef

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,tirinavoxolano.com`

### scope-d80dfe9b80849672

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,tm42.sleepandglow.de`

### scope-b8f09cbf8d4e8c06

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,tomato.girlbossclub.fr`

### scope-ff08964b41300609

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,track.gabonimilano.com.br`

### scope-86e3a4e98b4b2c0c

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,track.zonesante3r.com`

### scope-c4f336cf22c6cfe3

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,tracking.duorolgordijn.be`

### scope-ec3d750bb35be695

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,tracking.justicecenter.law`

### scope-c445a8f31fff8681

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,tracking.shopee.com.ar`

### scope-fe24fc321321b33d

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,tracklabs.dupesociety.store`

### scope-3c6e730a80614213

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,trailberg.com`

### scope-26083f42a39f8f23

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,triangle.com.data.adobedc.net`

### scope-537cf8166b54a140

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,trk.citydecks.de`

### scope-3136423674fcf84a

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,tt.klarearplugs.com`

### scope-0314aafedabc9b39

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,ucjmncxp.easybanker.no`

### scope-38713c3d7f99dc20

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,ucjmncxp.expertlaan.se`

### scope-3075a96ef1573c9a

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,ucjmncxp.finansia.fi`

### scope-70e59673f5131862

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,ussp.io`

### scope-e4311ea74cf57425

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,vhiwzqas.netlingerie.fr`

### scope-a5dcb8a79410b38e

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,web3000.co.uk`

### scope-441fc151ebbb88d7

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,webads.co.uk`

### scope-41e2cf8639695bea

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,weplayer.cc`

### scope-67d55a0d1f497814

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,wunderful.wunderbook.app`

### scope-92c2789f0dff2d40

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,wx.net.anwalt.de`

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

### scope-d58344aea0e0575a

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||admin.net.anwalt.de^`

### scope-0ba28a964dcdf236

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||ads-service.tiktok.com^`

### scope-9b6cc8eca3fc96ba

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||aeronautica.gob.pa^`

### scope-26ebd0fffc9d1aa6

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||affiliatefuture.co.uk^`

### scope-9966244938ef97d2

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||all360.aboveitall360.com^`

### scope-5a46423dbe7518bd

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||alpha.kbloom.sk^`

### scope-6d08a7cab304759a

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||analytics.trackad.ai^`

### scope-bb20d39f52dc4538

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||anthem.com.data.adobedc.net^`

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

### scope-b73073f7adcd48f2

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||aquarabiaqiddiyacity.com.data.adobedc.net^`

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

### scope-00f1214e81060bf9

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||bridge.intermundial.com.mx^`

### scope-2cfbd7ce8979bc07

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||cafe.lonardistribuidora.com.br^`

### scope-1f42ba93cf582b34

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||canttouchme.cielodesigns.nl^`

### scope-92bcfc6869863280

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||canttouchme.zorg-wijs.nl^`

### scope-e6e3669a39a89e8f

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||cdn.surf.inc^`

### scope-cc6c580739629bb4

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||cdntm.vioma.de^`

### scope-47cfdbc6dfd4d6dd

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||chvfszwf.solarpris.dk^`

### scope-48abfbb731bc5539

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||cl.healthy-orthopedics.com^`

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

### scope-139d4e1397ea6e40

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||dcsg.com.data.adobedc.net^`

### scope-829ae38801bc9128

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||dennec-systems.de^`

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

### scope-966111afd2eee81c

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||dt.baer-shoes.com^`

### scope-b016de150df80e5b

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||dwga.dacut-mi.store^`

### scope-05f74e2152f69366

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||dwga.fitzroy-travel.com^`

### scope-5f8f92767ad3df6e

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||dwga.sportschule-kubis.de^`

### scope-0ef14a2abe25b421

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||edge.net.jumia.com.gh^`

### scope-4a076d30b5216c26

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||edirectory.co.uk^`

### scope-5b096accec64ed4e

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||eeoyzzeg.casece.com^`

### scope-cca0d5c414e253bd

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||email-favorita.com.data.adobedc.net^`

### scope-672b7c356b21b360

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||enablementadobe.com.data.adobedc.net^`

### scope-791d7e49806e690c

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||erdev2.eulerian.io^`

### scope-40f20ebb527d2050

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||erdev5.eulerian.io^`

### scope-d7a93f9ea0b97234

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||eve.wearever.pl^`

### scope-505a74e4865465b3

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||f1.stilmma.gr^`

### scope-62a4315f198334ef

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||fast.paraisoloja.com^`

### scope-8fb99378b48e9428

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||fenomenologyphotoartgallery.eu^`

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

### scope-de349819e1ddbf21

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||formalytics.dev^`

### scope-6bf3dbf4fd31ddf8

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||freecounters.co.uk^`

### scope-14ed9644b56e6a9a

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||g.genusswald.de^`

### scope-7b1bada97032f9d2

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||get.ukg.com^`

### scope-43ccdfc317012d35

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||gfsrv.net^`

### scope-6976d60a307e740e

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||ggl.plafonniermoderne.com^`

### scope-6d17eeb95fa21279

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||ggl.tendance-jeans.com^`

### scope-dc6d69651038ece7

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||ggl.univers-plaid.com^`

### scope-68138f9c2bcd78bc

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||ggl.univers-viking.com^`

### scope-832125be8a722396

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||go.drkrollcares.com^`

### scope-afcbdf8821e5d5cb

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||gtag.lifetreehealth.com^`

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

### scope-4c7558c0fc123cc0

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||gtm.ethika.com^`

### scope-bf10c185f489e9dc

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||gtm.etunnel.it^`

### scope-584a881fdc8a71f0

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||gtm.falkogbille.dk^`

### scope-9d96adb69c4de14f

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||gtm.greenup.lt^`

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

### scope-9fbc149bd98d18c3

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||gtm.sticlatermorezistenta.ro^`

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

### scope-e1f69befd0c38cd4

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||info.jjproperty.com.sg^`

### scope-e9fab24adebb708d

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||innovation.oostlandmini.nl^`

### scope-4f12435e9f7198aa

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||insights.kruizinga.se^`

### scope-f59243fd8ab895c8

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||izu.co.jp^`

### scope-eb87bd5101e95d15

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||jqdqgirb.lesdeux.se^`

### scope-2bfcb1fa99f5e8a1

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||kids.senner-music.com^`

### scope-89f949aca8b94320

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||kit.fpvshop.cz^`

### scope-d0076465bfc3a118

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||kpmg.data.adobedc.net^`

### scope-15d9f1c50a0c133d

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||ks.kidzstations.com^`

### scope-e2986840ee33b6b8

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||kt1pq.mini-wasmachine.nl^`

### scope-b9ec5055e105ee7a

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||lean.cierpa.nl^`

### scope-62200b425d0e619f

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||lemon.meinefestanstellung-hymn.com^`

### scope-4dc5300ac177d053

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||lids.com.data.adobedc.net^`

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

### scope-09e938ecf1d7a3dd

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||looker.duvet-koenig.ch^`

### scope-441ff440596286c8

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||m.yourbabyacademy.ca^`

### scope-3333a87f993a13ee

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||mango.aviorio.com^`

### scope-55aa56fe1d233617

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||matomo02.stratis.pro^`

### scope-5a926197896b02bd

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||meer.newwavecatering.nl^`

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

### scope-d090d51f4b0bc8e4

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||mind.body-supplies.nl^`

### scope-3a3c3a3d4a1a1d89

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||miyazaki-catv.ne.jp^`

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

### scope-c49cfcc39bcffd95

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||oyisho.com^`

### scope-aa196a66bfceff6c

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||peida.baddecisions.studio^`

### scope-2aca9fbf462d6b6c

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||perficientdemo.com.data.adobedc.net^`

### scope-56b88c86779e4166

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||plusat.speelgoedcamera.nl^`

### scope-f96248f4ea0bac2b

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||polandvending.pl^`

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

### scope-69d987d857e3e56d

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||qgr.ph^`

### scope-5b83723d485a418f

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||rastreamento.pratesdelimapsiquiatria.com.br^`

### scope-087b977efbdf8f05

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||rjtpnsou.curvii.se^`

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

### scope-e0a33627f9c7d1a9

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||securetrackingnode.com^`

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

### scope-79fcbd2549da0233

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||server.moestshop.dk^`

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

### scope-15079f503b0d0660

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sgtm.argotswim.com^`

### scope-8ef1e919d7e654e2

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sgtm.auroracucine.it^`

### scope-dfb234fb2990257e

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sgtm.beerdrinkersofamerica.org^`

### scope-4ded9a75778dffcd

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sgtm.biskupcova27.cz^`

### scope-2f33bc4f8c7ac472

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sgtm.cafe-mountain.com^`

### scope-6a0f531eda6956a8

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sgtm.de.mondaine.com^`

### scope-b8ab049ac3cf52bb

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sgtm.elektroplein.2thenext.nl^`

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

### scope-8d7b6f37668611cb

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sgtm.kosstom.com^`

### scope-3e3e5b66cc6d9886

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sgtm.ldr.co.il^`

### scope-3ee0ea2a304033dc

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sgtm.luminosdate.com^`

### scope-dc4e46ae4b9fe4c4

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sgtm.mangopeopleofficial.com^`

### scope-9a8a4b9ccd898ea4

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sgtm.noshirt.co.uk^`

### scope-00ae28b46ece8772

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sgtm.pahaza.hr^`

### scope-3841c3f6a1f76737

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sgtm.parfimo.hr^`

### scope-6e6bcc74292c6143

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sgtm.parfimo.si^`

### scope-d4d7651f70696f87

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sgtm.pivotree.com^`

### scope-3627ee2d40197ef5

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sgtm.purecurepk.com^`

### scope-6f13f3ac998b5799

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sgtm.redmoringa.de^`

### scope-f95c739f66c41f4a

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sgtm.rimska34.cz^`

### scope-cf751cc2709035e3

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sgtm.titancontainers.com.au^`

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

### scope-22f1638c9b62d21d

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sgtm.vitasunn.com^`

### scope-3968ebdaf3764622

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sgtm.westernmahemp.com^`

### scope-0bb972f5f8b429e7

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||side.centrofisiomedic.it^`

### scope-4013de0570fedb22

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||side.lafontanahotel.com^`

### scope-c010bf460b415fe3

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sky-net.or.jp^`

### scope-481735b38b089547

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||smart-97282.cfd^`

### scope-a345c6a377e0e482

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||snap.vintagephotolab.com^`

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

### scope-b5f7af8d43a62074

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||spookylinks.com^`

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

### scope-fc33b192f57c8041

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||ss.freecountry.com^`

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

### scope-f7ec8627d1c213f0

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||ss.hardparty.ru^`

### scope-bf05eed3269b82a8

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||ss.heatsense.dk^`

### scope-05658746573ad942

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||ss.jasongregory.co.za^`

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

### scope-66682708f516fdef

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||ss.oekomarkt.co^`

### scope-7516c25d403bb91c

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||ss.parvum.es^`

### scope-2be32f8a3955246e

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||ss.parvum.it^`

### scope-f07ede0f7abf54c4

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||ss.plottersachen.de^`

### scope-4423a3e35a32cdf2

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||ss.rarecoloreddiamonds.com^`

### scope-4facb7186b1605c2

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||ss.ratesuper.com^`

### scope-3be080bea81fe959

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||ss.reconectaoficial.org^`

### scope-1b64137802e6033f

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||ss.remodelinggrowth.systems^`

### scope-fcd31cdef76d4342

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||ss.toptrainers.app^`

### scope-720ec31f13c9cdc7

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||ss.traductionscertifiees.lu^`

### scope-0e0cc8f813030763

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||ss.trusmile-now.com^`

### scope-d63c563021dc638d

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||ss.vetguardrx.com^`

### scope-42f4b9bbb5294927

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||ss.victoriavalenza.com^`

### scope-888dca004a4fc828

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||ssace.allcolourenvelopes.co.uk^`

### scope-c0d55f431c9c4bb5

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||ssc-us.halfmoonseminars.org^`

### scope-cd9026a11ac3a429

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||ssc-us.pesipublishing.com^`

### scope-eaf0bdf2a9ec8f21

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||ssc.krudtteltet.dk^`

### scope-078273f018032c2b

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sskv2.isic.nl^`

### scope-c4b2e82f6bf8c7e1

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||ssplay.matchbingo.co.uk^`

### scope-6d6bd5e4ec9a4ce7

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sst.apexpertsenpatrimoine.fr^`

### scope-57dc9c55dcd871ec

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sst.atkestanesurubu.com^`

### scope-0486fb4fd929a03c

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sst.bioboostlabsllc.com^`

### scope-abd6e4fc2f27876f

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sst.canyonranch.com^`

### scope-ae319f4a266180de

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sst.e-visa.org^`

### scope-40dd088e11022f98

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sst.eataly.de^`

### scope-09ceaf8568674f35

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sst.frogmouthponds.com.au^`

### scope-890a913c3560ca1c

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sst.italiandelionline.co.za^`

### scope-88489d51ec14c1c1

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sst.kremio.sk^`

### scope-44acc881636472c8

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sst.linnetdrum.com^`

### scope-d41bc89c75d01254

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sst.maisoonofficefurniture.com^`

### scope-dd7432bd19a4be03

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sst.managementfmp.com^`

### scope-33ef93841a4e43a5

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sst.maximumkonferencia.hu^`

### scope-e4e06f7602f3c660

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sst.medibilje.rs^`

### scope-384869c1ae2b0b2a

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sst.nicolasschmit.eu^`

### scope-b84306700a10dc77

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sst.nieuw-allardsoog.nl^`

### scope-43b2db2b00c8e3e0

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sst.noctera.no^`

### scope-d4d3309ef142a6c5

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sst.oldmoneylabel.com^`

### scope-7f60678a4487dd43

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sst.payoff.ch^`

### scope-3bf4b7c8d5faf547

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sst.pot-verhuizingen.nl^`

### scope-763960ae0787d23d

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sst.pranarestaurant.co.uk^`

### scope-c4529cd5956b9369

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sst.ramcricket.co.uk^`

### scope-8763e6d5b744bd85

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sst.surfacescare.com.au^`

### scope-1bdf45da7e0c8af8

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sst.taxwire.com^`

### scope-ed25e3d29cee8830

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sst.travel4med.com^`

### scope-a5a99354cf139468

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sst.trazos.de^`

### scope-ce449d9455a80ac3

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sst.xtrons.co.jp^`

### scope-6082b4046d7747b6

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sst.yogadrummondville.com^`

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

### scope-f931089fac7355bc

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sta.marianasachett.com.br^`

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

### scope-73ae31c7da0411cf

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||static.bnsn.ai^`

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

### scope-8b660496f9b48deb

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||svt.soamazing.com^`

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

### scope-7b31326d52f98ce8

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||tatu.letseatit.com.br^`

### scope-cf66a4dbd1a0348b

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||tbllem.com^`

### scope-d1ff43e06b6358e3

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||thtadnet.com^`

### scope-bcf11a3c4d629ad0

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||tirinavoxolano.com^`

### scope-588ef2c3d21719e3

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||tm42.sleepandglow.de^`

### scope-537e4baa80abb4c6

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||tomato.girlbossclub.fr^`

### scope-b1dacff43a86c874

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||track.gabonimilano.com.br^`

### scope-c37675323f2f1956

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||track.zonesante3r.com^`

### scope-fc3a152e7fd5b47f

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||tracking.duorolgordijn.be^`

### scope-4ae51bd1c493241b

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||tracking.justicecenter.law^`

### scope-edf7ae2dd6acdbe2

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||tracking.shopee.com.ar^`

### scope-57b725a620479d4c

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||tracklabs.dupesociety.store^`

### scope-65be2a843d805e22

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||trailberg.com^`

### scope-2af1dcec0e314d17

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||triangle.com.data.adobedc.net^`

### scope-102e2eddbd53bb3d

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||trk.citydecks.de^`

### scope-f8b40858afdb776d

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||tt.klarearplugs.com^`

### scope-b780ced7f521987a

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||ucjmncxp.easybanker.no^`

### scope-b624fb2ba820df84

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||ucjmncxp.expertlaan.se^`

### scope-8f441f0b5b154112

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||ucjmncxp.finansia.fi^`

### scope-4554a766391b0343

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||ussp.io^`

### scope-bf706b8cdb21f60f

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||vhiwzqas.netlingerie.fr^`

### scope-821ba6a9ed8bc313

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||web3000.co.uk^`

### scope-43828737fd3ca66c

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||webads.co.uk^`

### scope-d18c550010a5fe40

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||weplayer.cc^`

### scope-bed10593f38d873a

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||wunderful.wunderbook.app^`

### scope-f1c6e9818764b125

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||wx.net.anwalt.de^`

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
