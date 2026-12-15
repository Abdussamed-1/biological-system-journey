# DRR031244 için gen bölgeleri raporu

## Doğrulanan örnek

| Alan | ENA kaydı |
| --- | --- |
| Organizma | *Escherichia coli* |
| Örnek adı | KKo001 |
| Kaynak | Japonya'da nehir suyu |
| Çalışma | PRJDB3552 |
| BioSample | SAMD00027196 |
| Dizileme koşusu | DRR031244 |
| Yöntem | Illumina MiSeq, genomik DNA, WGS, eşlenmiş okuma |

Kaynaklar: [örnek](https://www.ebi.ac.uk/ena/browser/view/SAMD00027196),
[deney](https://www.ebi.ac.uk/ena/browser/view/DRX028246),
[koşu](https://www.ebi.ac.uk/ena/browser/view/DRR031244).

## Ekzon sorusunun sonucu

*E. coli* bir bakteridir. Bakterilerde ekzon-intron yapısı genel olarak
beklenmez; NCBI, intron içeren bakteri genlerini nadir durumlar olarak
tanımlar. Bu nedenle burada ekzon odaklı bir grafik biyolojik olarak uygun
birincil gösterim değildir. İncelenecek karşılık **gen / CDS (protein kodlayan
dizi) bölgeleri** ve genler arası bölgelerdir.

Mevcut `DRR031244_1.fastq.gz` ve `DRR031244_2.fastq.gz` dosyaları ham
okumaları ve kalite karakterlerini içerir. Gen veya CDS koordinatlarını
içermez. `SAMD00027196` örnek erişimiyle ENA `assembly` sorgusunda kayıt
dönmedi (15 Aralık 2026). Bu, başka bir yerde montaj olmadığı anlamına
gelmez; mevcut veriyle KKo001'ye özgü CDS koordinatları doğrulanamadı.

ENA sorgusu tekrar edilebilir:

```bash
curl -fsSL --get 'https://www.ebi.ac.uk/ena/portal/api/search' \
  --data-urlencode 'result=assembly' \
  --data-urlencode 'query=sample_accession="SAMD00027196"' \
  --data-urlencode 'fields=accession,study_accession,sample_accession,scientific_name,assembly_name,assembly_level' \
  --data-urlencode 'format=tsv'
```

## Şimdi raporlanabilen veriler

| Ölçüt | R1 | R2 |
| --- | ---: | ---: |
| Okuma sayısı | 466.709 | 466.709 |
| Toplam baz | 105.834.812 | 106.139.867 |
| Ortalama okuma uzunluğu | 226,8 baz | 227,4 baz |
| GC oranı | %50,83 | %51,00 |

Bu ölçütler ham FASTQ dosyalarından hesaplandı; gen veya CDS kapsamı
olduklarını göstermez.

## Gerçek bir gen bölgesi görseli için gerekenler

1. KKo001 genomunu monte etmek veya uygun, anotasyonlu bir *E. coli*
   referans genomu seçmek.
2. R1/R2 okumalarını seçilen genoma hizalamak.
3. Referansın GFF/GTF gen ve CDS koordinatlarını almak.
4. Gen/CDS bölgelerindeki kapsama derinliğini hesaplayıp grafiğe dökmek.

Bu dört adım, MG1655 karşılaştırma referansı kullanılarak uygulandı;
[hizalama raporunda](alignment-report.md) yöntem, sonuçlar ve görsel vardır.

Başka bir *E. coli* suşunun referansı kullanılırsa sonuçlar **KKo001'ye
özgü anotasyon** olarak sunulmamalıdır. Kapsama grafiği için seçilen
referansın erişim numarası, hizalama oranı ve kullanılan anotasyon sürümü
belirtilmelidir.
