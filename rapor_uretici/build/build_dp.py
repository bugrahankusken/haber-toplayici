import json,sys
sys.path.insert(0,'/tmp/w9/build')
from common import *
from iller import *
from reportlab.platypus import *
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import mm
from reportlab.lib import colors

NAVY=colors.HexColor('#1A2A6C'); RED=colors.HexColor('#C0242B'); BOX=colors.HexColor('#F2F4F8'); GR=colors.HexColor('#C9CEDD')
OUT='/tmp/w9/out/DP_H47.pdf'
W=letter[0]-30*mm
body=P('b',alignment=TA_JUSTIFY,fontSize=9.3,leading=12.3)
small=P('s',fontSize=8.2,leading=10.5,textColor=colors.HexColor('#555555'),fontName='C-I')
cell=P('c',fontSize=8.5,leading=10.7); hd=P('h',fontSize=8.5,leading=10.7,fontName='C-B',textColor=colors.white,alignment=TA_CENTER)
cellw=P('cw',fontSize=8.7,leading=11,fontName='C-B',textColor=colors.white)
def Sec(n,t):
    p=Paragraph(f'<font color="#C0242B">{n}</font>&nbsp; {t}',P('sec',fontName='C-B',fontSize=12.5,leading=16,textColor=colors.white))
    tb=Table([[p]],colWidths=[W]); tb.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),NAVY),('TOPPADDING',(0,0),(-1,-1),6),('BOTTOMPADDING',(0,0),(-1,-1),6),('LEFTPADDING',(0,0),(-1,-1),8)]))
    return [CondPageBreak(40*mm),Spacer(1,8),tb,Spacer(1,6)]
def Sub(t):
    tb=Table([[Paragraph(t,P('sb',fontName='C-B',fontSize=9.5,leading=12,textColor=colors.white))]],colWidths=[W]); tb.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),NAVY),('TOPPADDING',(0,0),(-1,-1),3),('BOTTOMPADDING',(0,0),(-1,-1),3),('LEFTPADDING',(0,0),(-1,-1),6)]))
    return tb
def Box(t,bg=BOX,style=None):
    tb=Table([[Paragraph(t,style or body)]],colWidths=[W]); tb.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),bg),('LEFTPADDING',(0,0),(-1,-1),7),('RIGHTPADDING',(0,0),(-1,-1),7),('TOPPADDING',(0,0),(-1,-1),5),('BOTTOMPADDING',(0,0),(-1,-1),5)]))
    return tb
def Tbl(rows,widths,head=True,firstcol=False):
    data=[[Paragraph(str(c),hd if (head and i==0) else (cellw if (firstcol and j==0) else cell)) for j,c in enumerate(r)] for i,r in enumerate(rows)]
    tb=Table(data,colWidths=[w*W for w in widths],repeatRows=1 if head else 0)
    st=[('GRID',(0,0),(-1,-1),0.4,GR),('VALIGN',(0,0),(-1,-1),'TOP'),('TOPPADDING',(0,0),(-1,-1),4),('BOTTOMPADDING',(0,0),(-1,-1),4)]
    if head: st.append(('BACKGROUND',(0,0),(-1,0),NAVY))
    if firstcol: st.append(('BACKGROUND',(0,1 if head else 0),(0,-1),NAVY))
    for i in range(1,len(rows)):
        if i%2==0: st.append(('BACKGROUND',(1 if firstcol else 0,i),(-1,i),BOX))
    tb.setStyle(TableStyle(st)); return tb
def Strat(t,txt,src):
    return [KeepTogether([Paragraph(f'{sym("●","#C0242B")} <font color="#C0242B"><b>{t}</b></font>',P('stt',fontSize=10,leading=13)),Spacer(1,2),Paragraph(txt,body),Spacer(1,2),Paragraph('(Kaynak: '+src+')',small),Spacer(1,8)])]
def Radar(t,txt,pos):
    return [KeepTogether([Sub(t),Spacer(1,3),Paragraph(txt,body),Spacer(1,4),Box(f'<font color="#1A2A6C"><b>DP POZİSYONU (öneri):</b> {pos}</font>'),Spacer(1,9)])]

def footer(c,d):
    c.saveState(); c.setFont('C',7.8); c.setFillColor(colors.HexColor('#555555'))
    c.drawCentredString(letter[0]/2,11*mm,f'Demokrat Parti · Haftalık Siyaset Planlama Raporu · 47. Hafta · 16 – 22 Kasım 2026 · GİZLİ — PARTİ İÇİ KULLANIM · Sayfa {d.page}')
    c.restoreState()

