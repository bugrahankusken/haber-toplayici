import json,sys
sys.path.insert(0,'/tmp/w9/build')
from common import *
from iller import *
from reportlab.platypus import *
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors

NAVY=colors.HexColor('#1B3A6B'); BOX=colors.HexColor('#EEF2FB'); GR=colors.HexColor('#C9D3EA')
HAFTA='47. HAFTA  |  16 – 22 Kasım 2026'
OUT='/tmp/w9/out/TDV_H47.pdf'
W=A4[0]-30*mm

body=P('b',alignment=TA_JUSTIFY); small=P('s',fontSize=8.3,leading=10.6,textColor=colors.HexColor('#444444'))
cell=P('c',fontSize=8.6,leading=10.8); cellb=P('cb',fontSize=8.6,leading=10.8,fontName='C-B')
hd=P('h',fontSize=8.6,leading=10.8,fontName='C-B',textColor=colors.white,alignment=TA_CENTER)
bar=P('bar',fontName='C-B',fontSize=12,leading=15,textColor=colors.white,alignment=TA_CENTER)
sub=P('sub',fontName='C-B',fontSize=10.5,leading=13,textColor=NAVY)
def Bar(t):
    tb=Table([[Paragraph(t,bar)]],colWidths=[W]); tb.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),NAVY),('TOPPADDING',(0,0),(-1,-1),6),('BOTTOMPADDING',(0,0),(-1,-1),6)]))
    return [CondPageBreak(38*mm),Spacer(1,6),tb,Spacer(1,5)]
def Box(t,style=body):
    tb=Table([[Paragraph(t,style)]],colWidths=[W]); tb.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),BOX),('LEFTPADDING',(0,0),(-1,-1),8),('RIGHTPADDING',(0,0),(-1,-1),8),('TOPPADDING',(0,0),(-1,-1),6),('BOTTOMPADDING',(0,0),(-1,-1),6)]))
    return tb
def Tbl(rows,widths,head=True,repeat=1):
    data=[[Paragraph(str(c),hd if (head and i==0) else cell) for c in r] for i,r in enumerate(rows)]
    tb=Table(data,colWidths=[w*W for w in widths],repeatRows=repeat if head else 0)
    st=[('GRID',(0,0),(-1,-1),0.4,GR),('VALIGN',(0,0),(-1,-1),'TOP'),('TOPPADDING',(0,0),(-1,-1),4),('BOTTOMPADDING',(0,0),(-1,-1),4)]
    if head: st.append(('BACKGROUND',(0,0),(-1,0),NAVY))
    for i in range(1,len(rows)):
        if i%2==0: st.append(('BACKGROUND',(0,i),(-1,i),colors.HexColor('#F6F8FD')))
    tb.setStyle(TableStyle(st)); return tb
def Head(n,t):
    return [CondPageBreak(45*mm),Paragraph(f'{sym("◆",NAVY)} {n}. {t}',sub),Spacer(1,3)]
def Item(g,a,t):
    return [Paragraph(f'<b>{sym("▶")} GÜNDEM</b> {g}',body),Spacer(1,2),Paragraph(f'<b>{sym("▶")} ANALİZ</b> {a}',body),Spacer(1,2),
            Paragraph(f'<b>{sym("▶")} TDV TUTUMU</b> {t}',body),Spacer(1,9)]

def footer(c,d):
    c.saveState(); c.setFont('C',7.8); c.setFillColor(colors.HexColor('#555555'))
    c.drawCentredString(A4[0]/2,12*mm,f'TÜRK DEMOKRASİ VAKFI (TDV)  |  Araştırma ve Analiz Birimi  |  {HAFTA.replace("  "," ")}  |  Sayfa {d.page}')
    c.restoreState()

S=[]
S.append(Image('/tmp/w9/build/tdv_logo.png',width=70*mm,height=70*mm*305/669,hAlign='CENTER'))
S.append(Paragraph('Haftalık Demokrasi Gündemi Raporu',P('t',fontName='C-B',fontSize=15,leading=19,textColor=NAVY,alignment=TA_CENTER)))
S.append(Spacer(1,4))
S.append(Paragraph('<i>Fon Soruşturması, Yerel Yönetimde Parti Geçişleri, Sözcü TV’ye Kayyım ve COP31’in Anlaşmasız Bitişi: Seçilmiş İradenin ve Basının Hukuki Güvenceleri</i>',P('st',fontSize=9.5,leading=12.5,alignment=TA_CENTER,textColor=colors.HexColor('#333333'))))
S.append(Spacer(1,8))
S.append(Box(f'<b>{HAFTA}</b>',P('hw',fontName='C-B',fontSize=12,alignment=TA_CENTER,textColor=NAVY)))
S.append(Spacer(1,4))
S.append(Box('Yayın: 47. hafta (16 – 22 Kasım 2026) · Kapsam: 16 – 22 Kasım 2026. Bu rapor 22 Kasım Pazar günü hazırlanmıştır; haftanın gelişmelerini esas alır, takvim 23 Kasım ve sonrasına bakar. İçerik web taramasından derlenmiştir; X/Apify çekimi yapılamamıştır. Yalnızca bu haftaya ait tarihli kaynaklar kullanılmış, hafta dışı haberler dışarıda bırakılmıştır. Tek kaynaklı, taraf kaynaklı ve ayrışan kalemler ek notlarda işaretlenmiştir.',small))

