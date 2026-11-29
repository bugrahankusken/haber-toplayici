import json,sys
sys.path.insert(0,'/tmp/w9/build')
from common import *
from iller import *
from reportlab.platypus import *
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors

NAVY=colors.HexColor('#1B3A6B'); BOX=colors.HexColor('#EEF2FB'); GR=colors.HexColor('#C9D3EA')
HAFTA='48. HAFTA  |  23 – 29 Kasım 2026'
OUT='/tmp/w13/TDV_H48.pdf'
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
S.append(Paragraph('<i>Kararlar Kâğıtta, Tedbirler Sahada: Uygulanmayan Hüküm Hak Daraltır</i>',P('st',fontSize=9.5,leading=12.5,alignment=TA_CENTER,textColor=colors.HexColor('#333333'))))
S.append(Spacer(1,8))
S.append(Box(f'<b>{HAFTA}</b>',P('hw',fontName='C-B',fontSize=12,alignment=TA_CENTER,textColor=NAVY)))
S.append(Spacer(1,4))
S.append(Box('Yayın: 48. hafta (23 – 29 Kasım 2026) · Kapsam: kapanan hafta, 16 – 22 Kasım 2026. Rapor 22 Kasım Pazar günü tamamlanmış, 23 Kasım’da yayımlanmak üzere hazırlanmıştır. Uzayan dosyalarda daha eski tarihlere yalnızca bağlam için kısaca değinilmiştir. Tek kaynaklı ve kaynaklar arasında ayrışan bilgiler yöntem notlarında ayrıca gösterilmiştir.',small))

S+=Bar('BAŞKAN MESAJI — TDV GENEL BAŞKANI')
S.append(Box('<b>Değerli kamuoyu,</b><br/>Geride kalan hafta, hükmün yazılı hâli ile uygulanan hâli arasındaki mesafeyi yeniden gösterdi. Avrupa İnsan Hakları Mahkemesi, Anayasa Mahkemesi’nin iki ihlal kararına karşın tutulmayı sürdüren Hatay milletvekili Can Atalay için dört ayrı ihlal buldu. Bir haber sitesi elli günden uzun süredir tümüyle erişime kapalı ve Anayasa Mahkemesi’nin kararını bekliyor; bir televizyon kanalına ise kayyım atandı. YENİ Parti’nin cumhurbaşkanı adayı saydığı, görevden uzaklaştırılmış ve tutuklu İstanbul Büyükşehir Belediye Başkanı hakkında aynı hafta içinde kesinleşmemiş bir hapis cezası çıktı, diploma iptali ise kesinleşti. Diyarbakır’da yeni kurulan bir siyasi ittifakı hedef alan gözaltılarda avukat görüşmesi bir gün kısıtlandı; gözaltına alınanlar iki gün içinde serbest kaldı. Fon soruşturması da eski bir düzenleyici kurum başkanına kadar genişledi. Vakfımızın bu tabloya yönelttiği soru tektir: Bir hüküm ya da önlem kendi gerekçesinin sınırında mı kalıyor, yoksa başka bir hakkı sessizce mi eritiyor? Soru, muhatabın hangi partiden ya da kurumdan olduğuna bakılmaksızın aynı biçimde sorulmalıdır.'))

