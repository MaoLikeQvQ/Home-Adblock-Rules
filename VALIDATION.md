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

### scope-38815ac1d98333c4

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,87298ce120.com`

### scope-811b58004eac4a96

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,abcjmp.com`

### scope-8ab17c1be08b0d37

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,aeronautica.gob.pa`

### scope-79be65e4d25acbb8

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,affiliatefuture.co.uk`

### scope-947444ba451368b9

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,api.qgraph.io`

### scope-2e7171000387e13b

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,cjkassociates.co.in`

### scope-f38571fa5fd10fe7

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,cm.ksmobile.com`

### scope-b62efbd6222f4ca2

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,computingx.pl`

### scope-e26f301603020f6a

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,cz.cc`

### scope-2ab451cdf8f50267

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,darley.co.uk`

### scope-0953ad75afdc32f7

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,dennec-systems.de`

### scope-224796de2a8e5e54

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,edirectory.co.uk`

### scope-c462ae03d23d8a4c

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,elc.tomsk.ru`

### scope-4d006f9ad5aade3f

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,feebhumour.cfd`

### scope-a3e89819cb84d172

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,fenomenologyphotoartgallery.eu`

### scope-c8993bd1400865a7

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,formalytics.dev`

### scope-cfd36d5e12d75be7

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,gtm.madura.com`

### scope-d81ead03675153cd

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,hi1222.com`

### scope-90401441c0555bea

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,i.cdn.cnn.com`

### scope-bb9085aea520c1c9

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,izu.co.jp`

### scope-be0dc375f2e63661

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,miyazaki-catv.ne.jp`

### scope-e774c69ebef860fb

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,mspy.com`

### scope-355e091930a01446

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,nas-k.co.jp`

### scope-360948c8c960e7d4

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,naviroxaloveronjx.com`

### scope-4f2dd9d48b1753a2

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,nba.com.data.adobedc.net`

### scope-837685157aae61bd

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,oyisho.com`

### scope-d87e47a04590326e

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,polandvending.pl`

### scope-ca7955ea427a7815

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,qgr.ph`

### scope-4b8dc4260983dd4b

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,securetrackingnode.com`

### scope-17d4de1d1daef935

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sky-net.or.jp`

### scope-3d78af7bc5349334

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,smart-97282.cfd`

### scope-b7efe60402292e4c

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,solvexi.sbs`

### scope-5d7e26c5a08918af

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,ss.handyhand.dk`

### scope-87ac361a88e1a122

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,sun-inet.or.jp`

### scope-b47a6f92d07a7270

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,thtadnet.com`

### scope-b0180292feb57eef

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,tirinavoxolano.com`

### scope-dbebd90b7b015b40

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,trvl-px.com.edgekey.net`

### scope-a5dcb8a79410b38e

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,web3000.co.uk`

### scope-41e2cf8639695bea

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`DOMAIN-SUFFIX,weplayer.cc`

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

### scope-a2a182d287f5965f

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||87298ce120.com^`

### scope-db6189416f09826f

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||abcjmp.com^`

### scope-9b6cc8eca3fc96ba

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||aeronautica.gob.pa^`

### scope-26ebd0fffc9d1aa6

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||affiliatefuture.co.uk^`

### scope-089a8b472f0429c5

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||api.qgraph.io^`

### scope-01446660cecaa60b

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||cjkassociates.co.in^`

### scope-ad2ac1dadb14d546

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||cm.ksmobile.com^`

### scope-1770da29049cb78e

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||computingx.pl^`

### scope-13de90c9b1a2cda7

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||cz.cc^`

### scope-dbab11a024ccb5a2

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||darley.co.uk^`

### scope-829ae38801bc9128

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||dennec-systems.de^`

### scope-4a076d30b5216c26

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||edirectory.co.uk^`

### scope-5263bea9ccffb2c3

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||elc.tomsk.ru^`

### scope-e716a0bd5f4006a8

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||feebhumour.cfd^`

### scope-8fb99378b48e9428

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||fenomenologyphotoartgallery.eu^`

### scope-de349819e1ddbf21

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||formalytics.dev^`

### scope-e81f6e86bad920bc

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||gtm.madura.com^`

### scope-d3aca0f875e0e8d9

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||hi1222.com^`

### scope-e279646d3e793890

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||i.cdn.cnn.com^`

### scope-f59243fd8ab895c8

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||izu.co.jp^`

### scope-3a3c3a3d4a1a1d89

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||miyazaki-catv.ne.jp^`

### scope-dc8877ae93f58787

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||mspy.com^`

### scope-f9466d27383e6ba5

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||nas-k.co.jp^`

### scope-7c4a1c6501560260

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||naviroxaloveronjx.com^`

### scope-907dc92fda085ea0

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||nba.com.data.adobedc.net^`

### scope-c49cfcc39bcffd95

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||oyisho.com^`

### scope-f96248f4ea0bac2b

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||polandvending.pl^`

### scope-69d987d857e3e56d

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||qgr.ph^`

### scope-e0a33627f9c7d1a9

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||securetrackingnode.com^`

### scope-c010bf460b415fe3

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sky-net.or.jp^`

### scope-481735b38b089547

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||smart-97282.cfd^`

### scope-9346cedaa4df5021

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||solvexi.sbs^`