S=[]
S.append(Image('/tmp/w9/build/dp_logo.png',width=26*mm,height=26*mm,hAlign='CENTER')); S.append(Spacer(1,6))
t=Table([[Paragraph('DEMOKRAT PARTİ',P('t',fontName='C-B',fontSize=20,leading=25,textColor=colors.white,alignment=TA_CENTER))],
 [Paragraph('Haftalık Siyaset Planlama Raporu │ 47. Hafta │ 16 – 22 Kasım 2026',P('t2',fontSize=10.5,leading=14,textColor=colors.HexColor('#DDE2F5'),alignment=TA_CENTER))],
 [Paragraph('GİZLİ — PARTİ İÇİ KULLANIM',P('t3',fontSize=8.5,leading=11,textColor=colors.HexColor('#DDE2F5'),alignment=TA_CENTER))]],colWidths=[W])
t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),NAVY),('TOPPADDING',(0,0),(-1,-1),7),('BOTTOMPADDING',(0,0),(-1,-1),7)]))
S.append(t); S.append(Spacer(1,6))
S.append(Box('<b>Kapsam ve sınırlar:</b> Bu rapor 16 – 22 Kasım 2026 haftasını kapsar ve 22 Kasım Pazar hazırlanmıştır. Bölüm yapısı DP otomasyon betiğine göre kurulmuştur. Betiğin RSS, Apify ve X çekimleri bu hazırlıkta çalıştırılamamıştır; içerik web taramasına dayanır ve yalnızca bu haftaya ait tarihli kaynaklar kullanılmıştır. <b>Bu hafta için doğrulanmış bir DP açıklaması bulunamadığından “DP POZİSYONU” ve söylem satırları, parti çizgisine uygun öneri taslağıdır; Genel Başkanlık onayı olmadan parti görüşü gibi kullanılmamalıdır.</b> İl tablosunda 30 büyükşehrin tamamı listelenmiş, yalnızca '+str(len(DOLU))+' ilde bu haftaya ait kaynaklı yerel haber bulunabilmiştir; diğer 51 il için il bazlı kaynak taraması yapılmamıştır.',style=P('kb',fontSize=8.8,leading=11.6,alignment=TA_JUSTIFY)))

S+=Sec('1','STRATEJİK ÖZET')
S+=Strat('Yerel yönetimde parti geçişleri: dokuz başkan AK Parti’de, seçim usulü yönetmeliği değişti',
 'Erdoğan 19 Kasım’da dokuz belediye başkanı ve başkanvekiline rozet taktı; aralarında Tekirdağ Büyükşehir Belediye Başkanı Candan Yüceer, Antalya Büyükşehir Belediye Başkanvekili Büşra Özdemir ve Beyoğlu Başkanvekili Sefer Karaahmetoğlu var. NTV’ye göre 31 Mart 2024’ten bu yana AK Parti’ye geçen belediye başkanı sayısı 117; bianet’e göre AK Parti’li büyükşehir sayısı 12’den 17’ye çıktı (yöntemler farklı). Resmî Gazete’nin 20 Kasım sayısındaki yönetmelik değişikliği belediye meclisi başkan ve başkanvekili seçimlerinde birleşik oy pusulası, kapalı kabin, şeffaf sandık ve gözlemci uygulamasını getiriyor. <b>DP çerçevesi (öneri):</b> geçişlerin hukuken serbest olduğunu kabul ederek seçmen iradesinin askıda kalmamasını ve seçim güvencelerinin uygulamada işletilmesini istiyoruz.',
 'NTV, bianet, Cumhuriyet, Evrensel, 19-20 Kasım')
S+=Strat('Fon soruşturması: ara ödemeler sürerken soruşturma kamu görevlilerine uzanıyor',
 'Erdoğan 110 fonda 1 milyona kadar ara ödemenin tamamlandığını, 371 bin yatırımcıya toplam 161 milyar TL ödendiğini söyledi (hükümet beyanı). Mustafa Yazıcı 19 Kasım’da yaklaşık altı saatlik ifadesinin ardından yurt dışı çıkış yasağı ve haftalık imza şartıyla adli kontrole alındı; eski BDDK Başkanı Şahap Kavcıoğlu için savcılık Hazine ve Maliye Bakanlığı’ndan soruşturma izni istedi (iddia aşamasında, tek kaynak). Gösterge tahvil faizi 19 Kasım’da gün içinde yüzde 36,97 ile rekor gördü. <b>DP çerçevesi (öneri):</b> mağdurun hakkını ve şüphelinin masumiyet karinesini birlikte savunuyor, denetim kurumlarının sorumluluk zincirinin açıklanmasını istiyoruz.',
 'NTV, Bloomberg HT, memurlar.net, Foreks, 18-19 Kasım')