S+=Bar('HAFTALIK STRATEJİK ÖZET')
rows=[['#','BAŞLIK','GELİŞME','TDV EYLEMİ'],
['1','Fon soruşturması: 632 şüpheli, 44,58 milyar TL tahsilat','Adalet Bakanı 22 Kasım’da soruşturmanın son bilançosunu açıkladı (Kaynak: AA, 22 Kasım).','Sayı ve tahsilatta açıklık (Öneri 4).'],
['2','AİHM: Can Atalay’a dört ihlal','17 Kasım tarihli Daire kararı; tahliye ve Meclis’te göreve başlama talep edildi (Kaynak: Bianet, 17 Kasım).','AYM kararlarının uygulanması (Öneri 2).'],
['3','Basın: Sözcü TV’ye kayyım, T24’e erişim yasağı, iki tahliye','Sözcü TV 17 Kasım’da kayyıma devredildi; T24 29 Eylül’den beri kapalı (Kaynak: Evrensel, 17 Kasım ve 8 Kasım).','Kayyım ve erişim engelinde açıklık (Öneri 1).'],
['4','Seçilme hakkı: kesinleşmemiş ceza, kesinleşen diploma iptali, süren tutukluluk','18 Kasım’da kesinleşmemiş hapis cezası, 19 Kasım’da kesinleşen iptal kararı (Kaynak: NTV, 18 Kasım; Medyascope, 19 Kasım).','Tutuklu seçilmişler istatistiği (Öneri 3).'],
['5','Barış süreci ve örgütlenme','İmralı Heyeti 22 Kasım’da adaya gitti; HEVBENDÎ soruşturmasında avukat görüşmesi kısıtlanan 14 kişi 19 Kasım’a kadar serbest bırakıldı (Kaynak: Karar, 22 Kasım; Serbestiyet, 19 Kasım).','İzleme.']]
S.append(Tbl(rows,[0.05,0.22,0.46,0.27]))

S.append(CondPageBreak(90*mm))
S+=Bar('DEMOKRASİ GÖZLEMİ: TÜRKİYE'.replace('DEMOKRASİ GÖZLEMİ','DEMOKRASİ GÜNDEMİ'))
S+=Head(1,'Fon soruşturması: rakamlar büyürken usul güvencesi sabit kalmalı')
S+=Item('İstanbul Cumhuriyet Başsavcılığı’nın yatırım fonlarına ilişkin nitelikli dolandırıcılık, Sermaye Piyasası Kanunu’na aykırılık ve suç gelirlerini aklama iddialarını kapsayan soruşturmasında Adalet Bakanı Akın Gürlek 22 Kasım’da şüpheli sayısının 632’ye yükseldiğini, 91 şirkete kayyım atandığını, 85 kişiden 44,58 milyar TL geri alındığını bildirdi; tutuklu sayısı bu açıklamada yer almadı (Kaynak: AA, Diken, 22 Kasım). Aynı Bakan 17 Kasım’da 129 tutuklu demişti, basın o gün 136 tutuklu aktarmıştı (Kaynak: NTV, 17 ve 19 Kasım). Eski BDDK Başkanı Şahap Kavcıoğlu hakkında 18 Kasım’da soruşturma izni istendi, 19 Kasım’da yurt dışı çıkış yasağı kondu; Adil Varlık Yönetim Kurulu Başkan Vekili Mustafa Yazıcı için de aynı önlem alındı (Kaynak: NTV, Medyascope, Foreks).',
 'Dosyanın siyasi yakınlığa bakılmadan ilerlemesi beklenen asgari ölçüdür; asıl sınav dosyanın genişliği değil, her şüpheliye eşit usul güvencesinin tanınmasıdır. Bakan 18 Kasım’da cezaevlerinden de iade başvurusu geldiğini söyledi (Kaynak: AA, 18 Kasım); TMSF ise 9 Kasım’da gönüllü iadenin suçluluk anlamına gelmediğini belirtmişti. İadenin tutukluluk değerlendirmesinde de ölçüt olmadığının açıkça söylenmesi yerinde olur.',
 'TDV; şüphelinin kim olduğuna bakılmaksızın aynı tutukluluk ölçüsünün uygulanmasını ve yatırımcıya dönük işlemlerde aynı açıklığın gösterilmesini beklemektedir.')