S+=Bar('BAŞKAN MESAJI — TDV GENEL BAŞKANI')
S.append(Box('<b>Değerli kamuoyu,</b><br/>Haftanın ortak sorusu, seçilmiş iradenin ve basının hukuki güvencelerinin ne kadar sağlam olduğuydu. 19 Kasım’da dokuz belediye başkanı ve başkanvekili AK Parti’ye katıldı; Resmî Gazete’de 20 Kasım’da yayımlanan yönetmelik değişikliği belediye meclisi başkan ve başkanvekili seçimlerine ilişkin usulü yeniden düzenledi. 17 Kasım’da Sözcü TV’nin bağlı olduğu şirkete TMSF kayyımı atandı ve dört kişi gözaltına alındı. Fon soruşturmasında Mustafa Yazıcı yurt dışı çıkış yasağı ve imza şartıyla adli kontrole alındı. TÜİK’in 18 Kasım’da açıkladığı işgücü verisine göre işsizlik oranı yüzde 8,1 oldu. 22 Kasım’da sona eren COP31, Antalya’da genel bir uzlaşı metni kabul edilmeden kapandı. TDV, bu dosyaların her birinde kimin haklı olduğunu değil, sürecin ölçülülüğünü, şeffaflığını ve gerekçelendirilmesini sorgular; masumiyet karinesi herkes için geçerlidir.'))

S+=Bar('HAFTALIK STRATEJİK ÖZET')
rows=[['#','BAŞLIK','GELİŞME','TDV EYLEMİ'],
['1','Dokuz belediye başkanı AK Parti’de; seçim usulü yönetmeliği','19 Kasım’da 9 başkan ve başkanvekili AK Parti’ye katıldı; 20 Kasım’da meclis başkanvekili seçim usulü değişti (Kaynak: NTV, bianet, 19-20 Kasım).','Seçmen iradesi ve gözlemci güvencesi (Öneri 1 ve 2).'],
['2','Sözcü TV’ye kayyım, 4 gözaltı','17 Kasım’da TMSF kayyımı; üç kişiye yurt dışı çıkış yasağı, bir kişiye ev hapsi (Kaynak: NTV, Evrensel, Diken, 17-18 Kasım).','Ölçülü tedbir ve haber alma hakkı (Öneri 3).'],
['3','Fon soruşturması','110 fonda ara ödeme; Mustafa Yazıcı adli kontrol; eski BDDK Başkanı hakkında soruşturma izni talebi (Kaynak: NTV, Bloomberg HT, 18-19 Kasım).','Mağdur hakkı, masumiyet karinesi (Öneri 4 ve 5).'],
['4','İşsizlik yüzde 8,1; konut satışları düşüşte','Temmuz–Eylül işgücü verisi ve Ekim konut satışları (yıllık yüzde 23,3 düşüş) (Kaynak: Capital.com.tr, NTV, 17-18 Kasım).','Veri şeffaflığı ve genç istihdamı (Öneri 6).'],
['5','COP31 anlaşmasız bitti; İzleme Komisyonu','Antalya’da uzlaşı metni çıkmadı (22 Kasım); Milli Dayanışma İzleme Komisyonu’na ana muhalefet katılmıyor (Kaynak: IPS, Kyunghyang Shinmun; NTV, 17-18 Kasım).','Katılımcı süreç tasarımı (Öneri 7).']]
S.append(Tbl(rows,[0.05,0.22,0.46,0.27]))

