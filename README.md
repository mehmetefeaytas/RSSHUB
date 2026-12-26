# RSSHUB

**Ülke ülke doğrulanmış RSS akış dizini.** 30 ülkeden, her biri HTTP üzerinden çekilip geçerli RSS/Atom/RDF XML olarak ayrıştırılmış 150 açık akış.

> **English overview:** RSSHUB is a curated directory of public RSS/Atom feeds organised by country. Every URL was fetched and parsed as a non-empty feed before inclusion; machine-readable data lives in [`feeds.csv`](feeds.csv).

<a id="genel-bakis"></a>
## Genel bakış

| | |
|---|---|
| Ülke | **30** |
| Doğrulanmış akış | **150** |
| Ülke başına | 5 akış |
| Kayıt biçimi | RSS 2.0, Atom ve RDF (RSS 1.0) |
| Son doğrulama | 26 Aralık 2026 |
| Toplu tarama | 809 benzersiz aday URL → 397 geçerli, 412 elendi |
| Nihai kontrol | 150/150 akış geçerli |

Bu dizin bir uygulama ya da barındırma servisi değildir; yayıncıların yayımladığı akışlara bağlantı veren bir derlemedir. Tablolarda yalnızca HTTP 200 dönen ve en az bir içerik öğesi bulunan geçerli bir RSS, Atom veya RDF belgesi olarak ayrıştırılabilen adresler yer alır.

## İçindekiler