### scope-148e3bf8fbba0b1f

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||ss.handyhand.dk^`

### scope-fee69a70b510ea67

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||sun-inet.or.jp^`

### scope-d1ff43e06b6358e3

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||thtadnet.com^`

### scope-bcf11a3c4d629ad0

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||tirinavoxolano.com^`

### scope-4f2881c79bab83a6

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||trvl-px.com.edgekey.net^`

### scope-821ba6a9ed8bc313

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||web3000.co.uk^`

### scope-d18c550010a5fe40

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||weplayer.cc^`

### scope-929a23c0de7eb671

Broader suffix replaced exact/subdomain

- 目标：unknown
- 规则：`||zya.me^`

### allow-change-adguard_allow

Allow scope changed

### impact-a9185f2d4867f333

Pattern can intersect protected suffixes; synthetic witnesses are not real app evidence

- 目标：clash
- 规则：`DOMAIN-KEYWORD,-ad.sm.cn`
- 来源：awa-clash，sources/awa-clash.txt:1007
- gecko-service：`probe-ad.sm.cn.gecko.snssdk.com`（合成样例，不是实机请求）
- risk-control：`probe-ad.sm.cn.is.snssdk.com`（合成样例，不是实机请求）
- xiaomi-service：`probe-ad.sm.cn.tz.sec.xiaomi.com`（合成样例，不是实机请求）

### impact-0082db7e5e882fb3

Pattern can intersect protected suffixes; synthetic witnesses are not real app evidence

- 目标：clash
- 规则：`DOMAIN-KEYWORD,-ad.video.yximgs.com`
- 来源：awa-clash，sources/awa-clash.txt:1008
- gecko-service：`probe-ad.video.yximgs.com.gecko.snssdk.com`（合成样例，不是实机请求）
- risk-control：`probe-ad.video.yximgs.com.is.snssdk.com`（合成样例，不是实机请求）
- xiaomi-service：`probe-ad.video.yximgs.com.tz.sec.xiaomi.com`（合成样例，不是实机请求）

### impact-dbd8efd29647f375

Pattern can intersect protected suffixes; synthetic witnesses are not real app evidence

- 目标：clash
- 规则：`DOMAIN-KEYWORD,-ad.wtzw.com`
- 来源：awa-clash，sources/awa-clash.txt:1009
- gecko-service：`probe-ad.wtzw.com.gecko.snssdk.com`（合成样例，不是实机请求）
- risk-control：`probe-ad.wtzw.com.is.snssdk.com`（合成样例，不是实机请求）
- xiaomi-service：`probe-ad.wtzw.com.tz.sec.xiaomi.com`（合成样例，不是实机请求）

### impact-b153447f90355ff4

Pattern can intersect protected suffixes; synthetic witnesses are not real app evidence

- 目标：clash
- 规则：`DOMAIN-KEYWORD,-be-pack-sign.pglstatp-toutiao.com`
- 来源：awa-clash，sources/awa-clash.txt:1010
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
- 来源：awa-dns，sources/awa-dns.txt:993
- gecko-service：`probe-ad.sm.cn.gecko.snssdk.com`（合成样例，不是实机请求）
- risk-control：`probe-ad.sm.cn.is.snssdk.com`（合成样例，不是实机请求）
- xiaomi-service：`probe-ad.sm.cn.tz.sec.xiaomi.com`（合成样例，不是实机请求）

### impact-7499d33337faa518

Pattern can intersect protected suffixes; synthetic witnesses are not real app evidence

- 目标：adguard
- 规则：`*-ad.video.yximgs.com*`
- 来源：awa-dns，sources/awa-dns.txt:994
- gecko-service：`probe-ad.video.yximgs.com.gecko.snssdk.com`（合成样例，不是实机请求）
- risk-control：`probe-ad.video.yximgs.com.is.snssdk.com`（合成样例，不是实机请求）
- xiaomi-service：`probe-ad.video.yximgs.com.tz.sec.xiaomi.com`（合成样例，不是实机请求）

### impact-863c64916b43c713

Pattern can intersect protected suffixes; synthetic witnesses are not real app evidence

- 目标：adguard
- 规则：`*-ad.wtzw.com*`
- 来源：awa-dns，sources/awa-dns.txt:995
- gecko-service：`probe-ad.wtzw.com.gecko.snssdk.com`（合成样例，不是实机请求）
- risk-control：`probe-ad.wtzw.com.is.snssdk.com`（合成样例，不是实机请求）
- xiaomi-service：`probe-ad.wtzw.com.tz.sec.xiaomi.com`（合成样例，不是实机请求）

### impact-078083ab522df9cb

Pattern can intersect protected suffixes; synthetic witnesses are not real app evidence

- 目标：adguard
- 规则：`*-be-pack-sign.pglstatp-toutiao.com*`
- 来源：awa-dns，sources/awa-dns.txt:996
- gecko-service：`probe-be-pack-sign.pglstatp-toutiao.com.gecko.snssdk.com`（合成样例，不是实机请求）
- risk-control：`probe-be-pack-sign.pglstatp-toutiao.com.is.snssdk.com`（合成样例，不是实机请求）
- xiaomi-service：`probe-be-pack-sign.pglstatp-toutiao.com.tz.sec.xiaomi.com`（合成样例，不是实机请求）


完整变更见 validation.json，处理与原文位置见 decisions.json、rules.jsonl.gz。