S.append(CondPageBreak(90*mm))
S+=Bar('DEMOKRASİ GÜNDEMİ: TÜRKİYE')
S+=Head(1,'Yerel yönetimde parti geçişleri ve meclis başkanvekili seçim usulü')
S+=Item('Erdoğan 19 Kasım’daki Genişletilmiş İl Başkanları Toplantısı’nda dokuz belediye başkanı ve başkanvekiline AK Parti rozeti taktı: Tekirdağ Büyükşehir Belediye Başkanı Candan Yüceer, Antalya Büyükşehir Belediye Başkanvekili Büşra Özdemir, Korkuteli’nden Saniye Caran, Demre’den Fahri Duran, Beyoğlu Başkanvekili Sefer Karaahmetoğlu, Tirebolu’dan Bülent Kara, Yumurtalık’tan Erdinç Altıok, Enez’den Özkan Günenç ve Karahallı’dan Ramazan Karakaya; NTV’ye göre 31 Mart 2024’ten bu yana AK Parti’ye geçen belediye başkanı sayısı 117 oldu, bianet’e göre AK Parti’li büyükşehir sayısı 12’den 17’ye, il belediyesi sayısı 12’den 14’e çıktı (Kaynak: NTV, bianet, Cumhuriyet, Evrensel, 19 Kasım; sayılar kaynaklara göre farklı yöntemle verilmiştir). Erdoğan yerel yönetim reformunu borçlanma, personel gider disiplini ve büyükşehir–ilçe görev ayrımı dahil beş başlıkta anlattı ve MHP ile istişare edileceğini söyledi. Resmî Gazete’nin 20 Kasım tarihli sayısında Çevre, Şehircilik ve İklim Değişikliği Bakanlığı’nın yönetmelik değişikliği yayımlandı: belediye meclisi başkan ve başkanvekili seçimlerinde basılı birleşik oy pusulası, mühür, en az iki kapalı kabin ve şeffaf sandık kullanılacak; adaylar oturumu yönetemeyecek, her parti ve bağımsızlar birer gözlemci görevlendirebilecek (Kaynak: bianet, 20 Kasım).',
 'Parti değiştirme, seçilmiş temsilcinin kişisel tercihi olarak hukuken serbesttir; tartışma, seçmenin tercihini yönetim değişikliğiyle ilişkilendiren siyasi bir sorudur. Yönetmelik değişikliği usul güvencelerini artıran unsurlar içeriyor (gizlilik, gözlemci, aday tarafsızlığı); ne amaçla ve hangi gerekçeyle yapıldığına ilişkin resmî açıklama ya da tepki bu taramada bulunamamıştır, yorum yapılmamıştır. Reform önerisi henüz bir metin olarak yayımlanmamıştır.',
 'TDV; seçilmiş görevlerin değişiminde seçmen iradesine saygıyı, başkanvekili seçimlerinde gizli oy ve gözlemci güvencesinin uygulamada işletilmesini ve yerel yönetim reformunun kamuoyu istişaresiyle hazırlanmasını istemektedir.')
S+=Head(2,'Sözcü TV’ye kayyım ve gözaltılar: ölçülü tedbir, haber alma hakkı')
S+=Item('İstanbul Cumhuriyet Başsavcılığı’nın soruşturması kapsamında Mega Ajans A.Ş.’ye İstanbul 4. Sulh Ceza Hâkimliği kararıyla TMSF kayyım olarak atandı; Sözcü TV ve sozcu.com.tr etkilendi, gazete etkilenmedi; MASAK raporuna dayanan iddialar ve FETÖ ile ilişkilendirme iddiası soruşturma aşamasındadır, hüküm değildir. Dört kişi (Funda Tuncer Sıdalı, Asım Akgül, İsmail Öz, Yonca Yücekaleli) gözaltına alındı; Sıdalı, Akgül ve Öz’e yurt dışı çıkış yasağı, Yücekaleli’ye ev hapsi getirildi (Kaynak: NTV, Evrensel, 17-18 Kasım). Avukat Ersan Barkın dosyanın Yargıtay tarafından daha önce suç oluşturmadığı yönünde onandığını söyledi (avukat beyanı, doğrulanmadı). DİSK Basın-İş ve TGS kararı eleştirdi (Kaynak: Diken, 17 Kasım); Bursa’da basın ve emek örgütleri 19 Kasım’da eylem yaptı, DİSK, KESK, TMMOB ve TTB 12 Aralık’ta Ankara’da ortak eylem duyurdu (Kaynak: Evrensel, 19 Kasım; tek kaynak).',
 'Yayın kuruluşuna kayyım atanması, mülkiyet hakkını ve ifade özgürlüğünü (AİHS md. 10, Ek 1 No’lu Protokol md. 1) birlikte ilgilendirir; ölçülülük ölçütü, tedbirin gerekçesi, süresi ve yayın bağımsızlığına etkisiyle değerlendirilir. Soruşturmanın iddia niteliği ve avukat beyanının doğrulanmamış olması nedeniyle bu raporda kuruluşun suçlu ya da suçsuz olduğuna ilişkin bir değerlendirme yapılmamıştır.',
 'TDV; kayyım ve yurt dışı çıkış yasağı gibi tedbirlerin gerekçeli, süreli ve ölçülü olmasını, gazetecilerin haber alma ve verme faaliyetinin soruşturma bahanesiyle daraltılmamasını ve masumiyet karinesinin korunmasını istemektedir.')