S+=Strat('Basın: Sözcü TV’ye kayyım, işgücü verisinde zayıflama',
 'Mega Ajans A.Ş.’ye TMSF kayyım atandı (17 Kasım); dört kişi gözaltına alındı, üç kişiye yurt dışı çıkış yasağı, bir kişiye ev hapsi getirildi; soruşturma iddialarına ilişkin hüküm yoktur. TÜİK’in 18 Kasım’da açıkladığı işgücü verisine göre işsizlik yüzde 8,1, genç işsizlik yüzde 14,1’dir. <b>DP çerçevesi (öneri):</b> kayyım ve yurt dışı çıkış yasağı tedbirlerinin gerekçeli ve ölçülü olmasını, işgücü verisinin genç ve kadın kırılımlarıyla yayımlanmasını istiyoruz.',
 'NTV, Evrensel, Diken, 17-18 Kasım; Capital.com.tr (TÜİK verisi), 18 Kasım')

S+=Sec('2','RADAR — TÜRKİYE (5 Başlık)')
S+=Radar('T1 — Geçim ve istihdam: işsizlik yüzde 8,1, konut satışları yüzde 23,3 düştü',
 'Temmuz–Eylül döneminde işsizlik yüzde 8,1 (çeyreklik +0,1 puan, yıllık −0,3 puan), işsiz sayısı 2,87 milyon, istihdam çeyreklik 62 bin azalarak 32,434 milyon, atıl işgücü yüzde 30,9 oldu (Kaynak: Capital.com.tr, TÜİK verisi, 18 Kasım; tek kaynak). Ekim konut satışları 131.072, yıllık yüzde 23,3 düşüş; ipotekli satışlar 23.286 (Kaynak: NTV, Diken, Paraajansı, 17 Kasım). Kasım tüketici güveni 86,8 (Ekim: 84,8; TÜİK, 20 Kasım); reel kesim güveni 101,3, kapasite kullanımı yüzde 74,4, yatırım beklentisi negatif (TCMB, Bloomberg HT, 20 Kasım). Merkezi yönetim bütçesi Ekim’de 481,1 milyar TL açık verdi (Paraajansı, tek kaynak).',
 'İstihdam politikalarının genç ve kadın kırılımlarıyla, açık veriyle izlenmesini istiyoruz (politika paketi, 1. madde). Erdoğan’ın emekli iyileştirmesini “sene başından önce” demesi geçim gündeminin iktidarda da sürdüğünü gösteriyor; biz somut mekanizma öneriyoruz.')
S+=Radar('T2 — Piyasa ve fon soruşturması: tahvilde rekor, BIST 100’de düşüş',
 '19 Kasım’da gösterge 10 yıllık tahvil getirisi gün içinde yüzde 36,97 ile rekor seviyeye çıktı; BIST 100 yüzde 2,36 düşüşle 11.131 puanda kapandı (Kaynak: Bloomberg HT, Oksijen). Haber yorumlarında “fon krizi”, yabancı satışı ve TCMB’nin yıl sonu enflasyon tahmininin yüzde 29,5’e çekilmesi nedenler arasında sayıldı; nedensellik doğrulanmadı. Erdoğan “fon meselesinde en küçük bir taviz olmayacak” dedi (Oksijen, 19 Kasım); Adalet Bakanı Gürlek 75 kişinin gönüllü iade başvurusu yaptığını açıkladı.',
 'Piyasa hareketini fon soruşturmasına bağlayan yorumları kesin nedensellik gibi sunmuyoruz; mağdur ödemelerinin bağımsız doğrulanmasını ve denetim kurumlarının sorumluluk zincirinin açıklanmasını istiyoruz (politika paketi, 2. madde).')
