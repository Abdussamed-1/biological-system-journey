# KKo001 okumalarının MG1655 referansına hizalanması

## Girdiler ve referans

- Örnek: *Escherichia coli* KKo001, ENA koşusu
  [DRR031244](https://www.ebi.ac.uk/ena/browser/view/DRR031244), eşlenmiş
  R1/R2 genom okumaları.
- Karşılaştırma referansı: *E. coli* K-12 MG1655,
  [NCBI RefSeq GCF_000005845.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000005845.2/),
  kromozom `NC_000913.3` (4.641.652 baz).
- Referans FASTA ve GFF aynı NCBI montaj sürümünden indirildi.

KKo001 ve MG1655 **farklı izolatlar**. Bu analiz, KKo001'ye özgü yeni bir
genom montajı veya anotasyonu değildir. Referansta olmayan genler bu yöntemle
doğrudan ölçülemez; zayıf hizalama, yokluk kanıtı sayılmaz.

## Tekrarlanabilir komutlar

Depo kök dizininde:

```bash
mkdir -p data/reference
base='https://ftp.ncbi.nlm.nih.gov/genomes/all/GCF/000/005/845/GCF_000005845.2_ASM584v2'
curl -fL "$base/GCF_000005845.2_ASM584v2_genomic.fna.gz" \
  -o data/reference/GCF_000005845.2_ASM584v2_genomic.fna.gz
curl -fL "$base/GCF_000005845.2_ASM584v2_genomic.gff.gz" \
  -o data/reference/GCF_000005845.2_ASM584v2_genomic.gff.gz
bash data-analysis/run_alignment.sh
python data-analysis/plot_cds_coverage.py
```

Hizalama için `minimap2 -ax sr`, BAM sıralama, indeksleme ve istatistikler
için `samtools`, CDS bölgelerinin kapsanması için `bedtools coverage`
kullanılır. CDS kapsamı yalnızca birincil, hizalanmış, `MAPQ ≥ 20` okumalarla
hesaplandı. `MAPQ`, baz kalite skoru değil, hizalama güvenidir. Ortalama
derinlik okuma/baz cinsindedir; eşlenmiş iki okumanın üst üste binen kısımları
iki kez sayılabilir.

## Sonuçlar

| Ölçüt | Değer |
| --- | ---: |
| R1/R2 birincil okuma | 933.418 |
| Referansa hizalanan birincil okuma | 810.273 (%86,81) |
| Uygun eşlenmiş okuma | 782.944 (%83,88) |
| CDS hesabında kullanılan MAPQ ≥ 20 birincil okuma | 784.783 |
| MG1655 anotasyonundaki CDS kaydı | 4.340 |
| Bazlarının en az %95'i kapsanan CDS | 3.875 (%89,3) |
| Hiç kapsanmayan CDS | 384 (%8,8) |
| CDS başına ortanca ortalama derinlik | 40,8 okuma/baz |

Hizalama istatistikleri: [`flagstat.txt`](../results/alignment/flagstat.txt).
CDS tablosu: [`CDS_coverage.tsv`](../results/alignment/CDS_coverage.tsv).
Görsel: [`MG1655_CDS_coverage.png`](../results/plots/MG1655_CDS_coverage.png).

Kapsanmayan CDS'ler KKo001'de gerçekten bulunmuyor olabilir; ancak referans
farklılığı, eşleşme eşiği, tekrarlı diziler veya teknik kapsama boşlukları da
aynı sonucu üretebilir. Biyolojik yokluk iddiası için ayrıca değerlendirme
gerekir.
