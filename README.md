# RSSHUB

**Verified RSS feeds by country — a curated RSS and Atom feed directory.** 270 public news, blog, and technology feeds from 30 countries, each fetched over HTTP and parsed as a non-empty RSS, Atom, or RDF feed before inclusion.

RSSHUB is an open directory of RSS feeds and Atom feeds for news readers, researchers, and developers. Browse the verified country feeds below, import [`feeds.csv`](feeds.csv) into your own tools, or run the bundled verification script to re-check every URL.

<a id="overview"></a>
## Overview

| | |
|---|---|
| Countries | **30** |
| Verified feeds | **270** |
| Feeds per country | 9 |
| Formats | RSS 2.0, Atom and RDF (RSS 1.0) |
| Last verification | 26 December 2026 |
| Bulk discovery (earlier round) | 809 unique candidate URLs → 397 valid, 412 rejected |
| Expansion scan (this revision) | 125 unique candidate URLs → 71 valid, 54 rejected |
| Final check | 270/270 feeds valid |

This directory is not an app or a hosting service; it links to feeds published by their respective outlets. Every URL in the tables returned HTTP 200 and parsed as a valid RSS, Atom, or RDF document with at least one content item at the time of verification.

<a id="how-to-use"></a>
## How to use

1. **Subscribe directly:** copy any feed URL from the country tables below into your RSS reader.
2. **Filter or import the CSV:** [`feeds.csv`](feeds.csv) contains all 270 feeds with the columns `country`, `site`, and `rss_url`. Filter it by `country` in a spreadsheet, or convert the rows to OPML and import that file into your reader (most RSS/Atom clients, including Feedly, Inoreader, NewsBlur, NetNewsWire, Thunderbird, and FreshRSS, support OPML import).
3. **Re-check the list:** publishers occasionally change or retire feed URLs; run the verifier in [Verify the feeds yourself](#verify-yourself) to check the current status.

Example rows from [`feeds.csv`](feeds.csv):

```csv
country,site,rss_url
Türkiye,BBC Türkçe,https://feeds.bbci.co.uk/turkce/rss.xml
United States,The New York Times,https://rss.nytimes.com/services/xml/rss/nyt/HomePage.xml
```

## Table of contents

- [Overview](#overview)
- [How to use](#how-to-use)
- [Verification method](#verification)
- [Country tables](#countries)
  - [Türkiye](#country-tr)
  - [United States](#country-us)
  - [United Kingdom](#country-gb)
  - [Germany](#country-de)
  - [France](#country-fr)
  - [Spain](#country-es)
  - [Italy](#country-it)
  - [Netherlands](#country-nl)
  - [Russia](#country-ru)
  - [Ukraine](#country-ua)
  - [Japan](#country-jp)
  - [South Korea](#country-kr)
  - [China](#country-cn)
  - [India](#country-in)
  - [Brazil](#country-br)
  - [Mexico](#country-mx)
  - [Canada](#country-ca)
  - [Australia](#country-au)
  - [Saudi Arabia](#country-sa)
  - [Egypt](#country-eg)
  - [Argentina](#country-ar)
  - [Ireland](#country-ie)
  - [Sweden](#country-se)
  - [Norway](#country-no)
  - [Denmark](#country-dk)
  - [Switzerland](#country-ch)
  - [Poland](#country-pl)
  - [Indonesia](#country-id)
  - [Nigeria](#country-ng)
  - [South Africa](#country-za)
- [CSV and bulk usage](#csv)
- [Verify the feeds yourself](#verify-yourself)
- [Contributing](#contributing)
- [Scope and limitations](#scope)

<a id="verification"></a>
## Verification method

Every URL had to pass the same strict rule before entering the tables:

1. The candidate URL was requested with HTTP GET using a browser User-Agent, redirect following, and gzip support.
2. The response had to return HTTP 200, be under 8 MB, and parse as XML.
3. The root element had to be `rss`, `feed` (Atom), or `rdf` (RSS 1.0), and the document had to contain at least one `item` or `entry`.
4. HTML error pages, empty bodies, 4xx/5xx responses, SSL errors, and zero-item documents were rejected.
5. All 270 selected feeds were re-run with `scripts/verify_feeds.py` immediately before publishing; every feed passed (`270/270`).

**Scan numbers (26 December 2026):** the earlier bulk discovery attempt scanned 809 unique candidate URLs and found 397 valid and 412 rejected. This revision's expansion scans tested 125 unique candidate URLs with `scripts/validate.py` and found 71 valid and 54 rejected; duplicate candidate URLs were counted once. Four new feeds were selected for each of the 30 countries (120 new feeds, bringing the total from 150 to 270), and the final verification passed 270/270.

> Verification is a snapshot. Publishers can change or shut down feed URLs; use the script below to check them again.

<a id="countries"></a>
## Country tables

30 countries, 9 feeds each (270 total). The tables match [`feeds.csv`](feeds.csv) in the same order and with the same content. Site names are kept in their original language where appropriate.

<a id="country-tr"></a>
### Türkiye

| Site / Publisher | RSS feed URL |
|---|---|
| BBC Türkçe | [https://feeds.bbci.co.uk/turkce/rss.xml](https://feeds.bbci.co.uk/turkce/rss.xml) |
| Cumhuriyet | [https://www.cumhuriyet.com.tr/rss](https://www.cumhuriyet.com.tr/rss) |
| DW Türkçe | [https://rss.dw.com/rdf/rss-tur-all](https://rss.dw.com/rdf/rss-tur-all) |
| Hürriyet | [https://www.hurriyet.com.tr/rss/anasayfa](https://www.hurriyet.com.tr/rss/anasayfa) |
| Webrazzi | [https://webrazzi.com/feed](https://webrazzi.com/feed) |
| Euronews Türkçe | [https://tr.euronews.com/rss](https://tr.euronews.com/rss) |
| Sözcü | [https://www.sozcu.com.tr/feeds-rss-category-sozcu](https://www.sozcu.com.tr/feeds-rss-category-sozcu) |
| NTV | [https://www.ntv.com.tr/turkiye.rss](https://www.ntv.com.tr/turkiye.rss) |
| Anadolu Ajansı | [https://www.aa.com.tr/tr/rss/default?cat=guncel](https://www.aa.com.tr/tr/rss/default?cat=guncel) |

<a id="country-us"></a>
### United States

| Site / Publisher | RSS feed URL |
|---|---|
| The New York Times | [https://rss.nytimes.com/services/xml/rss/nyt/HomePage.xml](https://rss.nytimes.com/services/xml/rss/nyt/HomePage.xml) |
| CNN | [http://rss.cnn.com/rss/edition.rss](http://rss.cnn.com/rss/edition.rss) |
| NPR | [https://feeds.npr.org/1001/rss.xml](https://feeds.npr.org/1001/rss.xml) |
| The Washington Post World | [https://feeds.washingtonpost.com/rss/world](https://feeds.washingtonpost.com/rss/world) |
| TechCrunch | [https://techcrunch.com/feed/](https://techcrunch.com/feed/) |
| The Verge | [https://www.theverge.com/rss/index.xml](https://www.theverge.com/rss/index.xml) |
| Wired | [https://www.wired.com/feed/rss](https://www.wired.com/feed/rss) |
| NBC News | [https://feeds.nbcnews.com/nbcnews/public/news](https://feeds.nbcnews.com/nbcnews/public/news) |
| Fox News | [https://moxie.foxnews.com/google-publisher/latest.xml](https://moxie.foxnews.com/google-publisher/latest.xml) |

<a id="country-gb"></a>
### United Kingdom

| Site / Publisher | RSS feed URL |
|---|---|
| BBC News | [https://feeds.bbci.co.uk/news/rss.xml](https://feeds.bbci.co.uk/news/rss.xml) |
| The Guardian World | [https://www.theguardian.com/world/rss](https://www.theguardian.com/world/rss) |
| Sky News | [https://feeds.skynews.com/feeds/rss/home.xml](https://feeds.skynews.com/feeds/rss/home.xml) |
| Financial Times | [https://www.ft.com/rss/home/international](https://www.ft.com/rss/home/international) |
| The Economist | [https://www.economist.com/finance-and-economics/rss.xml](https://www.economist.com/finance-and-economics/rss.xml) |
| Daily Mail | [https://www.dailymail.com/articles.rss](https://www.dailymail.com/articles.rss) |
| Metro | [https://metro.co.uk/feed/](https://metro.co.uk/feed/) |
| Evening Standard | [https://www.standard.co.uk/rss](https://www.standard.co.uk/rss) |
| The Sun | [https://www.thesun.co.uk/feed/](https://www.thesun.co.uk/feed/) |

<a id="country-de"></a>
### Germany

| Site / Publisher | RSS feed URL |
|---|---|
| Tagesschau | [https://www.tagesschau.de/index~rss2.xml](https://www.tagesschau.de/index~rss2.xml) |
| Der Spiegel | [https://www.spiegel.de/schlagzeilen/index.rss](https://www.spiegel.de/schlagzeilen/index.rss) |
| ZDF heute | [https://www.zdfheute.de/rss/zdf/nachrichten](https://www.zdfheute.de/rss/zdf/nachrichten) |
| Die Zeit | [https://newsfeed.zeit.de/index](https://newsfeed.zeit.de/index) |
| heise online | [https://www.heise.de/rss/heise-atom.xml](https://www.heise.de/rss/heise-atom.xml) |
| Süddeutsche Zeitung | [https://rss.sueddeutsche.de/rss/Topthemen](https://rss.sueddeutsche.de/rss/Topthemen) |
| n-tv | [https://www.n-tv.de/rss](https://www.n-tv.de/rss) |
| Stern | [https://www.stern.de/feed/standard/all/](https://www.stern.de/feed/standard/all/) |
| Handelsblatt | [https://feeds.cms.handelsblatt.com/schlagzeilen](https://feeds.cms.handelsblatt.com/schlagzeilen) |

<a id="country-fr"></a>
### France

| Site / Publisher | RSS feed URL |
|---|---|
| Le Monde | [https://www.lemonde.fr/rss/une.xml](https://www.lemonde.fr/rss/une.xml) |
| Le Figaro | [https://www.lefigaro.fr/rss/figaro_actualites.xml](https://www.lefigaro.fr/rss/figaro_actualites.xml) |
| France 24 | [https://www.france24.com/fr/rss](https://www.france24.com/fr/rss) |
| RFI | [https://www.rfi.fr/fr/rss](https://www.rfi.fr/fr/rss) |
| Franceinfo | [https://www.franceinfo.fr/titres.rss](https://www.franceinfo.fr/titres.rss) |
| Libération | [https://www.liberation.fr/arc/outboundfeeds/rss/?outputType=xml](https://www.liberation.fr/arc/outboundfeeds/rss/?outputType=xml) |
| Mediapart | [https://www.mediapart.fr/articles/feed](https://www.mediapart.fr/articles/feed) |
| L'Express | [https://www.lexpress.fr/arc/outboundfeeds/rss/alaune.xml](https://www.lexpress.fr/arc/outboundfeeds/rss/alaune.xml) |
| Courrier international | [https://www.courrierinternational.com/feed/all/rss.xml](https://www.courrierinternational.com/feed/all/rss.xml) |

<a id="country-es"></a>
### Spain

| Site / Publisher | RSS feed URL |
|---|---|
| El País | [https://feeds.elpais.com/mrss-s/pages/ep/site/elpais.com/portada](https://feeds.elpais.com/mrss-s/pages/ep/site/elpais.com/portada) |
| El Mundo | [https://www.elmundo.es/rss/portada.xml](https://www.elmundo.es/rss/portada.xml) |
| 20minutos | [https://www.20minutos.es/rss](https://www.20minutos.es/rss) |
| La Vanguardia | [https://www.lavanguardia.com/rss/home.xml](https://www.lavanguardia.com/rss/home.xml) |
| Xataka | [https://www.xataka.com/feedburner.xml](https://www.xataka.com/feedburner.xml) |
| ElDiario.es | [https://www.eldiario.es/rss/](https://www.eldiario.es/rss/) |
| El Español | [https://www.elespanol.com/rss/](https://www.elespanol.com/rss/) |
| Marca | [https://www.marca.com/rss/portada.xml](https://www.marca.com/rss/portada.xml) |
| Cinco Días | [https://feeds.elpais.com/mrss-s/pages/ep/site/cincodias.elpais.com/portada](https://feeds.elpais.com/mrss-s/pages/ep/site/cincodias.elpais.com/portada) |

<a id="country-it"></a>
### Italy

| Site / Publisher | RSS feed URL |
|---|---|
| ANSA | [https://www.ansa.it/sito/ansait_rss.xml](https://www.ansa.it/sito/ansait_rss.xml) |
| la Repubblica | [https://www.repubblica.it/rss/homepage/rss2.0.xml](https://www.repubblica.it/rss/homepage/rss2.0.xml) |
| Corriere della Sera | [https://www.corriere.it/rss/homepage.xml](https://www.corriere.it/rss/homepage.xml) |
| Il Sole 24 Ore | [https://www.ilsole24ore.com/rss/italia.xml](https://www.ilsole24ore.com/rss/italia.xml) |
| Wired Italia | [https://www.wired.it/feed/rss](https://www.wired.it/feed/rss) |
| Il Fatto Quotidiano | [https://www.ilfattoquotidiano.it/feed/](https://www.ilfattoquotidiano.it/feed/) |
| Rai News | [https://www.rainews.it/rss/tutti](https://www.rainews.it/rss/tutti) |
| Il Messaggero | [https://www.ilmessaggero.it/rss/home.xml](https://www.ilmessaggero.it/rss/home.xml) |
| Adnkronos | [https://www.adnkronos.com/RSS_PrimaPagina.xml](https://www.adnkronos.com/RSS_PrimaPagina.xml) |

<a id="country-nl"></a>
### Netherlands

| Site / Publisher | RSS feed URL |
|---|---|
| NOS Nieuws | [https://feeds.nos.nl/nosnieuwsalgemeen](https://feeds.nos.nl/nosnieuwsalgemeen) |
| NRC | [https://www.nrc.nl/rss/](https://www.nrc.nl/rss/) |
| De Telegraaf | [https://www.telegraaf.nl/rss/](https://www.telegraaf.nl/rss/) |
| NU.nl | [https://www.nu.nl/rss/Algemeen](https://www.nu.nl/rss/Algemeen) |
| RTL Nieuws | [https://www.rtl.nl/rss.xml](https://www.rtl.nl/rss.xml) |
| Algemeen Dagblad | [https://www.ad.nl/home/rss.xml](https://www.ad.nl/home/rss.xml) |
| Het Parool | [https://www.parool.nl/rss.xml](https://www.parool.nl/rss.xml) |
| Trouw | [https://www.trouw.nl/rss.xml](https://www.trouw.nl/rss.xml) |
| DutchNews.nl | [https://www.dutchnews.nl/feed/](https://www.dutchnews.nl/feed/) |

<a id="country-ru"></a>
### Russia

| Site / Publisher | RSS feed URL |
|---|---|
| Meduza (English) | [https://meduza.io/rss/en/all](https://meduza.io/rss/en/all) |
| BBC Russian | [https://feeds.bbci.co.uk/russian/rss.xml](https://feeds.bbci.co.uk/russian/rss.xml) |
| The Moscow Times | [https://www.themoscowtimes.com/rss/news](https://www.themoscowtimes.com/rss/news) |
| Novaya Gazeta Europe | [https://novayagazeta.eu/feed/rss](https://novayagazeta.eu/feed/rss) |
| Kommersant | [https://www.kommersant.ru/rss/news.xml](https://www.kommersant.ru/rss/news.xml) |
| Meduza (RU) | [https://meduza.io/rss/all](https://meduza.io/rss/all) |
| RBC | [https://rssexport.rbc.ru/rbcnews/news/30/full.rss](https://rssexport.rbc.ru/rbcnews/news/30/full.rss) |
| TASS | [https://tass.com/rss/v2.xml](https://tass.com/rss/v2.xml) |
| Lenta.ru | [https://lenta.ru/rss/news](https://lenta.ru/rss/news) |

<a id="country-ua"></a>
### Ukraine

| Site / Publisher | RSS feed URL |
|---|---|
| Ukrainska Pravda | [https://www.pravda.com.ua/rss/](https://www.pravda.com.ua/rss/) |
| Kyiv Post | [https://www.kyivpost.com/feed](https://www.kyivpost.com/feed) |
| Ukrinform (English) | [https://www.ukrinform.net/rss/block-lastnews](https://www.ukrinform.net/rss/block-lastnews) |
| Espreso | [https://espreso.tv/rss](https://espreso.tv/rss) |
| The New Voice of Ukraine | [https://english.nv.ua/rss/all_english.xml](https://english.nv.ua/rss/all_english.xml) |
| Ukrainska Pravda (EN) | [https://www.pravda.com.ua/eng/rss/](https://www.pravda.com.ua/eng/rss/) |
| Ukrinform (UA) | [https://www.ukrinform.ua/rss/block-lastnews](https://www.ukrinform.ua/rss/block-lastnews) |
| TSN | [https://tsn.ua/rss](https://tsn.ua/rss) |
| ArmyInform | [https://armyinform.com.ua/feed/](https://armyinform.com.ua/feed/) |

<a id="country-jp"></a>
### Japan

| Site / Publisher | RSS feed URL |
|---|---|
| The Japan Times | [https://www.japantimes.co.jp/feed/](https://www.japantimes.co.jp/feed/) |
| NHK News | [https://www3.nhk.or.jp/rss/news/cat0.xml](https://www3.nhk.or.jp/rss/news/cat0.xml) |
| The Asahi Shimbun | [https://www.asahi.com/rss/asahi/newsheadlines.rdf](https://www.asahi.com/rss/asahi/newsheadlines.rdf) |
| Nikkei Asia | [https://asia.nikkei.com/rss/feed/nar](https://asia.nikkei.com/rss/feed/nar) |
| SoraNews24 | [https://soranews24.com/feed/](https://soranews24.com/feed/) |
| Nippon.com | [https://www.nippon.com/list/feed/rss_en](https://www.nippon.com/list/feed/rss_en) |
| Anime News Network | [https://www.animenewsnetwork.com/all/rss.xml?ann-edition=us](https://www.animenewsnetwork.com/all/rss.xml?ann-edition=us) |
| Tokyo Cheapo | [https://tokyocheapo.com/feed/](https://tokyocheapo.com/feed/) |
| Unseen Japan | [https://unseen-japan.com/feed/](https://unseen-japan.com/feed/) |

<a id="country-kr"></a>
### South Korea

| Site / Publisher | RSS feed URL |
|---|---|
| Yonhap | [https://en.yna.co.kr/RSS/news.xml](https://en.yna.co.kr/RSS/news.xml) |
| The Korea Times | [https://feed.koreatimes.co.kr/k/allnews.xml](https://feed.koreatimes.co.kr/k/allnews.xml) |
| Chosun Ilbo | [https://www.chosun.com/arc/outboundfeeds/rss/?outputType=xml](https://www.chosun.com/arc/outboundfeeds/rss/?outputType=xml) |
| The Hankyoreh | [https://www.hani.co.kr/rss](https://www.hani.co.kr/rss) |
| KBS World | [https://world.kbs.co.kr/rss/rss_news.htm?lang=e](https://world.kbs.co.kr/rss/rss_news.htm?lang=e) |
| Korea Herald | [https://www.koreaherald.com/rss/newsAll](https://www.koreaherald.com/rss/newsAll) |
| Donga Ilbo | [https://rss.donga.com/national.xml](https://rss.donga.com/national.xml) |
| Maeil Business Newspaper | [https://www.mk.co.kr/rss/30000001/](https://www.mk.co.kr/rss/30000001/) |
| SBS News | [https://news.sbs.co.kr/news/SectionRssFeed.do?sectionId=01](https://news.sbs.co.kr/news/SectionRssFeed.do?sectionId=01) |

<a id="country-cn"></a>
### China

| Site / Publisher | RSS feed URL |
|---|---|
| ECNS | [https://www.ecns.cn/rss/rss.xml](https://www.ecns.cn/rss/rss.xml) |
| CGTN | [https://www.cgtn.com/subscribe/rss/section/china.xml](https://www.cgtn.com/subscribe/rss/section/china.xml) |
| South China Morning Post | [https://www.scmp.com/rss/91/feed/](https://www.scmp.com/rss/91/feed/) |
| Sixth Tone | [https://api.sixthtone.com/cont/output/rssApi](https://api.sixthtone.com/cont/output/rssApi) |
| Pandaily | [https://pandaily.com/feed/](https://pandaily.com/feed/) |
| Global Times | [https://www.globaltimes.cn/rss/outbrain.xml](https://www.globaltimes.cn/rss/outbrain.xml) |
| CGTN World | [https://www.cgtn.com/subscribe/rss/section/world.xml](https://www.cgtn.com/subscribe/rss/section/world.xml) |
| China Digital Times | [https://chinadigitaltimes.net/feed/](https://chinadigitaltimes.net/feed/) |
| People's Daily Online | [http://en.people.cn/rss/90777.xml](http://en.people.cn/rss/90777.xml) |

<a id="country-in"></a>
### India

| Site / Publisher | RSS feed URL |
|---|---|
| The Times of India | [https://timesofindia.indiatimes.com/rssfeedstopstories.cms](https://timesofindia.indiatimes.com/rssfeedstopstories.cms) |
| The Hindu | [https://www.thehindu.com/news/national/feeder/default.rss](https://www.thehindu.com/news/national/feeder/default.rss) |
| Hindustan Times | [https://www.hindustantimes.com/feeds/rss/india-news/rssfeed.xml](https://www.hindustantimes.com/feeds/rss/india-news/rssfeed.xml) |
| The Indian Express | [https://indianexpress.com/section/india/feed/](https://indianexpress.com/section/india/feed/) |
| Mint | [https://www.livemint.com/rss/news](https://www.livemint.com/rss/news) |
| NDTV | [https://feeds.feedburner.com/ndtvnews-top-stories](https://feeds.feedburner.com/ndtvnews-top-stories) |
| The Economic Times | [https://economictimes.indiatimes.com/rssfeedstopstories.cms](https://economictimes.indiatimes.com/rssfeedstopstories.cms) |
| India Today | [https://www.indiatoday.in/rss/home](https://www.indiatoday.in/rss/home) |
| BBC Hindi | [https://feeds.bbci.co.uk/hindi/rss.xml](https://feeds.bbci.co.uk/hindi/rss.xml) |

<a id="country-br"></a>
### Brazil

| Site / Publisher | RSS feed URL |
|---|---|
| G1 | [https://g1.globo.com/rss/g1/](https://g1.globo.com/rss/g1/) |
| Folha de S.Paulo | [https://feeds.folha.uol.com.br/emcimadahora/rss091.xml](https://feeds.folha.uol.com.br/emcimadahora/rss091.xml) |
| O Globo | [https://oglobo.globo.com/rss/oglobo/](https://oglobo.globo.com/rss/oglobo/) |
| Estadão | [https://www.estadao.com.br/arc/outboundfeeds/rss/?outputType=xml](https://www.estadao.com.br/arc/outboundfeeds/rss/?outputType=xml) |
| CNN Brasil | [https://admin.cnnbrasil.com.br/feed/](https://admin.cnnbrasil.com.br/feed/) |
| Metrópoles | [https://www.metropoles.com/feed](https://www.metropoles.com/feed) |
| Exame | [https://exame.com/feed/](https://exame.com/feed/) |
| InfoMoney | [https://www.infomoney.com.br/feed/](https://www.infomoney.com.br/feed/) |
| Agência Brasil | [https://agenciabrasil.ebc.com.br/rss/ultimasnoticias/feed.xml](https://agenciabrasil.ebc.com.br/rss/ultimasnoticias/feed.xml) |

<a id="country-mx"></a>
### Mexico

| Site / Publisher | RSS feed URL |
|---|---|
| El Financiero | [https://www.elfinanciero.com.mx/arc/outboundfeeds/rss/?outputType=xml](https://www.elfinanciero.com.mx/arc/outboundfeeds/rss/?outputType=xml) |
| Expansión | [https://expansion.mx/rss](https://expansion.mx/rss) |
| La Jornada | [https://www.jornada.com.mx/rss/edicion.xml?v=1](https://www.jornada.com.mx/rss/edicion.xml?v=1) |
| Reforma | [https://www.reforma.com/rss/portada.xml](https://www.reforma.com/rss/portada.xml) |
| Xataka México | [https://www.xataka.com.mx/feedburner.xml](https://www.xataka.com.mx/feedburner.xml) |
| Excélsior | [https://www.excelsior.com.mx/rss](https://www.excelsior.com.mx/rss) |
| 24 Horas | [https://24-horas.mx/feed/](https://24-horas.mx/feed/) |
| Alto Nivel | [https://www.altonivel.com.mx/feed/](https://www.altonivel.com.mx/feed/) |
| Diario de Yucatán | [https://www.yucatan.com.mx/feed](https://www.yucatan.com.mx/feed) |

<a id="country-ca"></a>
### Canada

| Site / Publisher | RSS feed URL |
|---|---|
| CBC Top Stories | [https://www.cbc.ca/webfeed/rss/rss-topstories](https://www.cbc.ca/webfeed/rss/rss-topstories) |
| The Globe and Mail | [https://www.theglobeandmail.com/arc/outboundfeeds/rss/?outputType=xml](https://www.theglobeandmail.com/arc/outboundfeeds/rss/?outputType=xml) |
| National Post | [https://nationalpost.com/feed/](https://nationalpost.com/feed/) |
| La Presse | [https://www.lapresse.ca/actualites/rss](https://www.lapresse.ca/actualites/rss) |
| Global News | [https://globalnews.ca/feed/](https://globalnews.ca/feed/) |
| Le Devoir | [https://www.ledevoir.com/rss/manchettes.xml](https://www.ledevoir.com/rss/manchettes.xml) |
| Financial Post | [https://financialpost.com/feed/](https://financialpost.com/feed/) |
| Toronto Sun | [https://torontosun.com/feed/](https://torontosun.com/feed/) |
| The Tyee | [https://thetyee.ca/rss2.xml](https://thetyee.ca/rss2.xml) |

<a id="country-au"></a>
### Australia

| Site / Publisher | RSS feed URL |
|---|---|
| ABC News | [https://www.abc.net.au/news/feed/51120/rss.xml](https://www.abc.net.au/news/feed/51120/rss.xml) |
| The Sydney Morning Herald | [https://www.smh.com.au/rss/feed.xml](https://www.smh.com.au/rss/feed.xml) |
| The Guardian Australia | [https://www.theguardian.com/au/rss](https://www.theguardian.com/au/rss) |
| SBS News | [https://www.sbs.com.au/news/feed](https://www.sbs.com.au/news/feed) |
| 7News | [https://7news.com.au/rss](https://7news.com.au/rss) |
| The Age | [https://www.theage.com.au/rss/feed.xml](https://www.theage.com.au/rss/feed.xml) |
| Brisbane Times | [https://www.brisbanetimes.com.au/rss/feed.xml](https://www.brisbanetimes.com.au/rss/feed.xml) |
| The Conversation AU | [https://theconversation.com/au/articles.atom](https://theconversation.com/au/articles.atom) |
| Crikey | [https://www.crikey.com.au/feed/](https://www.crikey.com.au/feed/) |

<a id="country-sa"></a>
### Saudi Arabia

| Site / Publisher | RSS feed URL |
|---|---|
| Saudi Gazette | [https://saudigazette.com.sa/rssFeed/74](https://saudigazette.com.sa/rssFeed/74) |
| Al Watan | [https://www.alwatan.com.sa/rss.xml](https://www.alwatan.com.sa/rss.xml) |
| Al Madina | [https://www.al-madina.com/rssFeed/193](https://www.al-madina.com/rssFeed/193) |
| Asharq Al-Awsat | [https://english.aawsat.com/feed](https://english.aawsat.com/feed) |
| Sabq | [https://sabq.org/api/rss/articles](https://sabq.org/api/rss/articles) |
| Al Bilad | [https://www.albiladpress.com/rss](https://www.albiladpress.com/rss) |
| Al Jazirah | [https://www.al-jazirah.com/rss/ln.xml](https://www.al-jazirah.com/rss/ln.xml) |
| Ajel | [https://ajel.sa/rss.xml](https://ajel.sa/rss.xml) |
| Asharq Al-Awsat Arabic | [https://aawsat.com/feed](https://aawsat.com/feed) |

<a id="country-eg"></a>
### Egypt

| Site / Publisher | RSS feed URL |
|---|---|
| Egypt Independent | [https://www.egyptindependent.com/feed/](https://www.egyptindependent.com/feed/) |
| Daily News Egypt | [https://dailynewsegypt.com/feed/](https://dailynewsegypt.com/feed/) |
| Mada Masr | [https://www.madamasr.com/en/feed/](https://www.madamasr.com/en/feed/) |
| Enterprise | [https://enterpriseam.com/egypt/feed/](https://enterpriseam.com/egypt/feed/) |
| Sada Elbalad English | [https://see.news/feed](https://see.news/feed) |
| Egyptian Streets | [https://egyptianstreets.com/feed/](https://egyptianstreets.com/feed/) |
| Cairo 24 | [https://www.cairo24.com/rss.aspx](https://www.cairo24.com/rss.aspx) |
| Dostor | [https://www.dostor.org/rss](https://www.dostor.org/rss) |
| Daily News Egypt – Egypt | [https://dailynewsegypt.com/category/egypt/feed/](https://dailynewsegypt.com/category/egypt/feed/) |

<a id="country-ar"></a>
### Argentina

| Site / Publisher | RSS feed URL |
|---|---|
| Clarín | [https://www.clarin.com/rss/lo-ultimo/](https://www.clarin.com/rss/lo-ultimo/) |
| La Nación | [https://www.lanacion.com.ar/arc/outboundfeeds/rss/?outputType=xml](https://www.lanacion.com.ar/arc/outboundfeeds/rss/?outputType=xml) |
| Infobae | [https://www.infobae.com/arc/outboundfeeds/rss/?outputType=xml](https://www.infobae.com/arc/outboundfeeds/rss/?outputType=xml) |
| El Destape | [https://www.eldestapeweb.com/adjuntos/177/rss/home.xml](https://www.eldestapeweb.com/adjuntos/177/rss/home.xml) |
| TN | [https://tn.com.ar/arc/outboundfeeds/rss/?outputType=xml](https://tn.com.ar/arc/outboundfeeds/rss/?outputType=xml) |
| Perfil | [https://www.perfil.com/feed](https://www.perfil.com/feed) |
| El Cronista | [https://www.cronista.com/arc/outboundfeeds/rss/?outputType=xml](https://www.cronista.com/arc/outboundfeeds/rss/?outputType=xml) |
| Clarín Mundo | [https://www.clarin.com/rss/mundo/](https://www.clarin.com/rss/mundo/) |
| Infobae América | [https://www.infobae.com/arc/outboundfeeds/rss/category/america/mundo/](https://www.infobae.com/arc/outboundfeeds/rss/category/america/mundo/) |

<a id="country-ie"></a>
### Ireland

| Site / Publisher | RSS feed URL |
|---|---|
| The Irish Times | [https://www.irishtimes.com/arc/outboundfeeds/rss/?outputType=xml](https://www.irishtimes.com/arc/outboundfeeds/rss/?outputType=xml) |
| RTÉ News | [https://www.rte.ie/feeds/rss/?index=/news/](https://www.rte.ie/feeds/rss/?index=/news/) |
| Irish Independent | [https://www.independent.ie/rss/](https://www.independent.ie/rss/) |
| TheJournal.ie | [https://www.thejournal.ie/feed/](https://www.thejournal.ie/feed/) |
| Silicon Republic | [https://www.siliconrepublic.com/feed/](https://www.siliconrepublic.com/feed/) |
| The42 | [https://www.the42.ie/feed/](https://www.the42.ie/feed/) |
| Extra.ie | [https://extra.ie/feed](https://extra.ie/feed) |
| JOE.ie | [https://www.joe.ie/feed](https://www.joe.ie/feed) |
| The Irish Sun | [https://www.thesun.ie/feed/](https://www.thesun.ie/feed/) |

<a id="country-se"></a>
### Sweden

| Site / Publisher | RSS feed URL |
|---|---|
| Dagens Nyheter | [https://www.dn.se/rss/](https://www.dn.se/rss/) |
| Svenska Dagbladet | [https://www.svd.se/feed/articles.rss](https://www.svd.se/feed/articles.rss) |
| SVT Nyheter | [https://www.svt.se/rss.xml](https://www.svt.se/rss.xml) |
| Dagens industri | [https://www.di.se/rss](https://www.di.se/rss) |
| The Local Sweden | [https://feeds.thelocal.com:443/rss/se](https://feeds.thelocal.com:443/rss/se) |
| Sydsvenskan | [https://www.sydsvenskan.se/rss](https://www.sydsvenskan.se/rss) |
| Göteborgs-Posten | [https://www.gp.se/rss](https://www.gp.se/rss) |
| Computer Sweden | [https://computersweden.se/feed/](https://computersweden.se/feed/) |
| Dagens Arena | [https://www.dagensarena.se/feed/](https://www.dagensarena.se/feed/) |

<a id="country-no"></a>
### Norway

| Site / Publisher | RSS feed URL |
|---|---|
| NRK | [https://www.nrk.no/toppsaker.rss](https://www.nrk.no/toppsaker.rss) |
| Aftenposten | [https://www.aftenposten.no/rss](https://www.aftenposten.no/rss) |
| VG | [https://www.vg.no/rss/feed](https://www.vg.no/rss/feed) |
| E24 | [https://e24.no/rss](https://e24.no/rss) |
| Bergens Tidende | [https://www.bt.no/rss](https://www.bt.no/rss) |
| Adresseavisen | [https://www.adressa.no/rss](https://www.adressa.no/rss) |
| Stavanger Aftenblad | [https://www.aftenbladet.no/rss](https://www.aftenbladet.no/rss) |
| The Local Norway | [https://feeds.thelocal.com:443/rss/no](https://feeds.thelocal.com:443/rss/no) |
| Klassekampen | [https://klassekampen.no/api/newsfeed/rss](https://klassekampen.no/api/newsfeed/rss) |

<a id="country-dk"></a>
### Denmark

| Site / Publisher | RSS feed URL |
|---|---|
| DR Nyheder | [https://www.dr.dk/nyheder/service/feeds/allenyheder](https://www.dr.dk/nyheder/service/feeds/allenyheder) |
| Børsen | [https://borsen.dk/rss](https://borsen.dk/rss) |
| Ingeniøren | [https://ing.dk/rss](https://ing.dk/rss) |
| Version2 | [https://www.version2.dk/rss](https://www.version2.dk/rss) |
| Avisen Danmark | [https://www.avisen.dk/rss.aspx](https://www.avisen.dk/rss.aspx) |
| Jyllands-Posten | [https://newsletter-proxy.aws.jyllands-posten.dk/v1/top-stories/jyllands-posten.dk](https://newsletter-proxy.aws.jyllands-posten.dk/v1/top-stories/jyllands-posten.dk) |
| Altinget | [https://www.altinget.dk/rss](https://www.altinget.dk/rss) |
| The Local Denmark | [https://feeds.thelocal.com:443/rss/dk](https://feeds.thelocal.com:443/rss/dk) |
| DR Sporten | [https://www.dr.dk/nyheder/service/feeds/sporten](https://www.dr.dk/nyheder/service/feeds/sporten) |

<a id="country-ch"></a>
### Switzerland

| Site / Publisher | RSS feed URL |
|---|---|
| SRF News | [https://www.srf.ch/news/bnf/rss/1646](https://www.srf.ch/news/bnf/rss/1646) |
| NZZ | [https://www.nzz.ch/international.rss](https://www.nzz.ch/international.rss) |
| Tages-Anzeiger | [https://partner-feeds.publishing.tamedia.ch/rss/tagesanzeiger/](https://partner-feeds.publishing.tamedia.ch/rss/tagesanzeiger/) |
| Tribune de Genève | [https://partner-feeds.publishing.tamedia.ch/rss/tdg/](https://partner-feeds.publishing.tamedia.ch/rss/tdg/) |
| 24 heures | [https://partner-feeds.publishing.tamedia.ch/rss/24heures/](https://partner-feeds.publishing.tamedia.ch/rss/24heures/) |
| Watson | [https://www.watson.ch/api/2.0/rss/index.xml?tag=Front](https://www.watson.ch/api/2.0/rss/index.xml?tag=Front) |
| Heidi.news | [https://www.heidi.news/articles.rss](https://www.heidi.news/articles.rss) |
| Berner Zeitung | [https://partner-feeds.publishing.tamedia.ch/rss/bernerzeitung/](https://partner-feeds.publishing.tamedia.ch/rss/bernerzeitung/) |
| Bajour | [https://bajour.ch/api/rss-feed](https://bajour.ch/api/rss-feed) |

<a id="country-pl"></a>
### Poland

| Site / Publisher | RSS feed URL |
|---|---|
| Wirtualna Polska | [https://wiadomosci.wp.pl/rss.xml](https://wiadomosci.wp.pl/rss.xml) |
| Polsat News | [https://www.polsatnews.pl/rss/](https://www.polsatnews.pl/rss/) |
| Spider's Web | [https://spidersweb.pl/api/post/feed/feed-gn](https://spidersweb.pl/api/post/feed/feed-gn) |
| Money.pl | [https://www.money.pl/rss/](https://www.money.pl/rss/) |
| Notes from Poland | [https://notesfrompoland.com/feed/](https://notesfrompoland.com/feed/) |
| TVN24 | [https://tvn24.pl/najnowsze.xml](https://tvn24.pl/najnowsze.xml) |
| Interia Wydarzenia | [https://wydarzenia.interia.pl/feed](https://wydarzenia.interia.pl/feed) |
| Newsweek Polska | [https://www.newsweek.pl/.feed](https://www.newsweek.pl/.feed) |
| RMF 24 | [https://www.rmf24.pl/feed](https://www.rmf24.pl/feed) |

<a id="country-id"></a>
### Indonesia

| Site / Publisher | RSS feed URL |
|---|---|
| CNN Indonesia | [https://www.cnnindonesia.com/rss](https://www.cnnindonesia.com/rss) |
| Republika Online | [https://www.republika.co.id/rss](https://www.republika.co.id/rss) |
| Tribunnews | [https://www.tribunnews.com/rss](https://www.tribunnews.com/rss) |
| CNBC Indonesia | [https://www.cnbcindonesia.com/rss](https://www.cnbcindonesia.com/rss) |
| Tech in Asia | [https://www.techinasia.com/feed](https://www.techinasia.com/feed) |
| Okezone | [https://www.okezone.com/rss](https://www.okezone.com/rss) |
| DailySocial.id | [https://dailysocial.id/feed](https://dailysocial.id/feed) |
| Sindonews | [https://www.sindonews.com/feed](https://www.sindonews.com/feed) |
| Katadata | [https://katadata.co.id/rss](https://katadata.co.id/rss) |

<a id="country-ng"></a>
### Nigeria

| Site / Publisher | RSS feed URL |
|---|---|
| Punch | [https://rss.punchng.com/v1/category/latest_news](https://rss.punchng.com/v1/category/latest_news) |
| Vanguard | [https://www.vanguardngr.com/feed/](https://www.vanguardngr.com/feed/) |
| Premium Times | [https://www.premiumtimesng.com/feed](https://www.premiumtimesng.com/feed) |
| Channels Television | [https://www.channelstv.com/feed/](https://www.channelstv.com/feed/) |
| Nairametrics | [https://nairametrics.com/feed/](https://nairametrics.com/feed/) |
| Daily Post | [https://dailypost.ng/feed/](https://dailypost.ng/feed/) |
| ThisDay | [https://www.thisdaylive.com/feed/](https://www.thisdaylive.com/feed/) |
| Nigerian Tribune | [https://tribuneonlineng.com/feed/](https://tribuneonlineng.com/feed/) |
| BusinessDay | [https://businessday.ng/feed/](https://businessday.ng/feed/) |

<a id="country-za"></a>
### South Africa

| Site / Publisher | RSS feed URL |
|---|---|
| IOL | [https://iol.co.za/rss/](https://iol.co.za/rss/) |
| The South African | [https://www.thesouthafrican.com/feed/](https://www.thesouthafrican.com/feed/) |
| Moneyweb | [https://www.moneyweb.co.za/feed/](https://www.moneyweb.co.za/feed/) |
| TechCentral | [https://techcentral.co.za/feed/](https://techcentral.co.za/feed/) |
| HeraldLIVE | [https://theherald.co.za/rss/](https://theherald.co.za/rss/) |
| Mail & Guardian | [https://mg.co.za/rss/](https://mg.co.za/rss/) |
| TimesLIVE | [https://www.timeslive.co.za/arc/outboundfeeds/rss/](https://www.timeslive.co.za/arc/outboundfeeds/rss/) |
| SowetanLIVE | [https://www.sowetan.co.za/arc/outboundfeeds/rss/](https://www.sowetan.co.za/arc/outboundfeeds/rss/) |
| Business Day | [https://www.businessday.co.za/arc/outboundfeeds/rss/](https://www.businessday.co.za/arc/outboundfeeds/rss/) |

<a id="csv"></a>
## CSV and bulk usage

[`feeds.csv`](feeds.csv) contains the same 270 records as the README tables, one row per feed. The columns are `country`, `site`, and `rss_url`; URLs are the canonical addresses returned after redirects during verification. The first two data rows are:

```csv
country,site,rss_url
Türkiye,BBC Türkçe,https://feeds.bbci.co.uk/turkce/rss.xml
United States,The New York Times,https://rss.nytimes.com/services/xml/rss/nyt/HomePage.xml
```

<a id="verify-yourself"></a>
## Verify the feeds yourself

From the repository root, using only the Python standard library (Python 3.9+), you can verify every URL without installing extra packages:

```bash
python3 scripts/verify_feeds.py feeds.csv
```

The script requests each URL concurrently and requires HTTP 200, a valid RSS/Atom/RDF root, and at least one content item. It exits with code 1 if any feed fails. For a detailed list:

```bash
python3 scripts/verify_feeds.py feeds.csv --verbose
```

To scan a fresh candidate list with the same rules before adding feeds to `feeds.csv`:

```bash
python3 scripts/validate.py candidates.txt results.jsonl
```

Candidate lines use the `CC | Country | Site name | URL` format described in the script header; results are written as JSON Lines.

<a id="contributing"></a>
## Contributing

- Open an issue or pull request with the feed URL, the publisher name, and the country.
- A feed is accepted only if it passes the same rules as `python3 scripts/verify_feeds.py feeds.csv`: public HTTP(S), no authentication, HTTP 200, a valid non-empty RSS/Atom/RDF document under 8 MB.
- Do not add aggregator query URLs (for example Google News search feeds), tracking parameters such as `utm_*`, or duplicate URLs.
- Keep [`feeds.csv`](feeds.csv) and the README country tables in the same order and with the same content, and update the verification date after re-running the verifier.
- Keep each pull request focused on one topic. Feed content and trademarks belong to their publishers.

<a id="scope"></a>
## Scope and limitations

- Only public HTTP(S) feeds that require no authentication are listed.
- Candidates were collected from publishers' homepages, official RSS indexes, and direct feed URLs; aggregator query URLs such as Google News searches were not used. Feeds hosted on a different domain (for example FeedBurner, FeedPress, or partner-feeds) are official publisher-redirected addresses.
- HTTP 403/404 responses, HTML pages, empty or broken XML bodies, and documents without content items were rejected. For example, Arab News (HTTP 403) and The Kyiv Independent (HTTP 404) were among the candidates rejected during earlier scanning, and Al Arabiya (HTTP 403 on re-check) was excluded from the final expansion selection. No unverified feed was added to the tables.
- No selection was made based on the language, political line, or access model of the feed content; the goal is to collect working feeds from different countries in one place.
- No license has been chosen for this repository. Feed contents and brand names belong to their respective publishers.