S+=Radar('T3 — Belediye geçişleri: Tekirdağ, Antalya, Beyoğlu ve altı ilçe',
 '19 Kasım’da AK Parti’ye geçenler: Tekirdağ BB Başkanı Yüceer, Antalya BB Başkanvekili Özdemir, Korkuteli’nden Caran, Demre’den Duran, Beyoğlu Başkanvekili Karaahmetoğlu, Tirebolu’dan Kara, Yumurtalık’tan Altıok, Enez’den Günenç ve Karahallı’dan Karakaya. Yüceer CHP’den seçilmiş, sonra YENİ Parti’ye geçmiş, 7 Kasım’da istifa etmişti; Özdemir 18 Kasım’da, Karaahmetoğlu 16 Kasım’da CHP’den istifa etmişti (Kaynak: NTV, bianet, Cumhuriyet, Evrensel, 19 Kasım). Erdoğan yerel yönetim reformunu beş başlıkta anlattı (borçlanma, personel gider disiplini, büyükşehir–ilçe görev ayrımı) ve MHP ile istişare edileceğini söyledi.',
 'Geçiş hukuken serbest; biz seçmen iradesinin sürekliliğini ve hizmet takviminin açıklanmasını soruyoruz. Reform taslağı yayımlanmadan yorum yapmıyoruz (politika paketi, 3. madde).')
S+=Radar('T4 — Meclis başkanvekili seçim yönetmeliği ve İzleme Komisyonu',
 'Resmî Gazete’de 20 Kasım’da yayımlanan yönetmelik değişikliği: basılı birleşik oy pusulası, mühür, en az iki kapalı kabin, şeffaf sandık; adaylar oturumu yönetemez, her parti ve bağımsızlar birer gözlemci görevlendirir (Kaynak: bianet, 20 Kasım; tepki bilgisi yok). Milli Dayanışma İzleme Komisyonu için Kurtulmuş parti ziyaretleri yaptı; Özel (YENİ Parti) “Biz bu işin içinde yokuz” dedi, İYİ Parti de üye vermeyeceğini açıkladı (NTV, 17-18 Kasım). İmamoğlu’nun mektubu 21 Kasım’da yayımlandı (Evrensel; tek kaynak).',
 'Yönetmeliğin usul güvencelerini olumlu karşılıyor, uygulamada denetlenmesini istiyoruz; komisyonun kapsayıcı ve şeffaf kurulmasını destekliyoruz, kimsenin kararına sıfat yakıştırmıyoruz (politika paketi, 3. ve 5. madde).')
S+=Radar('T5 — Sözcü TV: kayyım, gözaltı, yurt dışı çıkış yasağı',
 'İstanbul 4. Sulh Ceza Hâkimliği kararıyla Mega Ajans A.Ş.’ye TMSF kayyım atandı; MASAK iddiaları ve FETÖ ile ilişkilendirme iddiası soruşturma aşamasındadır. Funda Tuncer Sıdalı, Asım Akgül ve İsmail Öz’e yurt dışı çıkış yasağı, Yonca Yücekaleli’ye ev hapsi getirildi (Kaynak: NTV, Evrensel, 17-18 Kasım). Avukat Barkın dosyanın daha önce Yargıtay’dan suç değil diye geçtiğini söyledi (doğrulanmadı). DİSK Basın-İş ve TGS kararı eleştirdi (Diken, 17 Kasım); Bursa’da 19 Kasım’da eylem yapıldı.',
 'Soruşturma ile haber alma hakkını ayrı tutuyoruz; kayyım gerekçesinin, süresinin ve yayın bağımsızlığına etkisinin açıklanmasını istiyoruz (politika paketi, 4. madde).')

