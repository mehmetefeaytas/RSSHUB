# RSSHUB

**Verified RSS feeds by country — a curated RSS and Atom feed directory organized by country and editorial category.** 270 public news, blog, and technology feeds from 30 countries, each fetched over HTTP and parsed as a non-empty RSS, Atom, or RDF feed before inclusion.

RSSHUB is an open directory of RSS feeds and Atom feeds for news readers, researchers, and developers. Browse the verified country feeds and categories below, import [`feeds.csv`](feeds.csv) into your own tools, or run the bundled verification script to re-check every URL.

<a id="overview"></a>
## Overview

| | |
|---|---|
| Countries | **30** |
| Verified feeds | **270** |
| Feeds per country | 9 |
| Editorial categories | News/General, Politics, Business/Economy, Technology, Science, Sports, Culture/Entertainment |
| Countries with 3+ categories | **14 of 30** |
| Formats | RSS 2.0, Atom and RDF (RSS 1.0) |
| Last verification | 26 December 2026 |
| Bulk discovery (earlier round) | 809 unique candidate URLs → 397 valid, 412 rejected |
| Expansion scan (this revision) | 125 unique candidate URLs → 71 valid, 54 rejected |
| Final check | 270/270 feeds valid |

This directory is not an app or a hosting service; it links to feeds published by their respective outlets. Every URL in the tables returned HTTP 200 and parsed as a valid RSS, Atom, or RDF document with at least one content item at the time of verification.

<a id="how-to-use"></a>
## How to use