S+=Head(3,'Fon soruşturması: mağdur hakkı, iddia ile hüküm ayrımı')
S+=Item('Erdoğan AK Parti grup toplantısında 110 fonda 1 milyona kadar ara ödemenin tamamlandığını, 371 bin yatırımcıya toplam 161 milyar TL ödendiğini ve kamu kaynağı kullanılmadığını söyledi; Adalet Bakanı Akın Gürlek 75 kişinin gönüllü iade başvurusu yaptığını açıkladı; Erdoğan 19 Kasım’da fon meselesinde “en küçük bir taviz olmayacak” dedi (Kaynak: NTV, Bloomberg HT, Oksijen, 18-19 Kasım; rakamlar resmî beyandır). AK Parti Genel Başkan Yardımcısı Hayati Yazıcı’nın oğlu Mustafa Yazıcı 18 Kasım’da ifadeye çağrıldı; 19 Kasım’da yaklaşık altı saatlik ifadesinin ardından yurt dışı çıkış yasağı ve haftalık imza şartıyla adli kontrole alındı; Hayati Yazıcı “zerre şüphem yok” dedi (Kaynak: NTV, Bloomberg HT, memurlar.net, Foreks, 19 Kasım). Eski BDDK Başkanı Şahap Kavcıoğlu hakkında savcılık Hazine ve Maliye Bakanlığı’ndan soruşturma izni istedi, Bakan Şimşek ön inceleme için Teftiş Başkanlığı’nı görevlendirdi; iddialar kredi limitlerine ilişkindir ve iddia aşamasındadır (Kaynak: NTV, 18 Kasım; tek kaynak).',
 'Fon soruşturması, çok sayıda yatırımcının mülkiyet hakkı ile şüphelilerin masumiyet karinesini (AİHS md. 6/2) birlikte gündeme getiriyor. Kamu görevlilerine yönelik soruşturmada izin usulü, denetim kurumlarının sorumluluk zincirinin açıklanması bakımından önem taşıyor. Ödeme ve iade rakamları hükümetin beyanıdır, bağımsız bir kuruluşça teyit edilmemiştir.',
 'TDV; mağdurların hızlı ve eşit ödenmesini, soruşturmanın görev ve yetki ayrımı gözetilmeden, kimliğe bakılmaksızın yürütülmesini ve denetim kurumlarının sorumluluk zincirinin kamuoyuna açıklanmasını istemektedir.')
S+=Head(4,'İşsizlik yüzde 8,1, konut satışları düşüşte, güven endeksleri karışık')
S+=Item('TÜİK’in 18 Kasım’da yayımladığı Temmuz–Eylül işgücü verisine göre işsizlik oranı yüzde 8,1 (çeyreklik +0,1 puan, yıllık −0,3 puan), işsiz sayısı 2,87 milyon, istihdam 32,434 milyon (çeyreklik −62 bin), genç işsizlik yüzde 14,1 (genç kadın yüzde 21,3), atıl işgücü yüzde 30,9, işgücüne katılım yüzde 52,6 oldu (Kaynak: TÜİK verisini aktaran Capital.com.tr, 18 Kasım; tek kaynaktan alınmıştır). Ekim’de konut satışları 131.072 ile yıllık yüzde 23,3 düştü (ilk el 50.105, ikinci el 80.967); Konut Fiyat Endeksi yıllık yüzde 21,15 arttı (Kaynak: TÜİK; NTV, Diken, Paraajansı, 17 Kasım). Kasım tüketici güveni 86,8’e yükseldi (Ekim: 84,8; Kaynak: TÜİK, 20 Kasım); reel kesim güven endeksi 101,3, kapasite kullanım oranı yüzde 74,4 oldu ve 12 aylık yatırım beklentisi negatif kaldı (Kaynak: TCMB, Bloomberg HT, 20 Kasım). 19 Kasım’da gösterge 10 yıllık tahvil getirisi gün içinde yüzde 36,97 ile rekora çıktı, BIST 100 yüzde 2,36 düşüşle 11.131 puanda kapandı (Kaynak: Bloomberg HT, Oksijen; tek kaynak ağırlıklı).',
 'Veriler karışık bir tablo çiziyor: güven endekslerinde toparlanma, işgücü ve konut piyasasında zayıflama. Genç ve kadın işsizliği demokratik katılım açısından da önemlidir. Piyasa hareketinin nedenleri (fon soruşturması, yabancı satışı, TCMB’nin yıl sonu tahminini yüzde 29,5’e çekmesi) haber yorumlarına dayanır ve nedensellik bu raporda kesinleştirilmemiştir.',
 'TDV; işgücü verisinin alt kırılımlarının (genç, kadın, atıl işgücü) düzenli ve ayrıntılı yayımlanmasını ve istihdam politikalarının sivil toplumla istişareyle hazırlanmasını istemektedir.')