S+=Head(2,'AİHM: Can Atalay kararı ve uygulanmayan AYM hükümleri')
S+=Item('AİHM İkinci Dairesi 17 Kasım’da Şerafettin Can Atalay/Türkiye kararında dört ayrı ihlal saptadı: AİHS md. 5/1 (milletvekili seçildikten sonra, AYM’nin iki ihlal kararına rağmen tutukluluğun sürmesi), md. 5/4 (etkili yargısal denetimin yokluğu), Ek 1 No’lu Protokol md. 3 (Meclis’te görev yapamama ve vekilliğin düşürülmesi) ve md. 18 (tutukluluğun örtülü amacı) (Kaynak: Bianet, Euronews, 17 Kasım). Md. 5/4 ihlali oybirliğiyle, diğerleri oy çokluğuyla bulundu; Mahkeme md. 46 uyarınca tahliyeyi, Meclis’te göreve başlamayı ve AYM kararlarının uygulanmasını sağlayacak genel önlemleri istedi, 32.500 avro manevi tazminata hükmetti.',
 'Daire kararı kesin değildir; taraflar üç ay içinde Büyük Daire’ye gönderme talep edebilir (AİHS md. 43–44). Yine de Anayasa md. 153/6, AYM kararlarını bütün organlar için bağlayıcı kılıyor; yani eksik olan bir kural değil, kuralın işletilmesidir. Md. 18 tespiti de bu nedenle ayrı bir ağırlık taşıyor.',
 'TDV; anayasal düzenin güvenilirliğinin en yüksek mahkemesinin kararlarına uyulmasıyla ölçüldüğünü vurgulamakta, bu kararların gecikmeden uygulanmasını beklemektedir.')
S+=Head(3,'Basın: kayyım yayına, erişim engeli siteye, beraat salona')
S+=Item('İstanbul 4. Sulh Ceza Hâkimliği 17 Kasım’da, sahibi Burak Akbay hakkındaki “FETÖ üyeliği” ve terör finansmanı soruşturması kapsamında Sözcü TV ile sozcu.com.tr’nin bağlı olduğu Mega Ajans’a TMSF’yi kayyım olarak atadı; Sözcü TV Yönetim Kurulu Başkanı Funda Tuncer Sıdalı dahil dört yöneticiye gözaltı kararı çıktı (Kaynak: Evrensel, 17 Kasım). BBC Türkçe 20 Kasım’da adliyeye sevk edildiklerini yazdı; sonuç doğrulanamadı. T24 sitesi 29 Eylül’den beri sulh ceza kararıyla tümüyle erişime kapalı ve AYM başvurusu karar bekliyor (Kaynak: Evrensel, 8 Kasım). İsmail Arı 29 günlük tutukluluğun ardından 19 Kasım’daki ilk duruşmada beraat etti; bir gün önce yeni bir soruşturmada ifadesi alınmıştı. Fatih Ergin 18 Kasım’da tahliye edildi (Kaynak: Medyascope, 18 ve 19 Kasım; Diken, 18 Kasım).',
 'CMK md. 133’e göre kayyım, şirketin faaliyeti içinde işlendiğinden kuvvetle şüphelenilen suçta maddi gerçeğin ortaya çıkarılması için şirket yönetimine atanır; Anayasa md. 28 ise basının sansürlenemeyeceğini zaten güvenceye bağlar. Eksik olan kural değil, önlemin yayın politikasına dokunmadığının gösterilmesidir. AİHM Ahmet Yıldırım/Türkiye (2012) kararında bir sitenin bütününe erişimin engellenmesini sıkı yasal çerçeve ve etkili yargısal denetim gerektiren ön sınırlama saymıştır. Akbay ve dört yönetici için masumiyet karinesi geçerlidir.',
 'TDV; şirket yönetimine atanan kayyımın ve erişim engelinin haber alma hakkını daraltmayacak biçimde, en dar ölçüde uygulanmasını istemektedir.')