S+=Sec('3','RADAR — DÜNYA (4 Başlık)')
S.append(Paragraph('Betikteki 5. dünya başlığı için bu hafta doğrulanmış ve kaynaklı bir gelişme bulunamadığından 4 başlık yazılmıştır. Yemen, Gazze ateşkesi ve ABD–İran gerilimi AA gündem listelerinde yer aldığı hâlde ayrıntılı habere ulaşılamadığından kullanılmamıştır.',small)); S.append(Spacer(1,4))
for t,x in [
('D1 — COP31 Antalya anlaşmasız sona erdi','22 Kasım’da kapanan zirvede kapsamlı karar metni AB ve Panama’nın itirazıyla çöktü, 3. taslakta fosil yakıt ifadesi çıkarıldı; Guterres “derinden hayal kırıklığına uğradım” dedi (IPS News, Kyunghyang Shinmun, 22 Kasım). Başkan Murat Kurum’du. Türkiye için anlamı: ev sahipliğinin diplomatik getirisi ile uzlaşısızlığın ulusal iklim politikasına etkisi tartışılacak; Türkiye’nin elektrik payı hedefi (yüzde 35) metinde kaldı.'),
('D2 — APEC Shenzhen: Trump–Şi–Putin üçlü zirvesi','18-19 Kasım’da dört maddelik ortak bildirge: nükleer savaş kazanılamaz, nükleer risk diyaloğu, BM reformu, rafine petrol arzı; ICC’ye ilişkin ifade yer aldı (NTV, Hürriyet Daily News, ABC, endeks24; metin dolaylı aktarım). Türkiye için anlamı: enerji arzı ve güvenlik mimarisi; arabuluculuk alanı.'),
('D3 — Ukrayna barışı ve İran: yalnızca başlık düzeyinde','Bloomberg HT, FT’ye atfen Trump’ın Ukrayna barış anlaşmasını Ocak’tan önce istediğini ve “İran’a acelem yok” dediğini bildirdi (tek kaynak, içerik okunmadı). Türkiye için anlamı: Karadeniz güvenliği; ayrıntı doğrulanana kadar yorum yapılmadı.'),
('D4 — Fidan Brüksel’de: AB ile güvenlik ve bağlantısallık','16 Kasım’da AB Dış İlişkiler Konseyi kapsamında “Bölgelerarası Güvenlik ve Bağlantısallık” 2. Bakanlar Toplantısı’nın yapılması bekleniyordu (NTV, 15 Kasım; sonuç haberi okunmadı). Türkiye için anlamı: AB ile güvenlik ekseninde diyalog; sonuç teyit edilmeden değerlendirilmedi.')]:
    S.append(KeepTogether([Sub(t),Spacer(1,3),Paragraph(x,body),Spacer(1,8)]))

S+=Sec('4','SİYASİ GÖZLEMLER')
l=['<b>Veri ve piyasa güveni:</b> tahvil faizinde rekor ve borsada düşüş, fon soruşturmasının belirsizliğiyle birlikte okunuyor; neden-sonuç ilişkisi kanıtlanmış değil, ancak güven sorunu görünür.','<b>Yerel temsil:</b> başkanvekili aşamasında yapılan parti geçişleri, seçmenin tercihiyle yönetim arasındaki bağı tartışmaya açıyor.','<b>Basın:</b> kayyım ve yurt dışı çıkış yasakları, iktidarın basın özgürlüğü sicilini sınıyor.']
r=['<b>İstihdam ve geçim:</b> genç işsizliği yüzde 14,1 iken somut bir genç istihdam paketi önermek, iktidarın veri sunumundan bağımsız bir alan açar.','<b>Seçim güvencesi:</b> yeni yönetmeliğin uygulamasını denetleyecek gözlemci ağı kurmak yapıcı bir çerçeve sunar.','<b>Kapsayıcı süreç:</b> İzleme Komisyonu tartışmasında tarafların dışında, kapsayıcılık ve şeffaflık ölçütü savunmak.']
t=Table([[Paragraph('<font color="#C0242B"><b>İKTİDARIN ZAYIF NOKTASI</b></font>',cell),Paragraph('<font color="#1A2A6C"><b>DP İÇİN FIRSAT</b></font>',cell)],
 [[Paragraph(f'{sym("•")} '+x,body) for x in l],[Paragraph(f'{sym("•")} '+x,body) for x in r]]],colWidths=[W/2,W/2])