S+=Head(5,'İzleme Komisyonu ve siyasi zemin')
S+=Item('TBMM Başkanı Kurtulmuş, “Milli Dayanışma ve Toplumsal Bütünleşmenin Güçlendirilmesine Dair İzleme Komisyonu” için parti ziyaretleri yaptı; Özgür Özel (YENİ Parti) 18 Kasım’da “Biz bu işin içinde yokuz” dedi, İYİ Parti Genel Başkanı Dervişoğlu da üye vermeyeceklerini bildirdi; komisyon kuruluş aşamasındadır (Kaynak: NTV, 17-18 Kasım). İmamoğlu’nun “süreçle ilgili mektubu” 21 Kasım’da Evrensel’de yayımlandı: “iktidarı desteklemiyorum ama barışı destekliyorum”; kayyım, gazeteci tutuklamaları ve siyasi yasak eleştirisi yer alıyor (Kaynak: Evrensel, 21 Kasım; tek kaynak). İBB davasında 3. celse 12 Kasım’da (hafta dışı) tamamlanmış, tutukluluk incelemeleri 4 Aralık ve 30 Aralık’ta, sonraki duruşma 4 Ocak 2027’de yapılacaktır; bu hafta duruşma yoktur (Kaynak: Cumhuriyet).',
 'Komisyonun etkinliği, muhalefetin katılımına ve çalışma usulüne bağlıdır; katılmama kararı gerekçeleri tarafların beyanlarıdır. Mektup tek kaynaklıdır ve içeriğinin tamamı doğrulanmamıştır.',
 'TDV; barış ve toplumsal bütünleşme süreçlerinin kapsayıcı, şeffaf ve ölçülebilir bir takvimle yürütülmesini, hiçbir partinin tarafını tutmaksızın istemektedir.')

S+=Bar('DEMOKRASİ GÜNDEMİ: DÜNYA')
rows=[['BAŞLIK','ANALİZ','TÜRKİYE YANSIMASI'],
['COP31 Antalya anlaşmasız bitti','9-20 Kasım’da planlanan zirve süre uzatımıyla 22 Kasım’da uzlaşı metni olmadan sona erdi; AB ve Panama’nın itirazı nedeniyle kapsamlı karar çöktü, 3. taslakta fosil yakıt ifadesi çıkarıldı; Guterres “derinden hayal kırıklığına uğradım” dedi (Kaynak: IPS News, Kyunghyang Shinmun, 22 Kasım; NTV, 20 Kasım).','Başkanlığı Murat Kurum’un yaptığı zirvenin sonucu Türkiye’nin diplomatik görünürlüğünü ve iklim politikasını tartışmaya açıyor; Türkiye’nin elektrik payı hedefi (yüzde 35) metinde kaldı.'],
['Trump–Şi–Putin zirvesi (APEC, Shenzhen)','18-19 Kasım’da dört maddelik bildirge: nükleer savaş kazanılamaz, nükleer risk diyaloğu, BM reformu, rafine petrol arzı; ICC’ye ilişkin ifade yer aldı (Kaynak: NTV, Hürriyet Daily News, ABC, endeks24; metin dolaylı aktarımdır).','Büyük güçler arası denge Türkiye’nin enerji, güvenlik ve arabuluculuk gündemini etkiler.'],
['Ukrayna barışı ve İran gerilimi','FT’ye atfen Trump’ın Ukrayna barış anlaşmasını Ocak’tan önce istediği, “İran’a acelem yok” dediği bildirildi (Kaynak: Bloomberg HT başlıkları; tek kaynak, içerik okunmadı).','Karadeniz güvenliği ve bölgesel enerji hatları için dolaylı etki; gelişmeler izleniyor.'],
['Fidan’ın Brüksel ziyareti','16 Kasım’da AB Dış İlişkiler Konseyi kapsamında “Bölgelerarası Güvenlik ve Bağlantısallık” 2. Bakanlar Toplantısı’na katılması bekleniyordu (Kaynak: NTV, 15 Kasım; sonuç haberi okunmadı).','AB ile güvenlik ve bağlantısallık başlığı; sonuç teyit edilmeden yorumlanmadı.']]
S.append(Tbl(rows,[0.22,0.45,0.33]))