S+=Head(4,'Seçilme hakkı: aynı kişi hakkında üç ayrı yargısal süreç')
S+=Item('Ankara 26. Asliye Ceza Mahkemesi 18 Kasım’da CHP’nin 2023 kurultayına ilişkin davada, aralarında görevden uzaklaştırılmış ve tutuklu İBB Başkanı Ekrem İmamoğlu’nun da bulunduğu 9 sanığa 2 yıl 1 ay hapis verdi, 3 sanığı beraat ettirdi ve TCK md. 53’ü uyguladı; karar istinafa açık olduğundan kesinleşmedi (Kaynak: NTV, Diken, 18 Kasım). Ertesi gün Danıştay 8. Dairesi itirazı reddetti ve İmamoğlu’nun diploma iptali idari yargıda kesinleşti (Kaynak: Medyascope, 19 Kasım). İmamoğlu, 21 Mayıs’taki mutlak butlan kararından sonra Özgür Özel’in genel başkan olduğu YENİ Parti’nin Eylül’den bu yana cumhurbaşkanı adayı olarak andığı isimdir (Kaynak: Evrensel, 27 Eylül).',
 'Üç süreç bir arada okunmalıdır: Anayasa md. 101 adaylık için yükseköğrenim şartı arıyor ve diploma iptali idari yargıda kesinleşti; kurultay hükmü kesinleşirse md. 76’daki bir yıl hapis sınırı seçilme yeterliliğini ortadan kaldıracak; tutukluluk ise siyasi faaliyeti fiilen sınırlıyor. AİHM Selahattin Demirtaş/Türkiye (No. 2) [BD] (2020) kararında bir muhalefet liderinin tutukluluğunu, milletvekilliği görevini fiilen engellediği için Ek 1 No’lu Protokol md. 3’ün, referandum ve cumhurbaşkanlığı seçimi kampanyaları sırasında çoğulculuğu bastırmaya yöneldiği için md. 5 ile birlikte md. 18’in ihlali saymıştır.',
 'TDV; kesinleşmiş hüküm olmadıkça seçilme hakkını fiilen ortadan kaldıran önlemlerden kaçınılmasını, tutukluluğun Anayasa md. 19 ve CMK md. 100’deki ölçülerle sınırlı tutulmasını ister ve sanıklar için masumiyet karinesinin sürdüğünü hatırlatır.')
S+=Head(5,'Barış süreci ve örgütlenme: görüşme sürüyor, yeni ittifaka soruşturma')
S+=Item('DEM Parti İmralı Heyeti 22 Kasım’da İmralı’ya gitti; İYİ Parti 17, YENİ Parti 18 Kasım’da İzleme Komisyonu’na üye vermeyeceğini duyurdu (Kaynak: Karar, 22 Kasım; NTV, 18 Kasım). Diyarbakır Cumhuriyet Başsavcılığı’nın yeni kurulan Kürdistan Ulusal İttifakı’na (HEVBENDÎ) yönelik TCK md. 302 soruşturmasında 17 Kasım’da gözaltına alınan 14 kişinin avukatla görüşme hakkı 24 saat kısıtlandı; Bayram Bozyel ve Hasan Dağtekin dahil hepsi 19 Kasım sabahına dek serbest bırakıldı (Kaynak: Rudaw, 17 Kasım; Serbestiyet, 19 Kasım). Aynı gün İzmir’de ÇHD İzmir Şube Sekreteri ve bir avukatın da aralarında bulunduğu dernek üyeleri gözaltına alındı (Kaynak: soL, 17 Kasım).',
 'Bir barış mekanizmasının meşruiyeti hem siyasi yelpazenin genişliğiyle hem de barışçıl örgütlenmeye tanıdığı alanla artar. Avukata erişimin ilk 24 saat kısıtlanması AİHS md. 6/3-c, yeni bir ittifakın kuruluşunun ceza soruşturmasına konu olması ise md. 11 bakımından izlenmelidir. Serbest bırakılma soruşturmayı sona erdirmediği için masumiyet karinesi sürmektedir.',
 'TDV; kalıcı barışın en geniş siyasi katılım ile barışçıl örgütlenme özgürlüğünü birlikte gerektirdiğini not eder ve savunma hakkına getirilen kısıtlamaların gerekçesinin açıklanmasını ister.')

