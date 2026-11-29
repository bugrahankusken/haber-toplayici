import json
K=json.load(open('/tmp/w9/build/kaynak.json'))
def papers(il): return ', '.join(K[il][:3])

ILLER=['Adana','Ankara','Antalya','Aydın','Balıkesir','Bursa','Denizli','Diyarbakır','Erzurum','Eskişehir','Gaziantep','Hatay','İstanbul','İzmir','Kahramanmaraş','Kayseri','Kocaeli','Konya','Malatya','Manisa','Mardin','Mersin','Muğla','Ordu','Sakarya','Samsun','Şanlıurfa','Tekirdağ','Trabzon','Van']

YOK='Bu hafta kaynaklı yerel gelişme bulunamadı'
# hafta dışı / tarihi doğrulanamayan haberler (satırda parantez içinde belirtilir)
NOT={
 'Ankara':'(ABB’ye ilişkin 19 Nisan 2026 tarihli haber hafta dışıdır, kullanılmadı)',
 'Aydın':'(Çerçioğlu’nun beraat haberi 12 Kasım tarihlidir, hafta dışıdır, kullanılmadı)',
 'Eskişehir':'(Ünlüce’nin 15 Ekim’deki TBB başkanvekilliği seçimi hafta dışıdır, kullanılmadı)',
 'Konya':'(COP31 tanıtım haberinin tarihi doğrulanamadı, kullanılmadı)',
 'Mersin':'(Seçer’in 6 Ekim’deki tutuklanması ve 13 Ekim’deki başkanvekili seçimi hafta dışıdır, kullanılmadı)',
 'Muğla':'(Ahmet Aras’ın 16 Ekim’deki CHP istifası hafta dışıdır, kullanılmadı)',
 'Van':'(Van kayyımının AVM satışı haberi 8 Kasım tarihlidir, hafta dışıdır, kullanılmadı)',
}

# Dolu iller: durum, gelişme (iki raporda ortak), tdv notu, dp analiz, dp öneri, dp söylem/eylem
D={}
D['İstanbul']=dict(
 durum='Endişe Verici',
 gel='İBB Meclisi’nin Kasım oturumunda İSKİ kapama-açma bedeli yüzde 19,72 (507 TL’den 607 TL), vidanjör hizmet bedeli yüzde 40,18 (1.807 TL’den 2.533 TL) artırıldı (1 Ocak 2027’den geçerli); örgün yükseköğrenim öğrencilerinin oturduğu konutlara su ve atıksu bedelinde yüzde 50 indirim ve 2027’de aylık otomatik su zammına yüzde 2 üst sınır kabul edildi (NTV, 19 Kasım). İSKİ ve İETT genel kurulları 2027 bütçelerini kabul etti (AA/Foreks, 18-19 Kasım). Eyüpsultan Belediyesi soruşturmasında Başkan Yardımcısı Çağdaş Can Elmalı tutuklandı (Evrensel, 20 Kasım; iddia). Beyoğlu Başkanvekili Sefer Karaahmetoğlu 16 Kasım’da CHP’den istifa etti, 19 Kasım’da AK Parti’ye katıldı (bianet, NTV). 17 Kasım’da Sözcü TV’ye TMSF kayyımı atandı (NTV). İBB davasının 12 Kasım ara kararı ve 11-12 Kasım ilçe bütçe oturumları hafta dışıdır, kullanılmadı.',
 tdv='Ücret artışlarının gerekçesi ve öğrenci indiriminin koşulları duyurulmalı; tutuklu ve kayyımlı süreçlerde hizmet sürekliliği ile masumiyet karinesi korunmalı.',
 dpa='Kent yönetimi aynı hafta içinde hizmet bedelleri, ilçe soruşturmaları ve parti geçişleri başlıklarında gündemde; yerel temsil sorusu büyüyor.',
 dpo='Bedel artışlarında gerekçe ve etki analizinin yayımlanması; öğrenci indirimi koşullarının sadeleştirilmesi; başkanvekili seçimlerinde gizli oy ve gözlemci güvencesinin uygulanması.',
 dps='Söylem: “Zam gerekçelendirilsin, temsil askıda kalmasın.” Eylem: İBB Meclisi karar özetlerini ve Beyoğlu, Eyüpsultan dosyalarını bilgi edinme yoluyla talep et.')