S+=Bar('TDV DEMOKRATİKLEŞME ÖNERİLERİ')
rows=[['#','KONU','DURUM','TDV ÖNERİSİ','REFERANS'],
['1','Başkanvekili seçim güvencesi','20 Kasım yönetmeliği: birleşik pusula, gözlemci','Yönetmelik uygulamasında gizli oy, kabin ve gözlemci güvencesi denetlenebilir biçimde işletilmeli; gerekçe kamuoyuyla paylaşılmalı.','Kaynak: bianet, 20 Kasım'],
['2','Parti geçişleri ve seçmen iradesi','19 Kasım: 9 başkan AK Parti’de','Yerel yönetim reformu taslağı yayımlanıp kamuoyu istişaresine açılmalı; geçiş sonrası hizmet takvimi açıklanmalı.','Anayasa md. 127 · Kaynak: NTV, bianet, 19 Kasım'],
['3','Yayın kuruluşuna kayyım','Mega Ajans A.Ş. (Sözcü TV) TMSF kayyımı','Kayyım kararının gerekçesi, süresi ve yayın bağımsızlığına etkisi açıklanmalı; yurt dışı çıkış yasağı tedbirleri gerekçeli ve süreli olmalı.','AİHS md. 10 · Kaynak: NTV, Evrensel, 17-18 Kasım'],
['4','Fon mağdurları','110 fonda ara ödeme; 161 milyar TL (beyan)','Ödeme ve iade verileri bağımsız denetimle doğrulanmalı; kamu denetim kurumlarının sorumluluk zinciri açıklanmalı.','AİHS Ek 1 No’lu Protokol md. 1, md. 6/2 · Kaynak: NTV, 18-19 Kasım'],
['5','Kamu görevlisi soruşturmasında izin usulü','Kavcıoğlu için soruşturma izni talebi (iddia)','İzin sürecinin süresi ve gerekçesi şeffaf ve makul olmalı; masumiyet karinesi korunmalı.','Kaynak: NTV, 18 Kasım; tek kaynak'],
['6','İşgücü verisi ve genç istihdamı','İşsizlik yüzde 8,1; genç işsizlik yüzde 14,1','Genç, kadın ve atıl işgücü kırılımları düzenli yayımlanmalı; istihdam politikaları sivil toplumla istişareyle hazırlanmalı.','Kaynak: Capital.com.tr (TÜİK), 18 Kasım'],
['7','İzleme Komisyonu','Ana muhalefet katılmıyor','Komisyonun çalışma usulü ve takvimi önceden açıklanmalı; katılımın kapsayıcılığı için tüm partilerle istişare sürdürülmeli.','Kaynak: NTV, 17-18 Kasım']]
S.append(Tbl(rows,[0.04,0.17,0.2,0.39,0.20]))
S.append(Spacer(1,6))
S.append(Paragraph('<b>ULUSLARARASI İÇİN ÖNERİLER</b>',sub)); S.append(Spacer(1,3))
for t in ['<b>Avrupa Konseyi / Venedik Komisyonu —</b> yerel seçim usulü değişiklikleri ve yerel özerklik konusunda Avrupa Yerel Yönetimler Özerklik Şartı çerçevesinde bir görüş talebinin gündeme alınması.',
 '<b>Medya özgürlüğü kuruluşları (OSCE RFoM, IPI, CPJ) —</b> Sözcü TV’ye ilişkin kayyım kararının ölçülülük açısından izlenmesi ve raporlanması.',
 '<b>COP31 —</b> zirvenin anlaşmasız bitmesinin ardından Türkiye’nin başkanlık dönemi çıktılarının sivil toplumla paylaşılması ve ulusal iklim hedeflerinin şeffaf biçimde izlenmesi.']:
    S.append(Paragraph(f'{sym("•")} {t}',body)); S.append(Spacer(1,3))

S+=Bar('HAFTALIK GÖREV PLANI (23 – 29 KASIM)')
rows=[['BİRİM','BU HAFTA ÖNERİLEN ÇALIŞMA'],
['Başkan','Yönetmelik ve parti geçişleri için tarafsız bir kurumsal değerlendirme notunu onaylamak; Sözcü TV kayyımı için ölçülülük çağrısının metnini onaylamak.'],
['Başkan Yardımcısı','Meclis başkanvekili seçimlerinde gözlemci güvencesinin uygulamasını izleyen bir bilgi notu hazırlamak; İzleme Komisyonu’na ilişkin gelişmeleri derlemek.'],
['Araştırma Birimi','Raporun 4. başlığındaki işgücü verilerini TÜİK bülteninden doğrulamak; fon ödeme rakamlarını resmî açıklamalarla karşılaştırmak.'],
['İletişim / Medya','Yönetmelik, kayyım ve işgücü verisi için üç soruluk bilgi kartı hazırlamak; rakamları yalnızca bu raporun ilgili başlıklarından almak.'],
['Hukuk Birimi','AİHS md. 10 ve Ek 1 No’lu Protokol md. 1 çerçevesinde kayyım için iki sayfalık not; yönetmelik değişikliğinin hukuki özeti.'],
['Uluslararası İlişkiler','Venedik Komisyonu ve medya özgürlüğü kuruluşlarına iletilecek bilgi notunun İngilizce taslağı; COP31 sonuç değerlendirmesi.'],
['Gençlik ve Dijital','Genç işsizliği verisini görselleştiren açık veri sayfası taslağı; COP31 sonrası gençlik katılımı içeriği.'],
['Proje ve Etkinlik','12 Aralık ortak eylemi ve 4 Aralık İBB tutukluluk incelemesi için gözlem planı; bölgesel basın özgürlüğü çalıştayı fikri.']]
S.append(Tbl(rows,[0.2,0.8]))