S+=Bar('DEMOKRASİ GÜNDEMİ: DÜNYA')
rows=[['BAŞLIK','ANALİZ','TÜRKİYE YANSIMASI'],
['Suriye: fakülteler Halep’e devredildi, İsrail uyarısı','21 Kasım tarihli Resmî Gazete’de (sayı 33437) yayımlanan 12016 sayılı Cumhurbaşkanı Kararı ile Türk üniversitelerinin Suriye’deki 6 birimi kapatıldı; Gaziantep Üniversitesi birimleri Halep Üniversitesi’ne devredildi (Kaynak: Euronews, Karar, 22 Kasım). Dışişleri Bakanı Hakan Fidan 21 Kasım’da İsrail’in Dürzi meselesini gerekçe göstererek Suriye’ye harekât planladığı yönünde bir senaryo olduğunu söyledi (Kaynak: Artı Gerçek, 21 Kasım).','Devir sürecinde öğrencilerin diploma ve kayıt güvencesinin net biçimde düzenlenmesi, eğitim hakkının sınır ötesindeki sürekliliği için belirleyicidir.'],
['COP31 Antalya: ortak karar metni çıkmadan kapandı','20 Kasım’da bitmesi öngörülen zirve iki günü aşan uzatmayla 22 Kasım’da sona erdi; basında tarihin en uzun iklim zirvesi diye anıldı. Fosil yakıtlardan söz etmeyen çerçeve karar metni, AB, Norveç, Panama, Vanuatu ve Marshall Adaları’nın da aralarında bulunduğu ülkelerin itirazıyla kabul edilmedi (Kaynak: Euronews, İklim Haber, 22 Kasım). COP31 Başkanı Bakan Murat Kurum kapanışta “Bu metin üzerinde bir mutabakat sağlanamadığını anlıyorum. Bu nedenle, söz konusu kararlar kabul edilmemiştir” dedi (Kaynak: Aposto, 22 Kasım).','Ev sahibi Türkiye’nin uzlaşının neden sağlanamadığını müzakere kayıtlarıyla anlatması, sonraki uluslararası toplantılardaki itibarını belirleyecek.']]
S.append(Tbl(rows,[0.22,0.45,0.33]))