t.setStyle(TableStyle([('BACKGROUND',(0,0),(0,-1),colors.HexColor('#FBEEEF')),('BACKGROUND',(1,0),(1,-1),colors.HexColor('#EEF1FA')),('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),7),('RIGHTPADDING',(0,0),(-1,-1),7),('TOPPADDING',(0,0),(-1,-1),4),('BOTTOMPADDING',(0,0),(-1,-1),4)]))
S.append(t)

S+=Sec('5','DP POLİTİKA PAKETİ')
rows=[
['Genç İstihdamı ve Veri Şeffaflığı','(1) TÜİK’in işgücü verisini genç, kadın ve atıl işgücü kırılımlarıyla düzenli ve açık veri olarak yayımlamasını, (2) genç istihdamı için bölgesel hedefli bir izleme çerçevesi kurulmasını öneriyoruz. Sorumlu: Çalışma ve Sosyal Güvenlik Bakanlığı, TÜİK. Mekanizma: soru önergesi ve bütçe görüşmelerinde değişiklik önergesi. Maliyet: veri yayımı için ek bütçe gerekmez; izleme çerçevesinin maliyeti Plan ve Bütçe Komisyonu’nda hesaplanmalı.'],
['Fon Mağdurları ve Denetim Sorumluluğu','Ödeme ve iade verilerinin bağımsız doğrulanmasını, SPK, BDDK ve Borsa İstanbul’un sorumluluk zincirinin kamuya açıklanmasını ve şüphelilerin masumiyet karinesinin korunmasını öneriyoruz. Kamu görevlilerine yönelik soruşturma izni sürecinin makul sürede ve gerekçeli işletilmesi istenir. Sorumlu: milletvekilimiz, ilgili TBMM komisyonları. Mekanizma: soru önergesi. Maliyet: ek bütçe gerekmez.'],
['Seçim Güvencesi ve Seçmen İradesi','Başkanvekili seçimlerinde gizli oy ve gözlemci uygulamasının denetlenebilir biçimde işletilmesini, yerel yönetim reformu taslağının yayımlanıp kamuoyu istişaresine açılmasını öneriyoruz. Sorumlu: Çevre, Şehircilik ve İklim Değişikliği Bakanlığı, Hukuk ve Seçim İşleri Başkanlığı. Mekanizma: soru önergesi ve gözlemci eğitimi. Maliyet: ek bütçe gerekmez.'],
['Basın ve Yayın Güvencesi','Yayın kuruluşuna kayyım atanmasında gerekçe, süre ve yayın bağımsızlığına etkinin açıklanmasını; yurt dışı çıkış yasağı gibi tedbirlerde ölçülülüğün gerekçelendirilmesini öneriyoruz. Sorumlu: Adalet Bakanlığı, TMSF. Mekanizma: yazılı soru önergesi, bilgi edinme başvurusu. Maliyet: ek bütçe gerekmez.'],
['Kapsayıcı Süreç Tasarımı','İzleme Komisyonu’nun çalışma usulünün, takviminin ve katılım ölçütlerinin önceden açıklanmasını ve tüm partilerle istişare edilmesini öneriyoruz. Sorumlu: TBMM Başkanlığı, milletvekilimiz. Mekanizma: soru önergesi ve görüş yazısı. Maliyet: ek bütçe gerekmez.']]
S.append(Tbl(rows,[0.22,0.78],head=False,firstcol=True))

S+=Sec('6','TEŞKİLAT-MERKEZ ORTAK DİL KILAVUZU')
S.append(Paragraph('<b>TEŞKİLAT ORTAK DİL KILAVUZU — 47. HAFTA</b>',P('dk',alignment=TA_CENTER,fontSize=10,textColor=NAVY,fontName='C-B'))); S.append(Spacer(1,4))
rows=[
['İşgücü ve konut rakamları','Doğru sayılar: işsizlik yüzde 8,1; genç işsizlik yüzde 14,1; Ekim konut satışları yıllık yüzde 23,3 düşüşle 131.072. İşgücü verisi tek kaynaktan alınmıştır; “TÜİK bülteni” demeden önce doğrulayın. Cümlemiz: “Genç işsizlik verisi kırılımlarıyla yayımlansın, gençlere hedefli istihdam çerçevesi kurulsun.”'],
['Belediye geçişleri','Geçişler hukuken serbest; “ihanet” ya da “satıldı” demeyin, tek rakam vermeyin (117 NTV, büyükşehir sayısı bianet, yöntemler farklı). Cümlemiz: “Rozet değişir, seçmenin iradesi ve hizmet takvimi açıklanır.”'],
['Fon soruşturması','Yazıcı ve Kavcıoğlu dosyaları iddia aşamasındadır; “suçlu” demeyin. Ödeme rakamları hükümet beyanıdır. Cümlemiz: “Mağdurun hakkı da şüphelinin hakkı da güvende olsun.”'],
['Sözcü TV','Soruşturma iddialarını doğrulanmış gibi anlatmayın; avukat beyanı doğrulanmadı. Cümlemiz: “Kayyım gerekçeli, süreli ve ölçülü olsun; haber almak soruşturma bahanesiyle daraltılmasın.”'],
['Peki siz ne öneriyorsunuz?','Paket numarasıyla tek cümle: İstihdam (1): genç işsizlik kırılımı yayımlansın. Fon (2): mağdur hızla ödensin, denetim sorumluluğu açıklansın. Seçim (3): gizli oy ve gözlemci güvencesi işlesin. Basın (4): kayyım gerekçeli ve ölçülü olsun. Süreç (5): kapsayıcı ve şeffaf olsun.']]
S.append(Tbl(rows,[0.2,0.8],head=False,firstcol=True))

S+=Sec('7','DEMOKRATLAR NE DİYOR? — MEDYA TARAMASI & X ANALİZİ')
S.append(Box('<b>Teknik not:</b> Bu bölüm için Apify ile @DpGultekinUysal, @DPHaydarAltints ve @_DemokratParti hesaplarından X verisi çekilemedi (Apify erişimi yok). Web taramasında 16 – 22 Kasım 2026’ya ait doğrulanmış bir DP açıklaması da bulunamadı; bulunan sonuçlar eski tarihliydi. Uydurma açıklama yazılmamıştır; bu nedenle bölümde paylaşım listesi yoktur. Çekim yapıldığında veri ham metin ve saat (UTC+3) ile bu bölüme eklenmelidir.',bg=colors.HexColor('#FFF8E1'),style=P('tn',fontSize=8.8,leading=11.6,alignment=TA_JUSTIFY)))

S+=Sec('8','HAFTANIN GÖRÜNÜMÜ VE ÖNÜMÜZDEKİ HAFTA TAKVİMİ')
rows=[['TARİH','KONU','DETAY'],
['23-29 Kasım','Fon soruşturması','Yeni ifade ve adli kontrol kararlarının izlenmesi; tarih bildirimi yok.'],
['Yılbaşından önce','Emekli iyileştirmesi, hal yasası','Erdoğan 18 Kasım’da iyileştirmeyi “sene başından önce” dedi; hal yasası teklifi yılbaşından önce bekleniyor.'],
['4 Aralık','İBB tutukluluk incelemesi','4 ve 30 Aralık’ta; sonraki duruşma 4 Ocak 2027 (Cumhuriyet).'],
['10 Aralık','TCMB PPK toplantısı','CNN Türk’ün aktardığı takvime göre; Kasım enflasyonu Aralık başında (tarih teyit edilmeli).'],
['12 Aralık','Ankara ortak eylemi','DİSK, KESK, TMMOB, TTB (Evrensel, tek kaynak).']]
S.append(Tbl(rows,[0.17,0.35,0.48]))

S+=Sec('9','İL TABLOSU — 30 BÜYÜKŞEHİR')
S.append(Paragraph(f'Tabloda 30 büyükşehrin tamamı listelenmiştir. Dolu satırlar ({len(DOLU)}: '+', '.join(DOLU)+') bu haftaya ait kaynaklı yerel haberi bulunan illerdir; kaynak her satırda adlandırılmıştır. “Bulunamadı” satırları gelişme olmadığı anlamına gelmez; bu hafta kaynaklı haber tespit edilemediğini gösterir. Diğer 51 il için il bazlı kaynak taraması yapılmamıştır. Tekil kaynaklı ve başkan beyanına dayanan satırlar (İzmir, Denizli, Manisa, Bursa) öz-denetim notunda ayrıca belirtilmiştir.',small)); S.append(Spacer(1,4))
rows=[['İL','YEREL GÜNDEM','SİYASİ ANALİZ','İL POLİTİKA ÖNERİSİ','SÖYLEM / EYLEM']]+[row_dp(i) for i in ILLER]
S.append(Tbl(rows,[0.09,0.3,0.17,0.2,0.24]))

S+=Sec('10','X / FACEBOOK PAYLAŞIM SENARYOLARI')
S.append(Paragraph('Aşağıdaki metinler onay bekleyen taslaklardır; Genel Başkanlık onayı olmadan yayımlanmamalıdır.',small)); S.append(Spacer(1,4))
sc=[('Senaryo 1 — X (istihdam)','İşsizlik yüzde 8,1; genç işsizlik yüzde 14,1. Veri kırılımlarıyla yayımlansın, gençlere hedefli istihdam çerçevesi kurulsun.<br/>#GençİstihdamÇerçevesi #Demokratlar'),
('Senaryo 2 — X (fon)','Mağdurun hakkı da, şüphelinin hakkı da güvende olsun. İddia ile hüküm ayrı tutulsun; denetim kurumlarının sorumluluk zinciri açıklansın.<br/>#HukukDevleti #Demokratlar'),
('Senaryo 3 — Facebook (yerel temsil)','Rozet değişir, seçmenin iradesi ve hizmet takvimi açıklanır. Başkanvekili seçimlerinde gizli oy ve gözlemci güvencesi uygulamada da işlesin.<br/>#YerelDemokrasi #Demokratlar'),
('Senaryo 4 — X (basın)','Kayyım gerekçeli, süreli ve ölçülü olsun; haber almak soruşturma bahanesiyle daraltılmasın.<br/>#BasınÖzgürlüğü #Demokratlar'),
('Senaryo 5 — X (süreç)','Barış ve bütünleşme süreci kapsayıcı ve şeffaf kurulsun: çalışma usulü ve takvim önceden açıklansın.<br/>#KapsayıcıSüreç #DemokratMerkez')]
S.append(Tbl([[a,b] for a,b in sc],[0.22,0.78],head=False,firstcol=True))

S+=Sec('','ÖZ-DENETİM NOTU — KÜNYE, DAYANAKLAR VE İDDİA AYRIMI')
for x in [
'<b>Künye ve kapsam:</b> 47. hafta (16 – 22 Kasım 2026), 22 Kasım Pazar hazırlandı; kapsam bu haftanın gelişmeleridir. Hafta dışı haberler (örneğin 12 Kasım İBB ara kararı, Çerçioğlu beraati, Merkezefendi başkanvekili seçimi) kullanılmamıştır.',
'<b>Doğrulanamayanlar:</b> Erdoğan’ın Özel’e komisyon yanıtı (başlık bulundu, içerik okunamadı); Fidan’ın Brüksel toplantısının sonucu; YENİ Parti Anıtkabir ziyaretinin icrası; Zafer Gazetesi’nin COP31 iddiası (zayıf kaynak, kullanılmadı); AK Parti geçişlerinin tarihi (URL 18 Kasım, NTV/bianet 19 Kasım; 19 Kasım kullanıldı).',
'<b>Taraf ve tek kaynaklı kalemler:</b> İşgücü verisi (Capital.com.tr); bütçe açığı (Paraajansı); Kavcıoğlu haberi (NTV); İmamoğlu mektubu (Evrensel); Bursa eylem haberi ve CHP kurultay davası beraat bilgisi (Evrensel, konuşmacı beyanı); Tugay’ın beyanı (NTV, başkan beyanı); Merkezefendi Belediye Başkanı’nın cezaevi nakli tepkisi (Evrensel, kendi paylaşımı); Manisa soruşturması (Evrensel); Eyüpsultan tutuklaması (Evrensel); tahvil getirisi ve borsa kapanışı ağırlıklı olarak Bloomberg HT; fon ödeme rakamları hükümet beyanı.',
'<b>DP açıklamaları:</b> Doğrulanmış DP açıklaması bulunamadığından “DP POZİSYONU” satırları öneri taslağıdır; X verisi çekilmemiştir.',
f'<b>İl kapsamı:</b> 30 büyükşehrin tamamı listelendi, {len(DOLU)} ilde kaynaklı haber bulundu ({", ".join(DOLU)}); diğer 23 büyükşehirde bu hafta kaynaklı gelişme tespit edilemedi; 51 il için kaynak taraması yapılmamıştır, ekteki liste izleme içindir.']:
    S.append(Paragraph(f'{sym("•")} {x}',body)); S.append(Spacer(1,3))

S.append(PageBreak())
S.append(Paragraph('EK — 81 İL YEREL MEDYA İZLEME LİSTESİ',P('ek',fontName='C-B',fontSize=12,textColor=NAVY)))
S.append(Paragraph('Kaynak: “Türkiye Yerel Gazeteler ve Ajanslar” listesi (il başına üç yerel gazete). Ulusal ajanslar: AA (@anadoluajansi), ANKA (@ankahaber), DHA, İHA, THA. Bu hafta taranmamıştır; gelecek haftalarda il bölümlerinin kaynağı olacaktır.',small)); S.append(Spacer(1,4))
iller=list(K)[:81]
rows=[['İL','1','2','3']]+[[il]+(K[il]+['','',''])[:3] for il in iller]
S.append(Tbl(rows,[0.16,0.28,0.28,0.28]))

doc=SimpleDocTemplate(OUT,pagesize=letter,leftMargin=15*mm,rightMargin=15*mm,topMargin=14*mm,bottomMargin=18*mm,title='Demokrat Parti Haftalık Siyaset Planlama Raporu — 47. Hafta',author='Demokrat Parti')
doc.build(S,onFirstPage=footer,onLaterPages=footer)
print('ok')