S+=Bar('SÖYLEM ÖNERİLERİ (3 TON)')
TH=[('Seçilmiş irade ve yerel yönetim',['Seçmen bir isme oy verir, rozet değişince oy el değiştirmez; irade askıda kalmasın.','Başkanvekili seçimlerinde gizli oy ve gözlemci güvencesi uygulamada da işletilmeli.','TDV; seçilmiş görevlerin değişiminde seçmen iradesine saygıyı ve şeffaf seçim güvencesini istemektedir.']),
('Basın özgürlüğü',['Haber yapmak soruşturulursa haber almak da suç sayılır; kayyım susturma aracı olmamalı.','Yayın kuruluşuna yönelik tedbirler gerekçeli, süreli ve ölçülü olmalı.','TDV; yayın kuruluşlarına yönelik tedbirlerde ölçülülüğün ve gerekçenin kamuoyuyla paylaşılmasını istemektedir.']),
('Hukuk devleti ve fon soruşturması',['Mağdurun parası da, şüphelinin hakkı da güvende olmalı; iddia ile hüküm karıştırılmasın.','Soruşturma kimin olursa olsun aynı kararlılıkla ve gerekçeli yürütülmeli.','TDV; mağdur hakkının ve masumiyet karinesinin birlikte korunmasını istemektedir.']),
('Ekonomi ve gençlik',['Genç işsizliği yüzde 14’ün üzerindeyken geleceğe güven de aşınır.','İstihdam politikaları genç ve kadın işsizliği kırılımlarıyla birlikte tartışılmalı.','TDV; işgücü verisinin alt kırılımlarının düzenli ve ayrıntılı yayımlanmasını istemektedir.'])]
for t,(a,b,c) in TH:
    S.append(KeepTogether([Paragraph(t,sub),Spacer(1,3),
      Paragraph(f'{sym("●","#C0242B")} <b>Sert</b> {a}',body),Spacer(1,2),Paragraph(f'{sym("●","#1B3A6B")} <b>Orta</b> {b}',body),Spacer(1,2),
      Paragraph(f'{sym("○","#555555")} <b>Kurumsal</b> {c}',body),Spacer(1,8)]))

S+=Bar('HAFTALIK SOSYAL MEDYA PLANI (23 – 29 KASIM)')
rows=[['GÜN','TÜRKÇE İÇERİK','İNGİLİZCE İÇERİK'],
['Pazartesi','Seçilmiş irade ve başkanvekili seçim güvencesi (bilgi kartı).','Local democracy: secret ballot and observers must be protected in council elections.'],
['Salı','Kayyım ve ölçülülük: yayın kuruluşları için gerekçe ve süre (kısa video).',''],
['Çarşamba','Fon mağdurları: ödeme verileri bağımsız doğrulansın.',''],
['Perşembe','İşgücü verisi: genç işsizliği kırılımı (bilgi kartı).','Youth unemployment at 14.1%: transparency in labour data matters.'],
['Cuma','COP31 sonrası: sivil toplumla çıktı paylaşımı çağrısı (kısa video).',''],
['Cumartesi','İzleme Komisyonu: kapsayıcı ve şeffaf süreç çağrısı.',''],
['Pazar','Haftanın özeti: bu hafta hangi soruyu sorduk?','Weekly wrap-up: three questions TDV asked this week.']]
S.append(Tbl(rows,[0.14,0.46,0.40]))
S.append(Paragraph('Haftalık asgari: 7 içerik, 2 video, 2 İngilizce paylaşım, 1 basın bildirisi (otomasyon betiğindeki kural).',small))

S+=Bar('ULUSLARARASI BASIN BİLDİRİSİ (TR / EN)')
S.append(Box('<b>Türkçe —</b> Türk Demokrasi Vakfı, 17 Kasım’da bir yayın kuruluşuna kayyım atanmasının ve 19 Kasım’da dokuz belediye başkanı ile başkanvekilinin parti değiştirmesinin ardından, tedbirlerin gerekçeli, süreli ve ölçülü olmasını; belediye meclisi başkan ve başkanvekili seçimlerinde gizli oy ve gözlemci güvencesinin uygulamada işletilmesini talep ediyor. Vakıf, fon soruşturmasında mağdur hakkının ve masumiyet karinesinin birlikte korunmasını ve COP31 sonrası sürecin sivil toplumla şeffaf biçimde paylaşılmasını istiyor.'))
S.append(Spacer(1,4))
S.append(Box('<b>English —</b> Following the appointment of a trustee to a media company on 17 November and the move of nine mayors and acting mayors to the governing party on 19 November, the Turkish Democracy Foundation calls for media-related measures to be reasoned, time-limited and proportionate, and for secret ballots and observer safeguards to be applied in practice in council elections. The Foundation also asks that victims’ rights and the presumption of innocence be protected together in the investment fund investigation, and that the post-COP31 process be shared transparently with civil society.'))