D['İzmir']=dict(
 durum='Kritik Takip',
 gel='Cemil Tugay 19 Kasım’da Türkiye Basın Federasyonu’nun “Anadolu Sohbetleri” programında AK Parti’de “çok iyi karşılandığını” söyledi; Tugay 7 Ekim’de AK Parti’ye katılmıştı ve NTV’ye göre İzmir Büyükşehir Belediyesi kentin tarihinde ilk kez AK Parti’li bir başkanla yönetiliyor (NTV, 19 Kasım; belediye başkanı beyanı, tek kaynak). Evrensel’in Bursa haberinde Tugay’ın CHP 38. Olağan Kurultay davasında beraat ettiği yazılıyor (tek kaynak, teyit edilmedi). 25 Kasım 2025 tarihli bir İzmir zam haberi geçen yıla aittir, kullanılmadı.',
 tdv='Parti geçişinin hizmet ve bütçe önceliklerine etkisi şeffaf izlenmeli; başkan beyanı tek kaynaklıdır.',
 dpa='Büyükşehir yönetiminin parti değiştirmesi İzmir’de siyasi dengeyi değiştiriyor; beyan düzeyindeki söylemin hizmet takvimine yansıması izlenmeli.',
 dpo='Büyükşehir yatırım ve bütçe takviminin kamuya açık yayımlanması; parti geçişi sonrası taahhütlerin ölçülebilir göstergelerle sunulması.',
 dps='Söylem: “Yönetim değişir, hizmet takvimi açıklanır.” Eylem: İzmir Büyükşehir 2027 bütçe ve yatırım programını talep et.')
D['Antalya']=dict(
 durum='Kritik Takip',
 gel='Antalya Büyükşehir Belediye Başkanvekili Büşra Özdemir (Muhittin Böcek’in tutuklanmasının ardından görevi devralmıştı) 18 Kasım’da CHP’den istifa etti, 19 Kasım’da AK Parti’ye katıldı; Korkuteli ve Demre belediye başkanları da katıldı (NTV, bianet, Cumhuriyet, 19 Kasım). Kentte 9 Kasım’da başlayan COP31, 22 Kasım’da genel bir uzlaşı metni kabul edilmeden sona erdi; AB ve Panama karar metnine itiraz etti (Kyunghyang Shinmun, IPS, 22 Kasım).',
 tdv='Başkanvekili seçimi sonrası geçişin seçmen iradesiyle ilişkisi tartışılmalı; COP31 sonrası kentte sivil toplum ve güvenlik düzenlemeleri açıklanmalı.',
 dpa='Büyükşehir yönetimi başkanvekili aşamasında parti değiştirdi; ev sahipliği süreci uluslararası görünürlük sağlarken siyasi temsil tartışmasını da öne çıkardı.',
 dpo='Başkanvekili seçimlerinde gizli oy ve gözlemci güvencesi; COP31 sonrası kent için yatırım ve sivil toplum katılımı takviminin açıklanması.',
 dps='Söylem: “Seçmenin iradesi askıda kalmasın.” Eylem: il teşkilatıyla Antalya Büyükşehir meclis kararlarını izle.')
D['Bursa']=dict(
 durum='Kritik Takip',
 gel='Bursa Emek ve Demokrasi Güçleri 19 Kasım’da Sözcü TV’ye kayyım atanmasını ve YENİ Parti Bursa İl Başkanı Nihat Yeşiltaş ile Osmangazi Belediye Başkanı Erkan Aydın’a verilen 2 yıl 1 ay hapis ve siyasi yasak cezasını protesto etti; DİSK, KESK, TMMOB ve TTB’nin 12 Aralık’ta Ankara’da ortak eylem yapacağı duyuruldu (Evrensel, 19 Kasım; eylemcilerin beyanları, tek kaynak; karar tarihi haberde yok).',
 tdv='Seçilmiş belediye başkanına yönelik karar gerekçeli ve istinaf yoluna açık olmalı; barışçıl toplanma hakkı korunmalı.',
 dpa='Osmangazi ilçesinde seçilmiş başkana yönelik hapis ve siyasi yasak kararı yerel temsil tartışmasını sürdürüyor; karar tarihi ve gerekçesi teyit edilmedi.',
 dpo='Siyasi yasak kararlarının gerekçeli yazılması ve istinaf sürecinin hızlı işlemesi; seçilmiş görevlerde temsilin sürekliliği için başkanvekili seçim güvencesi.',
 dps='Söylem: “Karar gerekçeli, temsil sürekli olsun.” Eylem: ilçe teşkilatıyla dava dosyasının kararını bilgi edinme yoluyla talep et.')