S+=Bar('TDV DEMOKRATİKLEŞME ÖNERİLERİ')
rows=[['#','KONU','DURUM','TDV ÖNERİSİ','REFERANS'],
['1','Fon dosyasında sayı ve tahsilat şeffaflığı','22 Kasım açıklamasında tutuklu sayısı yok','Adalet Bakanlığı, CMK md. 157’deki gizlilik ilkesinin elverdiği ölçüde tutuklu, adli kontrollü ve aranan sayılarını tarih kırılımıyla duyurmalı; TMSF ve SPK, iade hesaplarında toplanan tutarı fon bazında dökmeli ve yatırımcıya ödeme takvimini açıklamalı.','AİHS Md. 5, 6/2 · Ek 1 No’lu Protokol Md. 1 · CMK md. 157 · Kaynak: AA, Diken, 22 Kasım; SPK duyurusu, 1 Ekim; TMSF duyurusu, 9 Kasım'],
['2','AYM ve AİHM kararlarının uygulanması','Atalay, iki AYM ve bir AİHM ihlal kararına rağmen cezaevinde','Hükümet, Atalay kararı için Büyük Daire’ye gönderme isteyip istemeyeceğini açıklamalı; TBMM Başkanlığı, Mahkeme’nin Meclis’te göreve başlama yönündeki önlemi için yapacağı işlemi duyurmalı; Adalet Bakanlığı, AYM ihlal kararlarının ardından yapılan yeniden yargılamaların sayı ve sonuçlarını yıllık yayımlamalı.','AİHS Md. 5, 18, 46 · Ek 1 No’lu Protokol Md. 3 · Anayasa md. 90/5, 153/6 · 6216 s. K. md. 50 · Kaynak: Bianet, 17 Kasım'],
['3','Kayyım ve erişim engelinde açıklık','Sözcü TV kayyımda, T24 erişime kapalı','TMSF, Sözcü TV kayyım heyetinin yayın içeriğine ilişkin kararlarını kamuoyuyla paylaşmalı; Adalet Bakanlığı, CMK md. 133 kapsamında kayyım atanan medya kuruluşlarının ve bir sitenin tamamına getirilen erişim engellerinin sayısını adli istatistikte ayrı kalem olarak göstermeli.','AİHS Md. 10 · Anayasa md. 26, 28, 90/5 · Ahmet Yıldırım/Türkiye (2012) · Kaynak: Evrensel, 17 Kasım ve 8 Kasım'],
['4','Tutuklu seçilmişler istatistiği','İBB ve Bolu başkanları tutuklu','Adalet Bakanlığı, tutuklu yargılanan belediye başkanı ve yardımcılarının sayısını ile tutukluluk sürelerini adli istatistikte ayrı göstermeli; TBMM, Türkiye Belediyeler Birliği Encümeni’nin 18 Kasım’da TBMM Başkanı’na verdiği, CMK md. 100’de değişiklik öneren tutuksuz yargılama dosyasını ilgili komisyonda görüşmeye açmalı.','AİHS Md. 5 · Ek 1 No’lu Protokol Md. 3 · CMK md. 100, 101/2 · Kaynak: TBMM, 18 Kasım; Yeniçağ, 19 Kasım']]
S.append(Tbl(rows,[0.04,0.17,0.2,0.39,0.20]))
S.append(Spacer(1,6))
S.append(Paragraph('<b>ULUSLARARASI İÇİN ÖNERİLER</b>',sub)); S.append(Spacer(1,3))
for t in ['<b>Gazetecilik örgütleri —</b> Sözcü TV ve T24 dosyaları, Avrupa Konseyi Gazetecilerin Korunması Platformu’nun ortak kuruluşları IPI, EFJ ve CPJ’ye iletilmeli; uyarı yayımlanırsa devletin yanıtı izlenmeli.',
 '<b>Avrupa Konseyi Bakanlar Komitesi —</b> Atalay kararı kesinleştiğinde, karar icrasını denetleme kurallarının Kural 9/2’si uyarınca sivil toplum kuruluşlarına açık yoldan AYM kararlarının uygulanmasına dair belgeli bir bildirim sunulmalı; hazırlıkta Kavala dosyasının ele alınacağı 1–3 Aralık toplantısının kararları da izlenmeli.']:
    S.append(Paragraph(f'{sym("•")} {t}',body)); S.append(Spacer(1,3))

S+=Bar('KOMİSYONLARA HAFTALIK ÖNERİLER')
rows=[['KOMİSYON','BU HAFTA ÖNERİLEN ÇALIŞMA'],
['Hukuk ve Uyum','Teşkilatlanma Komisyonu’nun bilgi sorumluları için kişisel veri ve doğrulama protokolü yazılmalı: şüphelilerde yalnız baş harf, her bilgide kaynak ve tarih kaydı, teyitsiz bilginin merkeze “iddia” etiketiyle iletilmesi. Protokol, bilgi akışı başlamadan onaylanmalı.'],
['Medya ve İletişim','“Kesinleşmiş ve kesinleşmemiş karar” ayrımını bu haftanın üç örneğiyle anlatan bir bilgi kartı hazırlanmalı: istinafa açık kurultay hükmü, Büyük Daire yolu açık Atalay kararı, idari yargıda kesinleşen diploma iptali. Kart yalnız bu raporun 2. ve 4. başlığındaki olgulara dayanmalı, kişi hakkında yargı içermemeli.'],
['Strateji ve Diplomasi','Uluslararası öneri 1 için Atalay kararının dört ihlalini ve md. 46 önlemlerini özetleyen iki sayfalık Türkçe not 4 Aralık’a kadar yazılmalı; 1–3 Aralık Bakanlar Komitesi kararlarıyla güncellenip karar kesinleştiğinde sunulacak bildirimin taslağı olarak kullanılmalı.'],
['Teşkilatlanma','Yerel gözlemdeki Antalya ve Bolu satırları için bu illerdeki üye ve gönüllülerden birer bilgi sorumlusu belirlenmeli; Kepez gözaltılarının ve Bolu davasının adliye sonuçlarını yalnızca resmî ya da basına yansımış bilgiye dayanarak haftalık iletmeli.'],
['Organizasyon','24 Kasım’daki Ozan Cırık duruşmasının mahkeme adı ve saati MLSA takviminden doğrulanırsa, iki kişilik izleyici ekibinin ulaşım ve saat planı 23 Kasım akşamına kadar çıkarılmalı; ekip duruşmanın süresini ve kararını tek sayfalık formda tutmalı.'],
['Sosyal Etki','25 Kasım Kadına Yönelik Şiddete Karşı Uluslararası Mücadele Günü için bir kadın dayanışma örgütüyle ortak ziyaret ya da söyleşi 24 Kasım’a kadar netleşmeli; etkinlik, Ekim ayı KCDP verilerine dayanan kısa bir bilgilendirmeyle desteklenmeli.']]
S.append(Tbl(rows,[0.2,0.8]))

