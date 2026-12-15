# DRR031244: FASTQ verisini terminalde inceleme

Komutları depo kök dizininde çalıştırın. Ham dosyalar `data/raw/` altında kalır;
üretilen özetler `results/` altına yazılır. Veri kaynağı:
[ENA DRR031244](https://www.ebi.ac.uk/ena/browser/view/DRR031244).

ENA metaverisine göre bu çalışma, Japonya'da nehir suyundan izole edilmiş
*Escherichia coli* KKo001 örneğine aittir. Çalışma erişimi `PRJDB3552`, örnek
erişimi `SAMD00027196`, koşu erişimi `DRR031244` olarak kayıtlıdır. Dizileme
stratejisi genomik DNA için WGS, cihaz Illumina MiSeq, düzen `PAIRED` olarak
bildirilmiştir. `R1` ve `R2` bir genin iki dizisi değil, aynı DNA parçalarının
iki ucundan elde edilen çok sayıda kısa okumadır. Herhangi bir okumanın tam
olarak hangi gen veya genom bölgesinden geldiği, referans genoma hizalama
yapılmadan söylenemez. [ENA örnek kaydı](https://www.ebi.ac.uk/ena/browser/view/SAMD00027196).

Ekzon ve CDS bölgeleriyle ilgili veri sınırları için
[gen bölgeleri raporuna](gene-regions-report.md), tamamlanan referansa
hizalama ve CDS kapsamı için [hizalama raporuna](alignment-report.md) bakın.

`analysis.py`, `fastq_summary.sh` dosyasındaki Linux komutlarını çalıştırır.
Sonuçları terminale yazdırır ve `results/fastq_summary.tsv` dosyasına kaydeder:

```bash
python3 data-analysis/analysis.py
```

Analizin asıl adımları Linux komutlarıyla yapılır. Sanal ortam, aşağıdaki
standart komutlar için gerekli değildir. `analysis.py` içindeki CSV ve PCA
fonksiyonları bu FASTQ akışında çağrılmaz; bunlar için önce ayrı bir özellik
tablosu oluşturulmalıdır.

## 1. Dosyaları ve bütünlüğünü kontrol et

```bash
ls -lh data/raw/DRR031244_*.fastq.gz
file data/raw/DRR031244_*.fastq.gz
gzip -t data/raw/DRR031244_1.fastq.gz data/raw/DRR031244_2.fastq.gz
```

`gzip -t` sessizce ve sıfır çıkış koduyla tamamlanırsa iki gzip akışı da
okunabilmiştir. Bu kontrol, arşivin MD5 özetiyle karşılaştırma yapmaz.

## 2. FASTQ kaydını gör

```bash
gzip -dc data/raw/DRR031244_1.fastq.gz | head -n 8
```

Her okuma dört satırdır: `@` ile başlayan kimlik, baz dizisi, `+` satırı ve
kalite karakterleri. `head` akışı erken kapattığı için bazı kabuklarda
`broken pipe` mesajı görülebilir; bu dosyanın bozuk olduğu anlamına gelmez.

## 3. Okumaları ve bazları say

```bash
mkdir -p results
for f in data/raw/DRR031244_*.fastq.gz; do
  gzip -dc "$f" | awk -v file="$(basename "$f")" '
    NR % 4 == 2 { reads++; bases += length($0) }
    END {
      if (NR % 4 != 0) { print "Eksik FASTQ kaydı: " file > "/dev/stderr"; exit 1 }
      printf "%s\t%d\t%d\t%.1f\n", file, reads, bases, reads ? bases / reads : 0
    }'
done | tee results/fastq_summary.tsv
```

Sütunlar sırasıyla dosya adı, okuma sayısı, toplam baz ve ortalama okuma
uzunluğudur. Eşlenmiş R1 ve R2 dosyalarının okuma sayıları aynı olmalıdır.
Bu dört satırlı kayıt sayımı, tüm FASTQ kurallarını doğrulamaz.

## 4. Basit baz bileşimini hesapla

```bash
gzip -dc data/raw/DRR031244_1.fastq.gz | awk '
  NR % 4 == 2 {
    seq = toupper($0)
    bases += length(seq)
    gc += gsub(/[GC]/, "", seq)
  }
  END { printf "R1 GC: %.2f%%\n", bases ? 100 * gc / bases : 0 }'
```

Bu hesap, toplam karakter sayısını payda alır; `N` bazları da paydaya girer.
Kalite değerlendirmesi için daha sonra FastQC kullanılabilir.

## 5. Seaborn ile görselleştir

Depo kök dizininden, `.venv` etkinken:

```bash
python data-analysis/analysis.py
python data-analysis/plot_fastq.py
```

İlk komut güncel `results/fastq_summary.tsv` dosyasını üretir. İkinci komut
`results/plots/fastq_summary.png` içinde okuma sayısı, ortalama okuma uzunluğu
ve GC oranını; `results/plots/read_distributions.png` içinde okuma başına
uzunluk, GC ve ortalama Phred dağılımlarını kaydeder. Dağılım grafiği her
FASTQ dosyasından sabit rastgele tohumla en çok 20.000 okuma örnekler. Phred
grafiği yalnızca keşif amaçlıdır; gerçek kalite kontrolü için FastQC kullanın.