S+=Bar('HASSASİYET TARAMASI VE İDDİA AYRIMI')
S.append(Paragraph('<b>Hassasiyet taraması:</b> seçilmiş irade ve yerel yönetim (1. tema), basın (2. tema), hukuk devleti ve mülkiyet (3. tema), geçim ve istihdam (4. tema) ve barış süreci (5. tema) karşılık buldu. Toplanma ve örgütlenmede Bursa’daki 19 Kasım eylemi ve 12 Aralık için duyurulan ortak eylem not edildi; müdahale haberi bulunmadı.',body))
S.append(Spacer(1,4))
S.append(Paragraph('<b>Ayrışan ve tek kaynaklı kalemler:</b> TÜİK işgücü verisi Capital.com.tr aktarımıyla tek kaynaktan alınmıştır; tahvil getirisi ve altın fiyatı haberleri ağırlıklı olarak tek kaynaklıdır; fon ödeme rakamları resmî beyandır; Kavcıoğlu haberi (NTV) tek kaynaklıdır ve iddia niteliğindedir; Sözcü TV dosyasına ilişkin avukat beyanı doğrulanmamıştır; İmamoğlu mektubu ve Bursa eylem haberi (Evrensel) tek kaynaklıdır; İzleme Komisyonu açıklamaları tarafların beyanıdır. AK Parti’ye geçişlerin tarihi bir haber URL’sinde 18 Kasım, NTV ve bianet’te 19 Kasım olarak geçmektedir; 19 Kasım kullanılmıştır. Yerel tabloda tek kaynaklı veya belediye ya da başkan beyanına dayanan satırlar: İzmir (başkan beyanı, NTV), Denizli (başkanın kendi paylaşımı, Evrensel), Manisa (Evrensel), Bursa (eylemcilerin beyanı, Evrensel) ve İstanbul’daki Eyüpsultan kalemi (Evrensel). COP31 sonucu yabancı haber ajanslarına dayanır; Türkiye kaynaklı resmî açıklama okunamamıştır.',body))

S+=Bar('YEREL DEMOKRASİ GÖZLEMİ')
S.append(Paragraph(f'Skala (otomasyon betiği): Endişe Verici / Kritik Takip / Nötr / Olumlu Gelişme. Tabloda 30 büyükşehrin tamamı listelenmiştir; dolu satırlar ({len(DOLU)}: '+', '.join(DOLU)+') bu hafta kaynaklı yerel haber bulunabilen illerdir. “Bulunamadı” satırları gelişme olmadığı anlamına gelmez, bu hafta kaynaklı haber tespit edilemediğini gösterir. Diğer 51 il için il bazlı kaynak taraması yapılmamıştır. Hafta dışı haberler satırda belirtilmiş, kullanılmamıştır.',small)); S.append(Spacer(1,3))
rows=[['İL','DURUM','GELİŞME','TDV NOTU / YEREL MEDYAYI İZLE']]+[row_tdv(i) for i in ILLER]
S.append(Tbl(rows,[0.1,0.12,0.45,0.33]))

S+=Bar('ÖNÜMÜZDEKİ HAFTA TAKVİMİ')
rows=[['KONU','DETAY'],
['23-29 Kasım — fon soruşturması','Yeni ifade ve adli kontrol kararlarının izlenmesi; tarih bildirimi yok (haber aktarımları).'],
['Yılbaşından önce — emekli iyileştirmesi, hal yasası','Erdoğan tüm emekliler için iyileştirmeyi “sene başından önce” dedi; hal yasası teklifi yılbaşından önce bekleniyor (18 Kasım).'],
['4 Aralık — İBB tutukluluk incelemesi','4 Aralık ve 30 Aralık’ta; sonraki duruşma 4 Ocak 2027 (Cumhuriyet).'],
['10 Aralık — TCMB PPK toplantısı','CNN Türk’ün aktardığı 2026 PPK takvimine göre; Kasım enflasyonu Aralık başında (tarihi TÜİK takviminden teyit edilmeli).'],
['12 Aralık — Ankara ortak eylemi','DİSK, KESK, TMMOB, TTB (Evrensel, tek kaynak).']]
S.append(Tbl(rows,[0.4,0.6]))
S.append(Spacer(1,10))
S.append(Paragraph('Bu rapor Türk Demokrasi Vakfı’nın kurumsal değerlendirmesidir; hiçbir siyasi partinin söylemiyle özdeşleştirilmemelidir. Tüm soruşturma ve yargılama süreçlerinde masumiyet karinesi esastır.',P('ft',fontSize=8,leading=10,alignment=TA_CENTER,textColor=colors.HexColor('#555555'))))

doc=SimpleDocTemplate(OUT,pagesize=A4,leftMargin=15*mm,rightMargin=15*mm,topMargin=14*mm,bottomMargin=20*mm,title='TDV Haftalık Demokrasi Gündemi Raporu — 47. Hafta',author='TDV Araştırma ve Analiz Birimi')
doc.build(S,onFirstPage=footer,onLaterPages=footer)
print('ok')