S+=Bar('SÖYLEM ÖNERİLERİ (3 TON)')
TH=[('Yüksek mahkeme kararlarına uyum',['İki AYM ve bir AİHM kararından sonra uygulanmayan hüküm, hukuk devletinin kendi imzasını tanımaması demektir.','Bir kararı tartışmak serbesttir; uygulamak ise anayasal bir yükümlülüktür.','TDV; Anayasa md. 153/6’nın öngördüğü bağlayıcılığın her dosyada istisnasız işletilmesini bekler.']),
('Yayın kuruluşuna kayyım ve erişim engeli',['Kayyım ekranın diline, erişim engeli bir sitenin varlığına karar vermeye başlarsa önlem amacını aşmış olur.','Bir şirketin hesaplarını korumak ya da tek bir içeriği kaldırmak, haber odasını susturmayı gerektirmez.','TDV; Anayasa md. 28’deki sansür yasağının kayyım ve erişim engeli kararlarında da açıkça gözetilmesini bekler.'])]
for t,(a,b,c) in TH:
    S.append(KeepTogether([Paragraph(t,sub),Spacer(1,3),
      Paragraph(f'{sym("●","#C0242B")} <b>Sert</b> {a}',body),Spacer(1,2),Paragraph(f'{sym("●","#1B3A6B")} <b>Orta</b> {b}',body),Spacer(1,2),
      Paragraph(f'{sym("○","#555555")} <b>Kurumsal</b> {c}',body),Spacer(1,8)]))

S+=Bar('HASSASİYET TARAMASI VE İDDİA AYRIMI')
S.append(Paragraph('<b>Yöntem ve kaynak notları:</b> Altı hassasiyet başlığının tamamı gövdede yer buldu. Hak lehine gelişmeler: İsmail Arı’nın beraati, Fatih Ergin’in tahliyesi ve HEVBENDÎ soruşturmasında gözaltına alınan 14 kişinin serbest kalması. Masumiyet karinesi muhalefet belediyelerine ve fon dosyasında soruşturulan eski kamu yöneticilerine aynı ölçüyle uygulandı. Sarıgül fezlekesi, HGS icra soruşturması ve soL’a erişim engeli bu hafta gövdeye alınmadı, izlenmektedir.',body))
S.append(Spacer(1,4))
S.append(Paragraph('<b>Tek kaynaklı ve ayrışan kalemler:</b> Sözcü yöneticilerinin adliyeye sevki yalnızca BBC Türkçe’ye dayanıyor. Önceki FETÖ davasında Sözcü gazetecileri 5 Mart 2025’te beraat etti; Akbay’ın dosyası ayrıldı ve hakkında 17 Ocak 2025’te yakalama kararı verildi (soL; Evrensel). HEVBENDÎ’de Rudaw 9 isim, Serbestiyet toplam 14 kişi veriyor. Kurultay davasında suç tanımı kaynaklarda farklı geçiyor; karar metni görülmedi.',body))
S.append(Spacer(1,4))
S.append(Paragraph('Bu hafta dört kritik dosya işlendiği için rapor olağan uzunluğun üzerindedir.',small))