1. **Subscribe directly:** copy any feed URL from the country tables below into your RSS reader.
2. **Filter or import the CSV:** [`feeds.csv`](feeds.csv) contains all 270 feeds with the columns `country`, `site`, `category`, and `rss_url`. Filter it by `country` or `category` in a spreadsheet, or convert the rows to OPML and import that file into your reader (most RSS/Atom clients, including Feedly, Inoreader, NewsBlur, NetNewsWire, Thunderbird, and FreshRSS, support OPML import).
3. **Re-check the list:** publishers occasionally change or retire feed URLs; run the verifier in [Verify the feeds yourself](#verify-yourself) to check the current status.

Example rows from [`feeds.csv`](feeds.csv):

```csv
country,site,category,rss_url
Türkiye,BBC Türkçe,News/General,https://feeds.bbci.co.uk/turkce/rss.xml
United States,TechCrunch,Technology,https://techcrunch.com/feed/
```

<a id="categories"></a>
## Editorial categories

Every feed has one category in [`feeds.csv`](feeds.csv) and in the country tables. Categories describe the publisher's section or editorial focus at verification time: general front pages and top-story feeds are `News/General` even when individual stories cover sport or culture, while dedicated sections and specialist outlets get their matching category. No category was assigned without checking the feed's section, description, or items.

| Category | Feeds | Countries with at least one feed |
|---|---:|---:|
| News/General | 207 | 30 |
| Politics | 6 | 6 |
| Business/Economy | 30 | 21 |
| Technology | 17 | 13 |
| Science | 0 | 0 |
| Sports | 3 | 3 |
| Culture/Entertainment | 7 | 3 |

**Total:** 270 feeds across 30 countries; 14 countries have feeds in at least 3 categories. `Science` currently has 0 dedicated feeds in the 270-feed set, so none was invented. Some countries still have only one or two categories because their existing 9 feeds are general news plus technology or business outlets; see the category distribution under each country heading.

## Table of contents

- [Overview](#overview)
- [How to use](#how-to-use)
- [Editorial categories](#categories)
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

Categories are editorial labels and do not change feed verification: `scripts/verify_feeds.py feeds.csv` only reads `rss_url` (plus `country` and `site` for labels), and `scripts/validate.py` does not read `feeds.csv` at all.

> Verification is a snapshot. Publishers can change or shut down feed URLs; use the script below to check them again.

<a id="countries"></a>
## Country tables

30 countries, 9 feeds each (270 total). The tables match [`feeds.csv`](feeds.csv) in the same order and with the same content, including the `category` column. Site names are kept in their original language where appropriate. Each country heading is followed by its category distribution.

<a id="country-tr"></a>
### Türkiye

**Categories (2):** News/General (8), Technology (1)

| Site / Publisher | Category | RSS feed URL |
|---|---|---|
| BBC Türkçe | News/General | [https://feeds.bbci.co.uk/turkce/rss.xml](https://feeds.bbci.co.uk/turkce/rss.xml) |
| Cumhuriyet | News/General | [https://www.cumhuriyet.com.tr/rss](https://www.cumhuriyet.com.tr/rss) |
| DW Türkçe | News/General | [https://rss.dw.com/rdf/rss-tur-all](https://rss.dw.com/rdf/rss-tur-all) |
| Hürriyet | News/General | [https://www.hurriyet.com.tr/rss/anasayfa](https://www.hurriyet.com.tr/rss/anasayfa) |
| Webrazzi | Technology | [https://webrazzi.com/feed](https://webrazzi.com/feed) |
| Euronews Türkçe | News/General | [https://tr.euronews.com/rss](https://tr.euronews.com/rss) |
| Sözcü | News/General | [https://www.sozcu.com.tr/feeds-rss-category-sozcu](https://www.sozcu.com.tr/feeds-rss-category-sozcu) |
| NTV | News/General | [https://www.ntv.com.tr/turkiye.rss](https://www.ntv.com.tr/turkiye.rss) |
| Anadolu Ajansı | News/General | [https://www.aa.com.tr/tr/rss/default?cat=guncel](https://www.aa.com.tr/tr/rss/default?cat=guncel) |

<a id="country-us"></a>
### United States

**Categories (2):** News/General (6), Technology (3)

| Site / Publisher | Category | RSS feed URL |
|---|---|---|
| The New York Times | News/General | [https://rss.nytimes.com/services/xml/rss/nyt/HomePage.xml](https://rss.nytimes.com/services/xml/rss/nyt/HomePage.xml) |
| CNN | News/General | [http://rss.cnn.com/rss/edition.rss](http://rss.cnn.com/rss/edition.rss) |
| NPR | News/General | [https://feeds.npr.org/1001/rss.xml](https://feeds.npr.org/1001/rss.xml) |
| The Washington Post World | News/General | [https://feeds.washingtonpost.com/rss/world](https://feeds.washingtonpost.com/rss/world) |
| TechCrunch | Technology | [https://techcrunch.com/feed/](https://techcrunch.com/feed/) |
| The Verge | Technology | [https://www.theverge.com/rss/index.xml](https://www.theverge.com/rss/index.xml) |
| Wired | Technology | [https://www.wired.com/feed/rss](https://www.wired.com/feed/rss) |
| NBC News | News/General | [https://feeds.nbcnews.com/nbcnews/public/news](https://feeds.nbcnews.com/nbcnews/public/news) |
| Fox News | News/General | [https://moxie.foxnews.com/google-publisher/latest.xml](https://moxie.foxnews.com/google-publisher/latest.xml) |

<a id="country-gb"></a>
### United Kingdom

**Categories (2):** News/General (7), Business/Economy (2)

| Site / Publisher | Category | RSS feed URL |
|---|---|---|
| BBC News | News/General | [https://feeds.bbci.co.uk/news/rss.xml](https://feeds.bbci.co.uk/news/rss.xml) |
| The Guardian World | News/General | [https://www.theguardian.com/world/rss](https://www.theguardian.com/world/rss) |
| Sky News | News/General | [https://feeds.skynews.com/feeds/rss/home.xml](https://feeds.skynews.com/feeds/rss/home.xml) |
| Financial Times | Business/Economy | [https://www.ft.com/rss/home/international](https://www.ft.com/rss/home/international) |
| The Economist | Business/Economy | [https://www.economist.com/finance-and-economics/rss.xml](https://www.economist.com/finance-and-economics/rss.xml) |
| Daily Mail | News/General | [https://www.dailymail.com/articles.rss](https://www.dailymail.com/articles.rss) |
| Metro | News/General | [https://metro.co.uk/feed/](https://metro.co.uk/feed/) |
| Evening Standard | News/General | [https://www.standard.co.uk/rss](https://www.standard.co.uk/rss) |
| The Sun | News/General | [https://www.thesun.co.uk/feed/](https://www.thesun.co.uk/feed/) |

<a id="country-de"></a>
### Germany

**Categories (3):** News/General (7), Business/Economy (1), Technology (1)

| Site / Publisher | Category | RSS feed URL |
|---|---|---|
| Tagesschau | News/General | [https://www.tagesschau.de/index~rss2.xml](https://www.tagesschau.de/index~rss2.xml) |
| Der Spiegel | News/General | [https://www.spiegel.de/schlagzeilen/index.rss](https://www.spiegel.de/schlagzeilen/index.rss) |
| ZDF heute | News/General | [https://www.zdfheute.de/rss/zdf/nachrichten](https://www.zdfheute.de/rss/zdf/nachrichten) |
| Die Zeit | News/General | [https://newsfeed.zeit.de/index](https://newsfeed.zeit.de/index) |
| heise online | Technology | [https://www.heise.de/rss/heise-atom.xml](https://www.heise.de/rss/heise-atom.xml) |
| Süddeutsche Zeitung | News/General | [https://rss.sueddeutsche.de/rss/Topthemen](https://rss.sueddeutsche.de/rss/Topthemen) |
| n-tv | News/General | [https://www.n-tv.de/rss](https://www.n-tv.de/rss) |
| Stern | News/General | [https://www.stern.de/feed/standard/all/](https://www.stern.de/feed/standard/all/) |
| Handelsblatt | Business/Economy | [https://feeds.cms.handelsblatt.com/schlagzeilen](https://feeds.cms.handelsblatt.com/schlagzeilen) |

<a id="country-fr"></a>
### France

**Categories (1):** News/General (9)

| Site / Publisher | Category | RSS feed URL |
|---|---|---|
| Le Monde | News/General | [https://www.lemonde.fr/rss/une.xml](https://www.lemonde.fr/rss/une.xml) |
| Le Figaro | News/General | [https://www.lefigaro.fr/rss/figaro_actualites.xml](https://www.lefigaro.fr/rss/figaro_actualites.xml) |
| France 24 | News/General | [https://www.france24.com/fr/rss](https://www.france24.com/fr/rss) |
| RFI | News/General | [https://www.rfi.fr/fr/rss](https://www.rfi.fr/fr/rss) |
| Franceinfo | News/General | [https://www.franceinfo.fr/titres.rss](https://www.franceinfo.fr/titres.rss) |
| Libération | News/General | [https://www.liberation.fr/arc/outboundfeeds/rss/?outputType=xml](https://www.liberation.fr/arc/outboundfeeds/rss/?outputType=xml) |
| Mediapart | News/General | [https://www.mediapart.fr/articles/feed](https://www.mediapart.fr/articles/feed) |
| L'Express | News/General | [https://www.lexpress.fr/arc/outboundfeeds/rss/alaune.xml](https://www.lexpress.fr/arc/outboundfeeds/rss/alaune.xml) |
| Courrier international | News/General | [https://www.courrierinternational.com/feed/all/rss.xml](https://www.courrierinternational.com/feed/all/rss.xml) |

<a id="country-es"></a>
### Spain

**Categories (4):** News/General (6), Business/Economy (1), Technology (1), Sports (1)

| Site / Publisher | Category | RSS feed URL |
|---|---|---|
| El País | News/General | [https://feeds.elpais.com/mrss-s/pages/ep/site/elpais.com/portada](https://feeds.elpais.com/mrss-s/pages/ep/site/elpais.com/portada) |
| El Mundo | News/General | [https://www.elmundo.es/rss/portada.xml](https://www.elmundo.es/rss/portada.xml) |
| 20minutos | News/General | [https://www.20minutos.es/rss](https://www.20minutos.es/rss) |
| La Vanguardia | News/General | [https://www.lavanguardia.com/rss/home.xml](https://www.lavanguardia.com/rss/home.xml) |
| Xataka | Technology | [https://www.xataka.com/feedburner.xml](https://www.xataka.com/feedburner.xml) |
| ElDiario.es | News/General | [https://www.eldiario.es/rss/](https://www.eldiario.es/rss/) |
| El Español | News/General | [https://www.elespanol.com/rss/](https://www.elespanol.com/rss/) |
| Marca | Sports | [https://www.marca.com/rss/portada.xml](https://www.marca.com/rss/portada.xml) |
| Cinco Días | Business/Economy | [https://feeds.elpais.com/mrss-s/pages/ep/site/cincodias.elpais.com/portada](https://feeds.elpais.com/mrss-s/pages/ep/site/cincodias.elpais.com/portada) |

<a id="country-it"></a>
### Italy

**Categories (3):** News/General (7), Business/Economy (1), Technology (1)

| Site / Publisher | Category | RSS feed URL |
|---|---|---|
| ANSA | News/General | [https://www.ansa.it/sito/ansait_rss.xml](https://www.ansa.it/sito/ansait_rss.xml) |
| la Repubblica | News/General | [https://www.repubblica.it/rss/homepage/rss2.0.xml](https://www.repubblica.it/rss/homepage/rss2.0.xml) |
| Corriere della Sera | News/General | [https://www.corriere.it/rss/homepage.xml](https://www.corriere.it/rss/homepage.xml) |
| Il Sole 24 Ore | Business/Economy | [https://www.ilsole24ore.com/rss/italia.xml](https://www.ilsole24ore.com/rss/italia.xml) |
| Wired Italia | Technology | [https://www.wired.it/feed/rss](https://www.wired.it/feed/rss) |
| Il Fatto Quotidiano | News/General | [https://www.ilfattoquotidiano.it/feed/](https://www.ilfattoquotidiano.it/feed/) |
| Rai News | News/General | [https://www.rainews.it/rss/tutti](https://www.rainews.it/rss/tutti) |
| Il Messaggero | News/General | [https://www.ilmessaggero.it/rss/home.xml](https://www.ilmessaggero.it/rss/home.xml) |
| Adnkronos | News/General | [https://www.adnkronos.com/RSS_PrimaPagina.xml](https://www.adnkronos.com/RSS_PrimaPagina.xml) |

<a id="country-nl"></a>
### Netherlands

**Categories (1):** News/General (9)

| Site / Publisher | Category | RSS feed URL |
|---|---|---|
| NOS Nieuws | News/General | [https://feeds.nos.nl/nosnieuwsalgemeen](https://feeds.nos.nl/nosnieuwsalgemeen) |
| NRC | News/General | [https://www.nrc.nl/rss/](https://www.nrc.nl/rss/) |
| De Telegraaf | News/General | [https://www.telegraaf.nl/rss/](https://www.telegraaf.nl/rss/) |
| NU.nl | News/General | [https://www.nu.nl/rss/Algemeen](https://www.nu.nl/rss/Algemeen) |
| RTL Nieuws | News/General | [https://www.rtl.nl/rss.xml](https://www.rtl.nl/rss.xml) |
| Algemeen Dagblad | News/General | [https://www.ad.nl/home/rss.xml](https://www.ad.nl/home/rss.xml) |
| Het Parool | News/General | [https://www.parool.nl/rss.xml](https://www.parool.nl/rss.xml) |
| Trouw | News/General | [https://www.trouw.nl/rss.xml](https://www.trouw.nl/rss.xml) |
| DutchNews.nl | News/General | [https://www.dutchnews.nl/feed/](https://www.dutchnews.nl/feed/) |

<a id="country-ru"></a>
### Russia

**Categories (2):** News/General (7), Business/Economy (2)

| Site / Publisher | Category | RSS feed URL |
|---|---|---|
| Meduza (English) | News/General | [https://meduza.io/rss/en/all](https://meduza.io/rss/en/all) |
| BBC Russian | News/General | [https://feeds.bbci.co.uk/russian/rss.xml](https://feeds.bbci.co.uk/russian/rss.xml) |
| The Moscow Times | News/General | [https://www.themoscowtimes.com/rss/news](https://www.themoscowtimes.com/rss/news) |
| Novaya Gazeta Europe | News/General | [https://novayagazeta.eu/feed/rss](https://novayagazeta.eu/feed/rss) |
| Kommersant | Business/Economy | [https://www.kommersant.ru/rss/news.xml](https://www.kommersant.ru/rss/news.xml) |
| Meduza (RU) | News/General | [https://meduza.io/rss/all](https://meduza.io/rss/all) |
| RBC | Business/Economy | [https://rssexport.rbc.ru/rbcnews/news/30/full.rss](https://rssexport.rbc.ru/rbcnews/news/30/full.rss) |
| TASS | News/General | [https://tass.com/rss/v2.xml](https://tass.com/rss/v2.xml) |
| Lenta.ru | News/General | [https://lenta.ru/rss/news](https://lenta.ru/rss/news) |

<a id="country-ua"></a>
### Ukraine

**Categories (1):** News/General (9)

| Site / Publisher | Category | RSS feed URL |
|---|---|---|
| Ukrainska Pravda | News/General | [https://www.pravda.com.ua/rss/](https://www.pravda.com.ua/rss/) |
| Kyiv Post | News/General | [https://www.kyivpost.com/feed](https://www.kyivpost.com/feed) |
| Ukrinform (English) | News/General | [https://www.ukrinform.net/rss/block-lastnews](https://www.ukrinform.net/rss/block-lastnews) |
| Espreso | News/General | [https://espreso.tv/rss](https://espreso.tv/rss) |
| The New Voice of Ukraine | News/General | [https://english.nv.ua/rss/all_english.xml](https://english.nv.ua/rss/all_english.xml) |
| Ukrainska Pravda (EN) | News/General | [https://www.pravda.com.ua/eng/rss/](https://www.pravda.com.ua/eng/rss/) |
| Ukrinform (UA) | News/General | [https://www.ukrinform.ua/rss/block-lastnews](https://www.ukrinform.ua/rss/block-lastnews) |
| TSN | News/General | [https://tsn.ua/rss](https://tsn.ua/rss) |
| ArmyInform | News/General | [https://armyinform.com.ua/feed/](https://armyinform.com.ua/feed/) |

<a id="country-jp"></a>
### Japan

**Categories (3):** News/General (3), Business/Economy (1), Culture/Entertainment (5)

| Site / Publisher | Category | RSS feed URL |
|---|---|---|
| The Japan Times | News/General | [https://www.japantimes.co.jp/feed/](https://www.japantimes.co.jp/feed/) |
| NHK News | News/General | [https://www3.nhk.or.jp/rss/news/cat0.xml](https://www3.nhk.or.jp/rss/news/cat0.xml) |
| The Asahi Shimbun | News/General | [https://www.asahi.com/rss/asahi/newsheadlines.rdf](https://www.asahi.com/rss/asahi/newsheadlines.rdf) |
| Nikkei Asia | Business/Economy | [https://asia.nikkei.com/rss/feed/nar](https://asia.nikkei.com/rss/feed/nar) |
| SoraNews24 | Culture/Entertainment | [https://soranews24.com/feed/](https://soranews24.com/feed/) |
| Nippon.com | Culture/Entertainment | [https://www.nippon.com/list/feed/rss_en](https://www.nippon.com/list/feed/rss_en) |
| Anime News Network | Culture/Entertainment | [https://www.animenewsnetwork.com/all/rss.xml?ann-edition=us](https://www.animenewsnetwork.com/all/rss.xml?ann-edition=us) |
| Tokyo Cheapo | Culture/Entertainment | [https://tokyocheapo.com/feed/](https://tokyocheapo.com/feed/) |
| Unseen Japan | Culture/Entertainment | [https://unseen-japan.com/feed/](https://unseen-japan.com/feed/) |

<a id="country-kr"></a>
### South Korea

**Categories (3):** News/General (7), Politics (1), Business/Economy (1)

| Site / Publisher | Category | RSS feed URL |
|---|---|---|
| Yonhap | News/General | [https://en.yna.co.kr/RSS/news.xml](https://en.yna.co.kr/RSS/news.xml) |
| The Korea Times | News/General | [https://feed.koreatimes.co.kr/k/allnews.xml](https://feed.koreatimes.co.kr/k/allnews.xml) |
| Chosun Ilbo | News/General | [https://www.chosun.com/arc/outboundfeeds/rss/?outputType=xml](https://www.chosun.com/arc/outboundfeeds/rss/?outputType=xml) |
| The Hankyoreh | News/General | [https://www.hani.co.kr/rss](https://www.hani.co.kr/rss) |
| KBS World | News/General | [https://world.kbs.co.kr/rss/rss_news.htm?lang=e](https://world.kbs.co.kr/rss/rss_news.htm?lang=e) |
| Korea Herald | News/General | [https://www.koreaherald.com/rss/newsAll](https://www.koreaherald.com/rss/newsAll) |
| Donga Ilbo | News/General | [https://rss.donga.com/national.xml](https://rss.donga.com/national.xml) |
| Maeil Business Newspaper | Business/Economy | [https://www.mk.co.kr/rss/30000001/](https://www.mk.co.kr/rss/30000001/) |
| SBS News | Politics | [https://news.sbs.co.kr/news/SectionRssFeed.do?sectionId=01](https://news.sbs.co.kr/news/SectionRssFeed.do?sectionId=01) |

<a id="country-cn"></a>
### China

**Categories (4):** News/General (6), Politics (1), Technology (1), Culture/Entertainment (1)

| Site / Publisher | Category | RSS feed URL |
|---|---|---|
| ECNS | News/General | [https://www.ecns.cn/rss/rss.xml](https://www.ecns.cn/rss/rss.xml) |
| CGTN | News/General | [https://www.cgtn.com/subscribe/rss/section/china.xml](https://www.cgtn.com/subscribe/rss/section/china.xml) |
| South China Morning Post | News/General | [https://www.scmp.com/rss/91/feed/](https://www.scmp.com/rss/91/feed/) |
| Sixth Tone | Culture/Entertainment | [https://api.sixthtone.com/cont/output/rssApi](https://api.sixthtone.com/cont/output/rssApi) |
| Pandaily | Technology | [https://pandaily.com/feed/](https://pandaily.com/feed/) |
| Global Times | News/General | [https://www.globaltimes.cn/rss/outbrain.xml](https://www.globaltimes.cn/rss/outbrain.xml) |
| CGTN World | News/General | [https://www.cgtn.com/subscribe/rss/section/world.xml](https://www.cgtn.com/subscribe/rss/section/world.xml) |
| China Digital Times | Politics | [https://chinadigitaltimes.net/feed/](https://chinadigitaltimes.net/feed/) |
| People's Daily Online | News/General | [http://en.people.cn/rss/90777.xml](http://en.people.cn/rss/90777.xml) |

<a id="country-in"></a>
### India

**Categories (2):** News/General (7), Business/Economy (2)

| Site / Publisher | Category | RSS feed URL |
|---|---|---|
| The Times of India | News/General | [https://timesofindia.indiatimes.com/rssfeedstopstories.cms](https://timesofindia.indiatimes.com/rssfeedstopstories.cms) |
| The Hindu | News/General | [https://www.thehindu.com/news/national/feeder/default.rss](https://www.thehindu.com/news/national/feeder/default.rss) |
| Hindustan Times | News/General | [https://www.hindustantimes.com/feeds/rss/india-news/rssfeed.xml](https://www.hindustantimes.com/feeds/rss/india-news/rssfeed.xml) |
| The Indian Express | News/General | [https://indianexpress.com/section/india/feed/](https://indianexpress.com/section/india/feed/) |
| Mint | Business/Economy | [https://www.livemint.com/rss/news](https://www.livemint.com/rss/news) |
| NDTV | News/General | [https://feeds.feedburner.com/ndtvnews-top-stories](https://feeds.feedburner.com/ndtvnews-top-stories) |
| The Economic Times | Business/Economy | [https://economictimes.indiatimes.com/rssfeedstopstories.cms](https://economictimes.indiatimes.com/rssfeedstopstories.cms) |
| India Today | News/General | [https://www.indiatoday.in/rss/home](https://www.indiatoday.in/rss/home) |
| BBC Hindi | News/General | [https://feeds.bbci.co.uk/hindi/rss.xml](https://feeds.bbci.co.uk/hindi/rss.xml) |

<a id="country-br"></a>
### Brazil

**Categories (2):** News/General (7), Business/Economy (2)

| Site / Publisher | Category | RSS feed URL |
|---|---|---|
| G1 | News/General | [https://g1.globo.com/rss/g1/](https://g1.globo.com/rss/g1/) |
| Folha de S.Paulo | News/General | [https://feeds.folha.uol.com.br/emcimadahora/rss091.xml](https://feeds.folha.uol.com.br/emcimadahora/rss091.xml) |
| O Globo | News/General | [https://oglobo.globo.com/rss/oglobo/](https://oglobo.globo.com/rss/oglobo/) |
| Estadão | News/General | [https://www.estadao.com.br/arc/outboundfeeds/rss/?outputType=xml](https://www.estadao.com.br/arc/outboundfeeds/rss/?outputType=xml) |
| CNN Brasil | News/General | [https://admin.cnnbrasil.com.br/feed/](https://admin.cnnbrasil.com.br/feed/) |
| Metrópoles | News/General | [https://www.metropoles.com/feed](https://www.metropoles.com/feed) |
| Exame | Business/Economy | [https://exame.com/feed/](https://exame.com/feed/) |
| InfoMoney | Business/Economy | [https://www.infomoney.com.br/feed/](https://www.infomoney.com.br/feed/) |
| Agência Brasil | News/General | [https://agenciabrasil.ebc.com.br/rss/ultimasnoticias/feed.xml](https://agenciabrasil.ebc.com.br/rss/ultimasnoticias/feed.xml) |

<a id="country-mx"></a>
### Mexico

**Categories (3):** News/General (5), Business/Economy (3), Technology (1)

| Site / Publisher | Category | RSS feed URL |
|---|---|---|
| El Financiero | Business/Economy | [https://www.elfinanciero.com.mx/arc/outboundfeeds/rss/?outputType=xml](https://www.elfinanciero.com.mx/arc/outboundfeeds/rss/?outputType=xml) |
| Expansión | Business/Economy | [https://expansion.mx/rss](https://expansion.mx/rss) |
| La Jornada | News/General | [https://www.jornada.com.mx/rss/edicion.xml?v=1](https://www.jornada.com.mx/rss/edicion.xml?v=1) |
| Reforma | News/General | [https://www.reforma.com/rss/portada.xml](https://www.reforma.com/rss/portada.xml) |
| Xataka México | Technology | [https://www.xataka.com.mx/feedburner.xml](https://www.xataka.com.mx/feedburner.xml) |
| Excélsior | News/General | [https://www.excelsior.com.mx/rss](https://www.excelsior.com.mx/rss) |
| 24 Horas | News/General | [https://24-horas.mx/feed/](https://24-horas.mx/feed/) |
| Alto Nivel | Business/Economy | [https://www.altonivel.com.mx/feed/](https://www.altonivel.com.mx/feed/) |
| Diario de Yucatán | News/General | [https://www.yucatan.com.mx/feed](https://www.yucatan.com.mx/feed) |

<a id="country-ca"></a>
### Canada

**Categories (2):** News/General (8), Business/Economy (1)

| Site / Publisher | Category | RSS feed URL |
|---|---|---|
| CBC Top Stories | News/General | [https://www.cbc.ca/webfeed/rss/rss-topstories](https://www.cbc.ca/webfeed/rss/rss-topstories) |
| The Globe and Mail | News/General | [https://www.theglobeandmail.com/arc/outboundfeeds/rss/?outputType=xml](https://www.theglobeandmail.com/arc/outboundfeeds/rss/?outputType=xml) |
| National Post | News/General | [https://nationalpost.com/feed/](https://nationalpost.com/feed/) |
| La Presse | News/General | [https://www.lapresse.ca/actualites/rss](https://www.lapresse.ca/actualites/rss) |
| Global News | News/General | [https://globalnews.ca/feed/](https://globalnews.ca/feed/) |
| Le Devoir | News/General | [https://www.ledevoir.com/rss/manchettes.xml](https://www.ledevoir.com/rss/manchettes.xml) |
| Financial Post | Business/Economy | [https://financialpost.com/feed/](https://financialpost.com/feed/) |
| Toronto Sun | News/General | [https://torontosun.com/feed/](https://torontosun.com/feed/) |
| The Tyee | News/General | [https://thetyee.ca/rss2.xml](https://thetyee.ca/rss2.xml) |

<a id="country-au"></a>
### Australia

**Categories (2):** News/General (8), Politics (1)

| Site / Publisher | Category | RSS feed URL |
|---|---|---|
| ABC News | News/General | [https://www.abc.net.au/news/feed/51120/rss.xml](https://www.abc.net.au/news/feed/51120/rss.xml) |
| The Sydney Morning Herald | News/General | [https://www.smh.com.au/rss/feed.xml](https://www.smh.com.au/rss/feed.xml) |
| The Guardian Australia | News/General | [https://www.theguardian.com/au/rss](https://www.theguardian.com/au/rss) |
| SBS News | News/General | [https://www.sbs.com.au/news/feed](https://www.sbs.com.au/news/feed) |
| 7News | News/General | [https://7news.com.au/rss](https://7news.com.au/rss) |
| The Age | News/General | [https://www.theage.com.au/rss/feed.xml](https://www.theage.com.au/rss/feed.xml) |
| Brisbane Times | News/General | [https://www.brisbanetimes.com.au/rss/feed.xml](https://www.brisbanetimes.com.au/rss/feed.xml) |
| The Conversation AU | News/General | [https://theconversation.com/au/articles.atom](https://theconversation.com/au/articles.atom) |
| Crikey | Politics | [https://www.crikey.com.au/feed/](https://www.crikey.com.au/feed/) |

<a id="country-sa"></a>
### Saudi Arabia

**Categories (1):** News/General (9)

| Site / Publisher | Category | RSS feed URL |
|---|---|---|
| Saudi Gazette | News/General | [https://saudigazette.com.sa/rssFeed/74](https://saudigazette.com.sa/rssFeed/74) |
| Al Watan | News/General | [https://www.alwatan.com.sa/rss.xml](https://www.alwatan.com.sa/rss.xml) |
| Al Madina | News/General | [https://www.al-madina.com/rssFeed/193](https://www.al-madina.com/rssFeed/193) |
| Asharq Al-Awsat | News/General | [https://english.aawsat.com/feed](https://english.aawsat.com/feed) |
| Sabq | News/General | [https://sabq.org/api/rss/articles](https://sabq.org/api/rss/articles) |
| Al Bilad | News/General | [https://www.albiladpress.com/rss](https://www.albiladpress.com/rss) |
| Al Jazirah | News/General | [https://www.al-jazirah.com/rss/ln.xml](https://www.al-jazirah.com/rss/ln.xml) |
| Ajel | News/General | [https://ajel.sa/rss.xml](https://ajel.sa/rss.xml) |
| Asharq Al-Awsat Arabic | News/General | [https://aawsat.com/feed](https://aawsat.com/feed) |

<a id="country-eg"></a>
### Egypt

**Categories (2):** News/General (8), Business/Economy (1)

| Site / Publisher | Category | RSS feed URL |
|---|---|---|
| Egypt Independent | News/General | [https://www.egyptindependent.com/feed/](https://www.egyptindependent.com/feed/) |
| Daily News Egypt | News/General | [https://dailynewsegypt.com/feed/](https://dailynewsegypt.com/feed/) |
| Mada Masr | News/General | [https://www.madamasr.com/en/feed/](https://www.madamasr.com/en/feed/) |
| Enterprise | Business/Economy | [https://enterpriseam.com/egypt/feed/](https://enterpriseam.com/egypt/feed/) |
| Sada Elbalad English | News/General | [https://see.news/feed](https://see.news/feed) |
| Egyptian Streets | News/General | [https://egyptianstreets.com/feed/](https://egyptianstreets.com/feed/) |
| Cairo 24 | News/General | [https://www.cairo24.com/rss.aspx](https://www.cairo24.com/rss.aspx) |
| Dostor | News/General | [https://www.dostor.org/rss](https://www.dostor.org/rss) |
| Daily News Egypt – Egypt | News/General | [https://dailynewsegypt.com/category/egypt/feed/](https://dailynewsegypt.com/category/egypt/feed/) |

<a id="country-ar"></a>
### Argentina

**Categories (2):** News/General (8), Business/Economy (1)

| Site / Publisher | Category | RSS feed URL |
|---|---|---|
| Clarín | News/General | [https://www.clarin.com/rss/lo-ultimo/](https://www.clarin.com/rss/lo-ultimo/) |
| La Nación | News/General | [https://www.lanacion.com.ar/arc/outboundfeeds/rss/?outputType=xml](https://www.lanacion.com.ar/arc/outboundfeeds/rss/?outputType=xml) |
| Infobae | News/General | [https://www.infobae.com/arc/outboundfeeds/rss/?outputType=xml](https://www.infobae.com/arc/outboundfeeds/rss/?outputType=xml) |
| El Destape | News/General | [https://www.eldestapeweb.com/adjuntos/177/rss/home.xml](https://www.eldestapeweb.com/adjuntos/177/rss/home.xml) |
| TN | News/General | [https://tn.com.ar/arc/outboundfeeds/rss/?outputType=xml](https://tn.com.ar/arc/outboundfeeds/rss/?outputType=xml) |
| Perfil | News/General | [https://www.perfil.com/feed](https://www.perfil.com/feed) |
| El Cronista | Business/Economy | [https://www.cronista.com/arc/outboundfeeds/rss/?outputType=xml](https://www.cronista.com/arc/outboundfeeds/rss/?outputType=xml) |
| Clarín Mundo | News/General | [https://www.clarin.com/rss/mundo/](https://www.clarin.com/rss/mundo/) |
| Infobae América | News/General | [https://www.infobae.com/arc/outboundfeeds/rss/category/america/mundo/](https://www.infobae.com/arc/outboundfeeds/rss/category/america/mundo/) |

<a id="country-ie"></a>
### Ireland

**Categories (5):** News/General (5), Business/Economy (1), Technology (1), Sports (1), Culture/Entertainment (1)

| Site / Publisher | Category | RSS feed URL |
|---|---|---|
| The Irish Times | News/General | [https://www.irishtimes.com/arc/outboundfeeds/rss/?outputType=xml](https://www.irishtimes.com/arc/outboundfeeds/rss/?outputType=xml) |
| RTÉ News | News/General | [https://www.rte.ie/feeds/rss/?index=/news/](https://www.rte.ie/feeds/rss/?index=/news/) |
| Irish Independent | News/General | [https://www.independent.ie/rss/](https://www.independent.ie/rss/) |
| TheJournal.ie | News/General | [https://www.thejournal.ie/feed/](https://www.thejournal.ie/feed/) |
| Silicon Republic | Technology | [https://www.siliconrepublic.com/feed/](https://www.siliconrepublic.com/feed/) |
| The42 | Sports | [https://www.the42.ie/feed/](https://www.the42.ie/feed/) |
| Extra.ie | News/General | [https://extra.ie/feed](https://extra.ie/feed) |
| JOE.ie | Culture/Entertainment | [https://www.joe.ie/feed](https://www.joe.ie/feed) |
| RTÉ Business | Business/Economy | [https://www.rte.ie/feeds/rss/?index=/news/business/](https://www.rte.ie/feeds/rss/?index=/news/business/) |

<a id="country-se"></a>
### Sweden

**Categories (4):** News/General (6), Politics (1), Business/Economy (1), Technology (1)

| Site / Publisher | Category | RSS feed URL |
|---|---|---|
| Dagens Nyheter | News/General | [https://www.dn.se/rss/](https://www.dn.se/rss/) |
| Svenska Dagbladet | News/General | [https://www.svd.se/feed/articles.rss](https://www.svd.se/feed/articles.rss) |
| SVT Nyheter | News/General | [https://www.svt.se/rss.xml](https://www.svt.se/rss.xml) |
| Dagens industri | Business/Economy | [https://www.di.se/rss](https://www.di.se/rss) |
| The Local Sweden | News/General | [https://feeds.thelocal.com:443/rss/se](https://feeds.thelocal.com:443/rss/se) |
| Sydsvenskan | News/General | [https://www.sydsvenskan.se/rss](https://www.sydsvenskan.se/rss) |
| Göteborgs-Posten | News/General | [https://www.gp.se/rss](https://www.gp.se/rss) |
| Computer Sweden | Technology | [https://computersweden.se/feed/](https://computersweden.se/feed/) |
| Dagens Arena | Politics | [https://www.dagensarena.se/feed/](https://www.dagensarena.se/feed/) |

<a id="country-no"></a>
### Norway

**Categories (3):** News/General (7), Politics (1), Business/Economy (1)

| Site / Publisher | Category | RSS feed URL |
|---|---|---|
| NRK | News/General | [https://www.nrk.no/toppsaker.rss](https://www.nrk.no/toppsaker.rss) |
| Aftenposten | News/General | [https://www.aftenposten.no/rss](https://www.aftenposten.no/rss) |
| VG | News/General | [https://www.vg.no/rss/feed](https://www.vg.no/rss/feed) |
| E24 | Business/Economy | [https://e24.no/rss](https://e24.no/rss) |
| Bergens Tidende | News/General | [https://www.bt.no/rss](https://www.bt.no/rss) |
| Adresseavisen | News/General | [https://www.adressa.no/rss](https://www.adressa.no/rss) |
| Stavanger Aftenblad | News/General | [https://www.aftenbladet.no/rss](https://www.aftenbladet.no/rss) |
| The Local Norway | News/General | [https://feeds.thelocal.com:443/rss/no](https://feeds.thelocal.com:443/rss/no) |
| Klassekampen | Politics | [https://klassekampen.no/api/newsfeed/rss](https://klassekampen.no/api/newsfeed/rss) |

<a id="country-dk"></a>
### Denmark

**Categories (5):** News/General (4), Politics (1), Business/Economy (1), Technology (2), Sports (1)

| Site / Publisher | Category | RSS feed URL |
|---|---|---|
| DR Nyheder | News/General | [https://www.dr.dk/nyheder/service/feeds/allenyheder](https://www.dr.dk/nyheder/service/feeds/allenyheder) |
| Børsen | Business/Economy | [https://borsen.dk/rss](https://borsen.dk/rss) |
| Ingeniøren | Technology | [https://ing.dk/rss](https://ing.dk/rss) |
| Version2 | Technology | [https://www.version2.dk/rss](https://www.version2.dk/rss) |
| Avisen Danmark | News/General | [https://www.avisen.dk/rss.aspx](https://www.avisen.dk/rss.aspx) |
| Jyllands-Posten | News/General | [https://newsletter-proxy.aws.jyllands-posten.dk/v1/top-stories/jyllands-posten.dk](https://newsletter-proxy.aws.jyllands-posten.dk/v1/top-stories/jyllands-posten.dk) |
| Altinget | Politics | [https://www.altinget.dk/rss](https://www.altinget.dk/rss) |
| The Local Denmark | News/General | [https://feeds.thelocal.com:443/rss/dk](https://feeds.thelocal.com:443/rss/dk) |
| DR Sporten | Sports | [https://www.dr.dk/nyheder/service/feeds/sporten](https://www.dr.dk/nyheder/service/feeds/sporten) |

<a id="country-ch"></a>
### Switzerland

**Categories (1):** News/General (9)

| Site / Publisher | Category | RSS feed URL |
|---|---|---|
| SRF News | News/General | [https://www.srf.ch/news/bnf/rss/1646](https://www.srf.ch/news/bnf/rss/1646) |
| NZZ | News/General | [https://www.nzz.ch/international.rss](https://www.nzz.ch/international.rss) |
| Tages-Anzeiger | News/General | [https://partner-feeds.publishing.tamedia.ch/rss/tagesanzeiger/](https://partner-feeds.publishing.tamedia.ch/rss/tagesanzeiger/) |
| Tribune de Genève | News/General | [https://partner-feeds.publishing.tamedia.ch/rss/tdg/](https://partner-feeds.publishing.tamedia.ch/rss/tdg/) |
| 24 heures | News/General | [https://partner-feeds.publishing.tamedia.ch/rss/24heures/](https://partner-feeds.publishing.tamedia.ch/rss/24heures/) |
| Watson | News/General | [https://www.watson.ch/api/2.0/rss/index.xml?tag=Front](https://www.watson.ch/api/2.0/rss/index.xml?tag=Front) |
| Heidi.news | News/General | [https://www.heidi.news/articles.rss](https://www.heidi.news/articles.rss) |
| Berner Zeitung | News/General | [https://partner-feeds.publishing.tamedia.ch/rss/bernerzeitung/](https://partner-feeds.publishing.tamedia.ch/rss/bernerzeitung/) |
| Bajour | News/General | [https://bajour.ch/api/rss-feed](https://bajour.ch/api/rss-feed) |

<a id="country-pl"></a>
### Poland

**Categories (3):** News/General (7), Business/Economy (1), Technology (1)

| Site / Publisher | Category | RSS feed URL |
|---|---|---|
| Wirtualna Polska | News/General | [https://wiadomosci.wp.pl/rss.xml](https://wiadomosci.wp.pl/rss.xml) |
| Polsat News | News/General | [https://www.polsatnews.pl/rss/](https://www.polsatnews.pl/rss/) |
| Spider's Web | Technology | [https://spidersweb.pl/api/post/feed/feed-gn](https://spidersweb.pl/api/post/feed/feed-gn) |
| Money.pl | Business/Economy | [https://www.money.pl/rss/](https://www.money.pl/rss/) |
| Notes from Poland | News/General | [https://notesfrompoland.com/feed/](https://notesfrompoland.com/feed/) |
| TVN24 | News/General | [https://tvn24.pl/najnowsze.xml](https://tvn24.pl/najnowsze.xml) |
| Interia Wydarzenia | News/General | [https://wydarzenia.interia.pl/feed](https://wydarzenia.interia.pl/feed) |
| Newsweek Polska | News/General | [https://www.newsweek.pl/.feed](https://www.newsweek.pl/.feed) |
| RMF 24 | News/General | [https://www.rmf24.pl/feed](https://www.rmf24.pl/feed) |

<a id="country-id"></a>
### Indonesia

**Categories (3):** News/General (5), Business/Economy (2), Technology (2)

| Site / Publisher | Category | RSS feed URL |
|---|---|---|
| CNN Indonesia | News/General | [https://www.cnnindonesia.com/rss](https://www.cnnindonesia.com/rss) |
| Republika Online | News/General | [https://www.republika.co.id/rss](https://www.republika.co.id/rss) |
| Tribunnews | News/General | [https://www.tribunnews.com/rss](https://www.tribunnews.com/rss) |
| CNBC Indonesia | Business/Economy | [https://www.cnbcindonesia.com/rss](https://www.cnbcindonesia.com/rss) |
| Tech in Asia | Technology | [https://www.techinasia.com/feed](https://www.techinasia.com/feed) |
| Okezone | News/General | [https://www.okezone.com/rss](https://www.okezone.com/rss) |
| DailySocial.id | Technology | [https://dailysocial.id/feed](https://dailysocial.id/feed) |
| Sindonews | News/General | [https://www.sindonews.com/feed](https://www.sindonews.com/feed) |
| Katadata | Business/Economy | [https://katadata.co.id/rss](https://katadata.co.id/rss) |

<a id="country-ng"></a>
### Nigeria

**Categories (2):** News/General (7), Business/Economy (2)

| Site / Publisher | Category | RSS feed URL |
|---|---|---|
| Punch | News/General | [https://rss.punchng.com/v1/category/latest_news](https://rss.punchng.com/v1/category/latest_news) |
| Vanguard | News/General | [https://www.vanguardngr.com/feed/](https://www.vanguardngr.com/feed/) |
| Premium Times | News/General | [https://www.premiumtimesng.com/feed](https://www.premiumtimesng.com/feed) |
| Channels Television | News/General | [https://www.channelstv.com/feed/](https://www.channelstv.com/feed/) |
| Nairametrics | Business/Economy | [https://nairametrics.com/feed/](https://nairametrics.com/feed/) |
| Daily Post | News/General | [https://dailypost.ng/feed/](https://dailypost.ng/feed/) |
| ThisDay | News/General | [https://www.thisdaylive.com/feed/](https://www.thisdaylive.com/feed/) |
| Nigerian Tribune | News/General | [https://tribuneonlineng.com/feed/](https://tribuneonlineng.com/feed/) |
| BusinessDay | Business/Economy | [https://businessday.ng/feed/](https://businessday.ng/feed/) |

<a id="country-za"></a>
### South Africa

**Categories (3):** News/General (6), Business/Economy (2), Technology (1)

| Site / Publisher | Category | RSS feed URL |
|---|---|---|
| IOL | News/General | [https://iol.co.za/rss/](https://iol.co.za/rss/) |
| The South African | News/General | [https://www.thesouthafrican.com/feed/](https://www.thesouthafrican.com/feed/) |
| Moneyweb | Business/Economy | [https://www.moneyweb.co.za/feed/](https://www.moneyweb.co.za/feed/) |
| TechCentral | Technology | [https://techcentral.co.za/feed/](https://techcentral.co.za/feed/) |
| HeraldLIVE | News/General | [https://theherald.co.za/rss/](https://theherald.co.za/rss/) |
| Mail & Guardian | News/General | [https://mg.co.za/rss/](https://mg.co.za/rss/) |
| TimesLIVE | News/General | [https://www.timeslive.co.za/arc/outboundfeeds/rss/](https://www.timeslive.co.za/arc/outboundfeeds/rss/) |
| SowetanLIVE | News/General | [https://www.sowetan.co.za/arc/outboundfeeds/rss/](https://www.sowetan.co.za/arc/outboundfeeds/rss/) |
| Business Day | Business/Economy | [https://www.businessday.co.za/arc/outboundfeeds/rss/](https://www.businessday.co.za/arc/outboundfeeds/rss/) |

<a id="csv"></a>
## CSV and bulk usage

[`feeds.csv`](feeds.csv) contains the same 270 records as the README tables, one row per feed. The columns are `country`, `site`, `category`, and `rss_url`; URLs are the canonical addresses returned after redirects during verification. The first two data rows are:

```csv
country,site,category,rss_url
Türkiye,BBC Türkçe,News/General,https://feeds.bbci.co.uk/turkce/rss.xml
United States,CNN,News/General,http://rss.cnn.com/rss/edition.rss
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

Candidate lines use the `CC | Country | Site name | URL` format described in the script header; results are written as JSON Lines. `validate.py` checks feed validity only; add the editorial category when you add a verified feed to `feeds.csv`.

<a id="contributing"></a>
## Contributing

- Open an issue or pull request with the feed URL, the publisher name, the country, and its editorial category.
- Use one of these categories: `News/General`, `Politics`, `Business/Economy`, `Technology`, `Science`, `Sports`, `Culture/Entertainment`. Assign the category from the feed's section or actual content, not from guesswork.
- A feed is accepted only if it passes the same rules as `python3 scripts/verify_feeds.py feeds.csv`: public HTTP(S), no authentication, HTTP 200, a valid non-empty RSS/Atom/RDF document under 8 MB.
- Do not add aggregator query URLs (for example Google News search feeds), tracking parameters such as `utm_*`, or duplicate URLs.
- Keep [`feeds.csv`](feeds.csv) and the README country tables in the same order and with the same content, including `category`, and update the verification date after re-running the verifier.
- Keep each pull request focused on one topic. Feed content and trademarks belong to their publishers.

<a id="scope"></a>
## Scope and limitations

- Only public HTTP(S) feeds that require no authentication are listed.
- Candidates were collected from publishers' homepages, official RSS indexes, and direct feed URLs; aggregator query URLs such as Google News searches were not used. Feeds hosted on a different domain (for example FeedBurner, FeedPress, or partner-feeds) are official publisher-redirected addresses.
- HTTP 403/404 responses, HTML pages, empty or broken XML bodies, and documents without content items were rejected. For example, Arab News (HTTP 403) and The Kyiv Independent (HTTP 404) were among the candidates rejected during earlier scanning, and Al Arabiya (HTTP 403 on re-check) was excluded from the final expansion selection. During category re-verification on 26 December 2026, The Irish Sun feed returned a bot-verification HTML page and was replaced with the verified RTÉ Business feed. No unverified feed was left in the tables.
- Categories are editorial snapshots of each feed's section or focus at verification time; a general front page may publish sport, business, or culture stories without changing its `News/General` label. Countries whose current feeds are concentrated in general news therefore have fewer than three categories; no category was fabricated to fill a quota.
- No selection was made based on the language, political line, or access model of the feed content; the goal is to collect working feeds from different countries in one place.
- No license has been chosen for this repository. Feed contents and brand names belong to their respective publishers.