D['Denizli']=dict(
 durum='Endişe Verici',
 gel='Tutuklu Merkezefendi Belediye Başkanı Şeniz Doğan, X paylaşımına göre Antalya’daki Döşemealtı Cezaevi’ne nakledildi ve ailesinden ayrılmasına tepki gösterdi; yetkililerden yanıt haberde yok (Evrensel, 20 Kasım; başkan beyanı, tek kaynak). 12 Kasım’daki başkanvekili seçimi hafta dışıdır, kullanılmadı.',
 tdv='Tutuklu belediye başkanının aile görüşü ve savunma hakları korunmalı; masumiyet karinesi geçerlidir.',
 dpa='Merkezefendi’de seçilmiş başkanın tutukluluğu ve cezaevi nakli yerel temsil ve insan hakları başlıklarını birlikte gündeme getiriyor; beyan tek kaynaklıdır.',
 dpo='Tutuklu sanıkların aile ziyareti ve savunma hazırlığı koşullarının gerekçeli düzenlenmesi; ilçe hizmetlerinin sürekliliği için şeffaf bilgilendirme.',
 dps='Söylem: “Masumiyet karinesi geçerli.” Eylem: ilçe teşkilatıyla Adalet Bakanlığı’na bilgi edinme başvurusu.')
D['Tekirdağ']=dict(
 durum='Kritik Takip',
 gel='Tekirdağ Büyükşehir Belediye Başkanı Candan Yüceer (CHP’den seçilmişti, sonra YENİ Parti’ye geçmiş, 7 Kasım’da bu partiden istifa etmişti) 19 Kasım’da AK Parti’ye katıldı (NTV, bianet, Cumhuriyet, 19 Kasım).',
 tdv='Seçmenin tercih ettiği yönetim anlayışı ile parti geçişi arasındaki ilişki şeffaf biçimde tartışılmalı; hizmet takvimi açıklanmalı.',
 dpa='Büyükşehir başkanı CHP, ardından YENİ Parti sonrasında iktidar partisine geçti; siyasi denge ve hizmet sürekliliği izlenmeli.',
 dpo='Büyükşehir 2027 bütçe ve yatırım takviminin yayımlanması; geçiş sonrası taahhütlerin ölçülebilir olması.',
 dps='Söylem: “Rozet değişir, hesap verme değişmez.” Eylem: il teşkilatıyla Tekirdağ Büyükşehir meclis kararlarını izle.')
D['Manisa']=dict(
 durum='Kritik Takip',
 gel='Manisa Büyükşehir Belediyesi’ne yönelik GES soruşturmasında (GES kurulumlarında usulsüzlük ve araç bağışı talebi iddiası) eski Genel Sekreter Yardımcısı Oğuz Murat Pınar 20 Kasım’da tutuklandı; bir şüpheli ev hapsine, bir şüpheli adli kontrole alındı, altı kişi ifadeden sonra serbest bırakıldı (Evrensel, 20 Kasım; tek kaynak, iddia aşamasında).',
 tdv='İddialar yargılama aşamasındadır; masumiyet karinesi geçerlidir. Soruşturmanın kapsamı ve belediye hizmetlerine etkisi açıklanmalı.',
 dpa='Büyükşehir yönetimine yakın isimlere yönelik tutuklama yerel yönetimde güven sorusu doğuruyor; haber tek kaynaklıdır.',
 dpo='İhale ve enerji yatırımlarında karar ve ödeme kayıtlarının açık yayımlanması; soruşturmadan bağımsız denetim raporlarının kamuoyuna sunulması.',
 dps='Söylem: “İddia ile hüküm ayrı tutulur.” Eylem: Manisa Büyükşehir GES ihale dosyalarını bilgi edinme yoluyla talep et.')

def row_tdv(il):
    d=D.get(il)
    if d: return [il,d['durum'],d['gel'],d['tdv']+' İzle: '+papers(il)+'; AA, ANKA, DHA.']
    return [il,'—',YOK+(' '+NOT[il] if il in NOT else ''),'—']
def row_dp(il):
    d=D.get(il)
    if d: return [il,d['gel'],d['dpa'],d['dpo'],d['dps']+' Yerel medyayı izle: '+papers(il)+'.']
    return [il,YOK+(' '+NOT[il] if il in NOT else ''),'—','—','—']
DOLU=[i for i in ILLER if i in D]
assert len(ILLER)==30 and all(i in K for i in ILLER) and all(i in ILLER for i in D)