S+=Bar('YEREL DEMOKRASİ GÖZLEMİ')
S.append(Paragraph('Skala: Kritik (seçilmiş temsilci tutuklu ya da görevden uzak) · Endişe (hak kullanımına aktif baskı) · Takipte (izlenen dosya) · Olumlu (hak lehine adım).',small)); S.append(Spacer(1,3))
rows=[['İL','DURUM','GELİŞME','TDV NOTU'],
['İstanbul','Kritik','Görevden uzaklaştırılan İBB Başkanı tutuklu; görevden uzaklaştırılan Eyüpsultan Başkanı Mithat Bülent Özmen 6 Ekim’den beri tutuklu (Euronews, 6 Ekim); Sözcü TV kayyımda.','İBB davası 4 Ocak 2027’de sürecek (NTV, 12 Kasım).'],
['Bolu','Kritik','Görevden uzaklaştırılan Başkan Tanju Özcan irtikap dosyasında 2 Mart’tan beri tutuklu (Medyascope, 2 Mart). 21 Kasım’da ihale davasında tahliye kararı çıktı; ancak irtikap dosyasında 20 Ekim’de verilen, kesinleşmemiş mahkûmiyet nedeniyle cezaevinde kalıyor (Cumhuriyet, 21 Kasım).','İhale davası 22 Mart 2027’de sürecek (Diken, 21 Kasım).'],
['Antalya','Takipte','22 Kasım’daki Kepez Belediyesi soruşturmasında eski başkan ve müdürler dahil 20 kişi gözaltına alındı; görevdeki Başkan Mesut Kocagöz şüpheliler arasında değil (Hürriyet, Diken). 19 Kasım’da CHP’den istifa eden Büyükşehir Başkanvekili Büşra Özdemir ve Demre Başkanı Fahri Duran ile daha önce CHP’den ayrılıp bağımsız kalan Korkuteli Başkanı Saniye Caran AK Parti’ye katıldı (DHA, 19 Kasım).','Gözaltıların adliye sonucu izlenecek.']]
S.append(Tbl(rows,[0.1,0.12,0.5,0.28]))

S+=Bar('ÖNÜMÜZDEKİ HAFTA TAKVİMİ')
rows=[['KONU','DETAY'],
['23 Kasım — Kabine toplantısı','Gündemde emekli düzenlemesi, fon soruşturması ve Terörsüz Türkiye süreci var (NTV, 22 Kasım).'],
['23–27 Kasım — Plan ve Bütçe Komisyonu','Komisyon aşaması 27 Kasım’da biter; o gün Cumhurbaşkanlığı bütçesiyle birlikte TMSF Sayıştay raporu görüşülecek (TBMM çalışma takvimi; NTV, 22 Kasım).'],
['24 Kasım — Ozan Cırık duruşması','Sendika.Org çalışanı hâkim karşısına çıkacak; mahkeme ve suçlama yalnızca Sendika.Org’un 20 Kasım duyurusuna dayanıyor.'],
['25 Kasım — Kadına Yönelik Şiddete Karşı Uluslararası Mücadele Günü','Kadın örgütleri illerde eylem çağrısı yaptı; Ekim’de 20 kadın öldürüldü, 39 kadının ölümü şüpheli bulundu (KCDP, 6 Kasım).']]
S.append(Tbl(rows,[0.4,0.6]))
S.append(Spacer(1,10))
S.append(Paragraph('Bu rapor Türk Demokrasi Vakfı’nın kurumsal değerlendirmesidir; hiçbir siyasi partinin söylemiyle özdeşleştirilmemelidir. Tüm soruşturma ve yargılama süreçlerinde masumiyet karinesi esastır.',small))

doc=SimpleDocTemplate(OUT,pagesize=A4,leftMargin=15*mm,rightMargin=15*mm,topMargin=14*mm,bottomMargin=20*mm,title='TDV Haftalık Demokrasi Gündemi Raporu — 48. Hafta',author='TDV Araştırma ve Analiz Birimi')
doc.build(S,onFirstPage=footer,onLaterPages=footer)
print('ok')