- [Genel bakış](#genel-bakis)
- [Doğrulama yöntemi](#dogrulama)
- [Ülke tabloları](#ulkeler)
  - [Türkiye](#ulke-tr)
  - [ABD](#ulke-us)
  - [Birleşik Krallık](#ulke-gb)
  - [Almanya](#ulke-de)
  - [Fransa](#ulke-fr)
  - [İspanya](#ulke-es)
  - [İtalya](#ulke-it)
  - [Hollanda](#ulke-nl)
  - [Rusya](#ulke-ru)
  - [Ukrayna](#ulke-ua)
  - [Japonya](#ulke-jp)
  - [Güney Kore](#ulke-kr)
  - [Çin](#ulke-cn)
  - [Hindistan](#ulke-in)
  - [Brezilya](#ulke-br)
  - [Meksika](#ulke-mx)
  - [Kanada](#ulke-ca)
  - [Avustralya](#ulke-au)
  - [Suudi Arabistan](#ulke-sa)
  - [Mısır](#ulke-eg)
  - [Arjantin](#ulke-ar)
  - [İrlanda](#ulke-ie)
  - [İsveç](#ulke-se)
  - [Norveç](#ulke-no)
  - [Danimarka](#ulke-dk)
  - [İsviçre](#ulke-ch)
  - [Polonya](#ulke-pl)
  - [Endonezya](#ulke-id)
  - [Nijerya](#ulke-ng)
  - [Güney Afrika](#ulke-za)
- [CSV ve toplu kullanım](#csv)
- [Akışları kendin doğrula](#dogrulama-komutu)
- [Kapsam ve sınırlar](#kapsam)

<a id="dogrulama"></a>
## Doğrulama yöntemi

Her adres tabloya girmeden önce şu katı kuralla kontrol edildi:

1. Aday URL, tarayıcı User-Agent'ı, yönlendirme takibi ve gzip desteğiyle HTTP GET ile istendi.
2. Yanıtın HTTP 200 dönmesi, gövdenin 8 MB altında olması ve XML olarak ayrıştırılabilmesi şartı arandı.
3. Kök öğenin `rss`, `feed` (Atom) veya `rdf` (RSS 1.0) olması ve belgenin en az bir `item`/`entry` içermesi zorunlu tutuldu.
4. HTML hata sayfaları, boş gövdeler, 4xx/5xx yanıtları, SSL hataları ve içerik öğesi olmayan belgeler elendi.
5. Seçilen 150 akış, yayından hemen önce aynı kuralla yeniden tarandı; tamamı geçti (`150/150`).

**Tarama sayıları (26 Aralık 2026):** 809 benzersiz aday URL denendi; 397 tanesi geçerli bulundu, 412 tanesi elendi. Aynı URL birden fazla kez aday gösterildiyse benzersiz sayıya bir kez dahil edildi. Ülke başına 5 akış seçildi ve son kontrol 150/150 geçti.

> Doğrulama anlık bir kontroldür. Yayıncılar akış adresini değiştirebilir veya kapatabilir; bu durumda aşağıdaki betikle yeniden kontrol edin.

<a id="ulkeler"></a>
## Ülke tabloları

30 ülke, her ülkede 5 akış. Tablolar [`feeds.csv`](feeds.csv) ile aynı sırada ve aynı içeriktedir.

<a id="ulke-tr"></a>
### Türkiye

| Site / Yayın | RSS bağlantısı |
|---|---|
| BBC Türkçe | [https://feeds.bbci.co.uk/turkce/rss.xml](https://feeds.bbci.co.uk/turkce/rss.xml) |
| Cumhuriyet | [https://www.cumhuriyet.com.tr/rss](https://www.cumhuriyet.com.tr/rss) |
| DW Türkçe | [https://rss.dw.com/rdf/rss-tur-all](https://rss.dw.com/rdf/rss-tur-all) |
| Hürriyet | [https://www.hurriyet.com.tr/rss/anasayfa](https://www.hurriyet.com.tr/rss/anasayfa) |
| Webrazzi | [https://webrazzi.com/feed](https://webrazzi.com/feed) |

<a id="ulke-us"></a>
### ABD

| Site / Yayın | RSS bağlantısı |
|---|---|
| The New York Times | [https://rss.nytimes.com/services/xml/rss/nyt/HomePage.xml](https://rss.nytimes.com/services/xml/rss/nyt/HomePage.xml) |
| CNN | [http://rss.cnn.com/rss/edition.rss](http://rss.cnn.com/rss/edition.rss) |
| NPR | [https://feeds.npr.org/1001/rss.xml](https://feeds.npr.org/1001/rss.xml) |
| The Washington Post World | [https://feeds.washingtonpost.com/rss/world](https://feeds.washingtonpost.com/rss/world) |
| TechCrunch | [https://techcrunch.com/feed/](https://techcrunch.com/feed/) |

<a id="ulke-gb"></a>
### Birleşik Krallık

| Site / Yayın | RSS bağlantısı |
|---|---|
| BBC News | [https://feeds.bbci.co.uk/news/rss.xml](https://feeds.bbci.co.uk/news/rss.xml) |
| The Guardian World | [https://www.theguardian.com/world/rss](https://www.theguardian.com/world/rss) |
| Sky News | [https://feeds.skynews.com/feeds/rss/home.xml](https://feeds.skynews.com/feeds/rss/home.xml) |
| Financial Times | [https://www.ft.com/rss/home/international](https://www.ft.com/rss/home/international) |
| The Economist | [https://www.economist.com/finance-and-economics/rss.xml](https://www.economist.com/finance-and-economics/rss.xml) |

<a id="ulke-de"></a>
### Almanya

| Site / Yayın | RSS bağlantısı |
|---|---|
| Tagesschau | [https://www.tagesschau.de/index~rss2.xml](https://www.tagesschau.de/index~rss2.xml) |
| Der Spiegel | [https://www.spiegel.de/schlagzeilen/index.rss](https://www.spiegel.de/schlagzeilen/index.rss) |
| ZDF heute | [https://www.zdfheute.de/rss/zdf/nachrichten](https://www.zdfheute.de/rss/zdf/nachrichten) |
| Die Zeit | [https://newsfeed.zeit.de/index](https://newsfeed.zeit.de/index) |
| heise online | [https://www.heise.de/rss/heise-atom.xml](https://www.heise.de/rss/heise-atom.xml) |

<a id="ulke-fr"></a>
### Fransa

| Site / Yayın | RSS bağlantısı |
|---|---|
| Le Monde | [https://www.lemonde.fr/rss/une.xml](https://www.lemonde.fr/rss/une.xml) |
| Le Figaro | [https://www.lefigaro.fr/rss/figaro_actualites.xml](https://www.lefigaro.fr/rss/figaro_actualites.xml) |
| France 24 | [https://www.france24.com/fr/rss](https://www.france24.com/fr/rss) |
| RFI | [https://www.rfi.fr/fr/rss](https://www.rfi.fr/fr/rss) |
| Franceinfo | [https://www.franceinfo.fr/titres.rss](https://www.franceinfo.fr/titres.rss) |

<a id="ulke-es"></a>
### İspanya

| Site / Yayın | RSS bağlantısı |
|---|---|
| El País | [https://feeds.elpais.com/mrss-s/pages/ep/site/elpais.com/portada](https://feeds.elpais.com/mrss-s/pages/ep/site/elpais.com/portada) |
| El Mundo | [https://www.elmundo.es/rss/portada.xml](https://www.elmundo.es/rss/portada.xml) |
| 20minutos | [https://www.20minutos.es/rss](https://www.20minutos.es/rss) |
| La Vanguardia | [https://www.lavanguardia.com/rss/home.xml](https://www.lavanguardia.com/rss/home.xml) |
| Xataka | [https://www.xataka.com/feedburner.xml](https://www.xataka.com/feedburner.xml) |

<a id="ulke-it"></a>
### İtalya

| Site / Yayın | RSS bağlantısı |
|---|---|
| ANSA | [https://www.ansa.it/sito/ansait_rss.xml](https://www.ansa.it/sito/ansait_rss.xml) |
| la Repubblica | [https://www.repubblica.it/rss/homepage/rss2.0.xml](https://www.repubblica.it/rss/homepage/rss2.0.xml) |
| Corriere della Sera | [https://www.corriere.it/rss/homepage.xml](https://www.corriere.it/rss/homepage.xml) |
| Il Sole 24 Ore | [https://www.ilsole24ore.com/rss/italia.xml](https://www.ilsole24ore.com/rss/italia.xml) |
| Wired Italia | [https://www.wired.it/feed/rss](https://www.wired.it/feed/rss) |

<a id="ulke-nl"></a>
### Hollanda

| Site / Yayın | RSS bağlantısı |
|---|---|
| NOS Nieuws | [https://feeds.nos.nl/nosnieuwsalgemeen](https://feeds.nos.nl/nosnieuwsalgemeen) |
| NRC | [https://www.nrc.nl/rss/](https://www.nrc.nl/rss/) |
| De Telegraaf | [https://www.telegraaf.nl/rss/](https://www.telegraaf.nl/rss/) |
| NU.nl | [https://www.nu.nl/rss/Algemeen](https://www.nu.nl/rss/Algemeen) |
| RTL Nieuws | [https://www.rtl.nl/rss.xml](https://www.rtl.nl/rss.xml) |

<a id="ulke-ru"></a>
### Rusya

| Site / Yayın | RSS bağlantısı |
|---|---|
| Meduza (English) | [https://meduza.io/rss/en/all](https://meduza.io/rss/en/all) |
| BBC Russian | [https://feeds.bbci.co.uk/russian/rss.xml](https://feeds.bbci.co.uk/russian/rss.xml) |
| The Moscow Times | [https://www.themoscowtimes.com/rss/news](https://www.themoscowtimes.com/rss/news) |
| Novaya Gazeta Europe | [https://novayagazeta.eu/feed/rss](https://novayagazeta.eu/feed/rss) |
| Kommersant | [https://www.kommersant.ru/rss/news.xml](https://www.kommersant.ru/rss/news.xml) |

<a id="ulke-ua"></a>
### Ukrayna

| Site / Yayın | RSS bağlantısı |
|---|---|
| Ukrainska Pravda | [https://www.pravda.com.ua/rss/](https://www.pravda.com.ua/rss/) |
| Kyiv Post | [https://www.kyivpost.com/feed](https://www.kyivpost.com/feed) |
| Ukrinform (English) | [https://www.ukrinform.net/rss/block-lastnews](https://www.ukrinform.net/rss/block-lastnews) |
| Espreso | [https://espreso.tv/rss](https://espreso.tv/rss) |
| The New Voice of Ukraine | [https://english.nv.ua/rss/all_english.xml](https://english.nv.ua/rss/all_english.xml) |

<a id="ulke-jp"></a>
### Japonya

| Site / Yayın | RSS bağlantısı |
|---|---|
| The Japan Times | [https://www.japantimes.co.jp/feed/](https://www.japantimes.co.jp/feed/) |
| NHK News | [https://www3.nhk.or.jp/rss/news/cat0.xml](https://www3.nhk.or.jp/rss/news/cat0.xml) |
| The Asahi Shimbun | [https://www.asahi.com/rss/asahi/newsheadlines.rdf](https://www.asahi.com/rss/asahi/newsheadlines.rdf) |
| Nikkei Asia | [https://asia.nikkei.com/rss/feed/nar](https://asia.nikkei.com/rss/feed/nar) |
| SoraNews24 | [https://soranews24.com/feed/](https://soranews24.com/feed/) |

<a id="ulke-kr"></a>
### Güney Kore

| Site / Yayın | RSS bağlantısı |
|---|---|
| Yonhap | [https://en.yna.co.kr/RSS/news.xml](https://en.yna.co.kr/RSS/news.xml) |
| The Korea Times | [https://feed.koreatimes.co.kr/k/allnews.xml](https://feed.koreatimes.co.kr/k/allnews.xml) |
| Chosun Ilbo | [https://www.chosun.com/arc/outboundfeeds/rss/?outputType=xml](https://www.chosun.com/arc/outboundfeeds/rss/?outputType=xml) |
| The Hankyoreh | [https://www.hani.co.kr/rss](https://www.hani.co.kr/rss) |
| KBS World | [https://world.kbs.co.kr/rss/rss_news.htm?lang=e](https://world.kbs.co.kr/rss/rss_news.htm?lang=e) |

<a id="ulke-cn"></a>
### Çin

| Site / Yayın | RSS bağlantısı |
|---|---|
| ECNS | [https://www.ecns.cn/rss/rss.xml](https://www.ecns.cn/rss/rss.xml) |
| CGTN | [https://www.cgtn.com/subscribe/rss/section/china.xml](https://www.cgtn.com/subscribe/rss/section/china.xml) |
| South China Morning Post | [https://www.scmp.com/rss/91/feed/](https://www.scmp.com/rss/91/feed/) |
| Sixth Tone | [https://api.sixthtone.com/cont/output/rssApi](https://api.sixthtone.com/cont/output/rssApi) |
| Pandaily | [https://pandaily.com/feed/](https://pandaily.com/feed/) |

<a id="ulke-in"></a>
### Hindistan

| Site / Yayın | RSS bağlantısı |
|---|---|
| The Times of India | [https://timesofindia.indiatimes.com/rssfeedstopstories.cms](https://timesofindia.indiatimes.com/rssfeedstopstories.cms) |
| The Hindu | [https://www.thehindu.com/news/national/feeder/default.rss](https://www.thehindu.com/news/national/feeder/default.rss) |
| Hindustan Times | [https://www.hindustantimes.com/feeds/rss/india-news/rssfeed.xml](https://www.hindustantimes.com/feeds/rss/india-news/rssfeed.xml) |
| The Indian Express | [https://indianexpress.com/section/india/feed/](https://indianexpress.com/section/india/feed/) |
| Mint | [https://www.livemint.com/rss/news](https://www.livemint.com/rss/news) |

<a id="ulke-br"></a>
### Brezilya

| Site / Yayın | RSS bağlantısı |
|---|---|
| G1 | [https://g1.globo.com/rss/g1/](https://g1.globo.com/rss/g1/) |
| Folha de S.Paulo | [https://feeds.folha.uol.com.br/emcimadahora/rss091.xml](https://feeds.folha.uol.com.br/emcimadahora/rss091.xml) |
| O Globo | [https://oglobo.globo.com/rss/oglobo/](https://oglobo.globo.com/rss/oglobo/) |
| Estadão | [https://www.estadao.com.br/arc/outboundfeeds/rss/?outputType=xml](https://www.estadao.com.br/arc/outboundfeeds/rss/?outputType=xml) |
| CNN Brasil | [https://admin.cnnbrasil.com.br/feed/](https://admin.cnnbrasil.com.br/feed/) |

<a id="ulke-mx"></a>
### Meksika

| Site / Yayın | RSS bağlantısı |
|---|---|
| El Financiero | [https://www.elfinanciero.com.mx/arc/outboundfeeds/rss/?outputType=xml](https://www.elfinanciero.com.mx/arc/outboundfeeds/rss/?outputType=xml) |
| Expansión | [https://expansion.mx/rss](https://expansion.mx/rss) |
| La Jornada | [https://www.jornada.com.mx/rss/edicion.xml?v=1](https://www.jornada.com.mx/rss/edicion.xml?v=1) |
| Reforma | [https://www.reforma.com/rss/portada.xml](https://www.reforma.com/rss/portada.xml) |
| Xataka México | [https://www.xataka.com.mx/feedburner.xml](https://www.xataka.com.mx/feedburner.xml) |

<a id="ulke-ca"></a>
### Kanada

| Site / Yayın | RSS bağlantısı |
|---|---|
| CBC Top Stories | [https://www.cbc.ca/webfeed/rss/rss-topstories](https://www.cbc.ca/webfeed/rss/rss-topstories) |
| The Globe and Mail | [https://www.theglobeandmail.com/arc/outboundfeeds/rss/?outputType=xml](https://www.theglobeandmail.com/arc/outboundfeeds/rss/?outputType=xml) |
| National Post | [https://nationalpost.com/feed/](https://nationalpost.com/feed/) |
| La Presse | [https://www.lapresse.ca/actualites/rss](https://www.lapresse.ca/actualites/rss) |
| Global News | [https://globalnews.ca/feed/](https://globalnews.ca/feed/) |

<a id="ulke-au"></a>
### Avustralya

| Site / Yayın | RSS bağlantısı |
|---|---|
| ABC News | [https://www.abc.net.au/news/feed/51120/rss.xml](https://www.abc.net.au/news/feed/51120/rss.xml) |
| The Sydney Morning Herald | [https://www.smh.com.au/rss/feed.xml](https://www.smh.com.au/rss/feed.xml) |
| The Guardian Australia | [https://www.theguardian.com/au/rss](https://www.theguardian.com/au/rss) |
| SBS News | [https://www.sbs.com.au/news/feed](https://www.sbs.com.au/news/feed) |
| 7News | [https://7news.com.au/rss](https://7news.com.au/rss) |

<a id="ulke-sa"></a>
### Suudi Arabistan

| Site / Yayın | RSS bağlantısı |
|---|---|
| Saudi Gazette | [https://saudigazette.com.sa/rssFeed/74](https://saudigazette.com.sa/rssFeed/74) |
| Al Watan | [https://www.alwatan.com.sa/rss.xml](https://www.alwatan.com.sa/rss.xml) |
| Al Madina | [https://www.al-madina.com/rssFeed/193](https://www.al-madina.com/rssFeed/193) |
| Asharq Al-Awsat | [https://english.aawsat.com/feed](https://english.aawsat.com/feed) |
| Sabq | [https://sabq.org/api/rss/articles](https://sabq.org/api/rss/articles) |

<a id="ulke-eg"></a>
### Mısır

| Site / Yayın | RSS bağlantısı |
|---|---|
| Egypt Independent | [https://www.egyptindependent.com/feed/](https://www.egyptindependent.com/feed/) |
| Daily News Egypt | [https://dailynewsegypt.com/feed/](https://dailynewsegypt.com/feed/) |
| Mada Masr | [https://www.madamasr.com/en/feed/](https://www.madamasr.com/en/feed/) |
| Enterprise | [https://enterpriseam.com/egypt/feed/](https://enterpriseam.com/egypt/feed/) |
| Sada Elbalad English | [https://see.news/feed](https://see.news/feed) |

<a id="ulke-ar"></a>
### Arjantin

| Site / Yayın | RSS bağlantısı |
|---|---|
| Clarín | [https://www.clarin.com/rss/lo-ultimo/](https://www.clarin.com/rss/lo-ultimo/) |
| La Nación | [https://www.lanacion.com.ar/arc/outboundfeeds/rss/?outputType=xml](https://www.lanacion.com.ar/arc/outboundfeeds/rss/?outputType=xml) |
| Infobae | [https://www.infobae.com/arc/outboundfeeds/rss/?outputType=xml](https://www.infobae.com/arc/outboundfeeds/rss/?outputType=xml) |
| El Destape | [https://www.eldestapeweb.com/adjuntos/177/rss/home.xml](https://www.eldestapeweb.com/adjuntos/177/rss/home.xml) |
| TN | [https://tn.com.ar/arc/outboundfeeds/rss/?outputType=xml](https://tn.com.ar/arc/outboundfeeds/rss/?outputType=xml) |

<a id="ulke-ie"></a>
### İrlanda

| Site / Yayın | RSS bağlantısı |
|---|---|
| The Irish Times | [https://www.irishtimes.com/arc/outboundfeeds/rss/?outputType=xml](https://www.irishtimes.com/arc/outboundfeeds/rss/?outputType=xml) |
| RTÉ News | [https://www.rte.ie/feeds/rss/?index=/news/](https://www.rte.ie/feeds/rss/?index=/news/) |
| Irish Independent | [https://www.independent.ie/rss/](https://www.independent.ie/rss/) |
| TheJournal.ie | [https://www.thejournal.ie/feed/](https://www.thejournal.ie/feed/) |
| Silicon Republic | [https://www.siliconrepublic.com/feed/](https://www.siliconrepublic.com/feed/) |

<a id="ulke-se"></a>
### İsveç

| Site / Yayın | RSS bağlantısı |
|---|---|
| Dagens Nyheter | [https://www.dn.se/rss/](https://www.dn.se/rss/) |
| Svenska Dagbladet | [https://www.svd.se/feed/articles.rss](https://www.svd.se/feed/articles.rss) |
| SVT Nyheter | [https://www.svt.se/rss.xml](https://www.svt.se/rss.xml) |
| Dagens industri | [https://www.di.se/rss](https://www.di.se/rss) |
| The Local Sweden | [https://feeds.thelocal.com:443/rss/se](https://feeds.thelocal.com:443/rss/se) |

<a id="ulke-no"></a>
### Norveç

| Site / Yayın | RSS bağlantısı |
|---|---|
| NRK | [https://www.nrk.no/toppsaker.rss](https://www.nrk.no/toppsaker.rss) |
| Aftenposten | [https://www.aftenposten.no/rss](https://www.aftenposten.no/rss) |
| VG | [https://www.vg.no/rss/feed](https://www.vg.no/rss/feed) |
| E24 | [https://e24.no/rss](https://e24.no/rss) |
| Bergens Tidende | [https://www.bt.no/rss](https://www.bt.no/rss) |

<a id="ulke-dk"></a>
### Danimarka

| Site / Yayın | RSS bağlantısı |
|---|---|
| DR Nyheder | [https://www.dr.dk/nyheder/service/feeds/allenyheder](https://www.dr.dk/nyheder/service/feeds/allenyheder) |
| Børsen | [https://borsen.dk/rss](https://borsen.dk/rss) |
| Ingeniøren | [https://ing.dk/rss](https://ing.dk/rss) |
| Version2 | [https://www.version2.dk/rss](https://www.version2.dk/rss) |
| Avisen Danmark | [https://www.avisen.dk/rss.aspx](https://www.avisen.dk/rss.aspx) |

<a id="ulke-ch"></a>
### İsviçre

| Site / Yayın | RSS bağlantısı |
|---|---|
| SRF News | [https://www.srf.ch/news/bnf/rss/1646](https://www.srf.ch/news/bnf/rss/1646) |
| NZZ | [https://www.nzz.ch/international.rss](https://www.nzz.ch/international.rss) |
| Tages-Anzeiger | [https://partner-feeds.publishing.tamedia.ch/rss/tagesanzeiger/](https://partner-feeds.publishing.tamedia.ch/rss/tagesanzeiger/) |
| Tribune de Genève | [https://partner-feeds.publishing.tamedia.ch/rss/tdg/](https://partner-feeds.publishing.tamedia.ch/rss/tdg/) |
| 24 heures | [https://partner-feeds.publishing.tamedia.ch/rss/24heures/](https://partner-feeds.publishing.tamedia.ch/rss/24heures/) |

<a id="ulke-pl"></a>
### Polonya

| Site / Yayın | RSS bağlantısı |
|---|---|
| Wirtualna Polska | [https://wiadomosci.wp.pl/rss.xml](https://wiadomosci.wp.pl/rss.xml) |
| Polsat News | [https://www.polsatnews.pl/rss/](https://www.polsatnews.pl/rss/) |
| Spider's Web | [https://spidersweb.pl/api/post/feed/feed-gn](https://spidersweb.pl/api/post/feed/feed-gn) |
| Money.pl | [https://www.money.pl/rss/](https://www.money.pl/rss/) |
| Notes from Poland | [https://notesfrompoland.com/feed/](https://notesfrompoland.com/feed/) |

<a id="ulke-id"></a>
### Endonezya

| Site / Yayın | RSS bağlantısı |
|---|---|
| CNN Indonesia | [https://www.cnnindonesia.com/rss](https://www.cnnindonesia.com/rss) |
| Republika Online | [https://www.republika.co.id/rss](https://www.republika.co.id/rss) |
| Tribunnews | [https://www.tribunnews.com/rss](https://www.tribunnews.com/rss) |
| CNBC Indonesia | [https://www.cnbcindonesia.com/rss](https://www.cnbcindonesia.com/rss) |
| Tech in Asia | [https://www.techinasia.com/feed](https://www.techinasia.com/feed) |

<a id="ulke-ng"></a>
### Nijerya

| Site / Yayın | RSS bağlantısı |
|---|---|
| Punch | [https://rss.punchng.com/v1/category/latest_news](https://rss.punchng.com/v1/category/latest_news) |
| Vanguard | [https://www.vanguardngr.com/feed/](https://www.vanguardngr.com/feed/) |
| Premium Times | [https://www.premiumtimesng.com/feed](https://www.premiumtimesng.com/feed) |
| Channels Television | [https://www.channelstv.com/feed/](https://www.channelstv.com/feed/) |
| Nairametrics | [https://nairametrics.com/feed/](https://nairametrics.com/feed/) |

<a id="ulke-za"></a>
### Güney Afrika

| Site / Yayın | RSS bağlantısı |
|---|---|
| IOL | [https://iol.co.za/rss/](https://iol.co.za/rss/) |
| The South African | [https://www.thesouthafrican.com/feed/](https://www.thesouthafrican.com/feed/) |
| Moneyweb | [https://www.moneyweb.co.za/feed/](https://www.moneyweb.co.za/feed/) |
| TechCentral | [https://techcentral.co.za/feed/](https://techcentral.co.za/feed/) |
| HeraldLIVE | [https://theherald.co.za/rss/](https://theherald.co.za/rss/) |

<a id="csv"></a>
## CSV ve toplu kullanım

[`feeds.csv`](feeds.csv) dosyası README tablolarıyla birebir aynı 150 kaydı içerir. Sütunlar: `country`, `site`, `rss_url`. İlk iki satır:

```csv
country,site,rss_url
Türkiye,BBC Türkçe,https://feeds.bbci.co.uk/turkce/rss.xml
```

<a id="dogrulama-komutu"></a>
## Akışları kendin doğrula

Depo kök dizininde, ek bir paket kurmadan (Python 3.9+) tüm adresleri doğrulayabilirsin:

```bash
python3 scripts/verify_feeds.py feeds.csv
```

Betik her adresi eşzamanlı olarak ister; HTTP 200, geçerli RSS/Atom/RDF kökü ve en az bir içerik öğesi arar. Başarısız akış varsa çıkış kodu 1 olur. Ayrıntılı liste için:

```bash
python3 scripts/verify_feeds.py feeds.csv --verbose
```

<a id="kapsam"></a>
## Kapsam ve sınırlar

- Yalnızca kimlik doğrulaması gerektirmeyen, herkese açık HTTP(S) akışları listelenir.
- Adaylar yayıncıların ana sayfaları, resmi RSS dizinleri ve doğrudan akış adresleri üzerinden toplandı; Google News gibi toplayıcı sorgu URL'leri kullanılmadı. Farklı bir alan adında barındırılan akışlar (ör. FeedBurner, FeedPress, partner-feeds) yayıncının yönlendirdiği resmi adreslerdir.
- 403/404 yanıtları, HTML dönen adresler, boş veya bozuk XML gövdeleri ve içerik öğesi olmayan belgeler elendi. Örneğin Arab News (HTTP 403) ve The Kyiv Independent (HTTP 404) tarama anında elenen adaylar arasındaydı. Doğrulanamayan hiçbir akış tablolara eklenmedi.
- Yayın içeriğinin diline, siyasi çizgisine veya erişim modeline göre bir seçim yapılmadı; amaç farklı ülkelerden işleyen akışları tek yerde toplamaktır.
- Bu depo için lisans seçimi yapılmamıştır. Akış içerikleri ve marka adları ilgili yayıncılara aittir.
