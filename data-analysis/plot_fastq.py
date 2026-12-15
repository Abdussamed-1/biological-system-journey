"""Create Seaborn plots for the DRR031244 paired FASTQ data."""

import gzip
import os
import random
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
RESULTS = ROOT / "results"
RAW = ROOT / "data" / "raw"
PLOTS = RESULTS / "plots"
SAMPLE_SIZE = 20_000


def sample_fastq(path: Path, label: str) -> tuple[list[dict], int]:
    """Reservoir sample reads without loading the entire FASTQ into memory."""
    rng = random.Random(42)
    sample = []
    count = 0
    with gzip.open(path, "rt", encoding="ascii") as handle:
        while header := handle.readline():
            sequence = handle.readline().strip()
            plus = handle.readline()
            quality = handle.readline().strip()
            if not header.startswith("@") or not plus.startswith("+") or len(sequence) != len(quality):
                raise ValueError(f"Geçersiz FASTQ kaydı: {path}, okuma {count + 1}")
            if not sequence:
                raise ValueError(f"Boş okuma: {path}, okuma {count + 1}")

            count += 1
            upper_sequence = sequence.upper()
            record = {
                "okuma": label,
                "uzunluk": len(sequence),
                "gc_yuzdesi": 100 * (upper_sequence.count("G") + upper_sequence.count("C")) / len(sequence),
                "ortalama_phred": sum(ord(char) - 33 for char in quality) / len(quality),
            }
            if len(sample) < SAMPLE_SIZE:
                sample.append(record)
            else:
                index = rng.randrange(count)
                if index < SAMPLE_SIZE:
                    sample[index] = record
    return sample, count


def main() -> None:
    PLOTS.mkdir(parents=True, exist_ok=True)
    os.environ.setdefault("MPLCONFIGDIR", str(RESULTS / ".matplotlib"))

    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import pandas as pd
    import seaborn as sns

    summary_path = RESULTS / "fastq_summary.tsv"
    if not summary_path.exists():
        raise SystemExit("Önce `python data-analysis/analysis.py` komutunu çalıştırın.")
    summary = pd.read_csv(summary_path, sep="\t", dtype=str)
    metrics = ["okuma_sayisi", "ortalama_uzunluk", "gc_yuzdesi"]
    for metric in metrics:
        summary[metric] = pd.to_numeric(summary[metric].str.replace(",", ".", regex=False))
    summary["okuma"] = summary["dosya"].str.extract(r"_(1|2)\.fastq\.gz$")[0].map({"1": "R1", "2": "R2"})
    if summary["okuma"].isna().any() or len(summary) != 2:
        raise SystemExit("Özette R1 ve R2 için birer satır bekleniyor.")

    sns.set_theme(style="whitegrid", palette="colorblind")
    fig, axes = plt.subplots(1, 3, figsize=(13, 4), constrained_layout=True)
    titles = ["Okuma sayısı", "Ortalama okuma uzunluğu", "GC oranı"]
    units = ["Okuma", "Baz", "%"]
    for ax, metric, title, unit in zip(axes, metrics, titles, units):
        sns.barplot(data=summary, x="okuma", y=metric, hue="okuma", dodge=False, legend=False, ax=ax)
        ax.set(title=title, xlabel="", ylabel=unit)
        for container in ax.containers:
            ax.bar_label(container, fmt="%.2f" if metric == "gc_yuzdesi" else "%.1f" if metric == "ortalama_uzunluk" else "%.0f")
    fig.suptitle("E. coli KKo001 · DRR031244 · R1/R2 özeti")
    summary_plot = PLOTS / "fastq_summary.png"
    fig.savefig(summary_plot, dpi=180)
    plt.close(fig)

    sampled = []
    for label, suffix in (("R1", "1"), ("R2", "2")):
        path = RAW / f"DRR031244_{suffix}.fastq.gz"
        if not path.exists():
            raise SystemExit(f"FASTQ dosyası bulunamadı: {path}")
        rows, count = sample_fastq(path, label)
        sampled.extend(rows)
        print(f"{label}: {count:,} okuma içinden {len(rows):,} okuma örneklendi.")
    sample_df = pd.DataFrame(sampled)

    fig, axes = plt.subplots(1, 3, figsize=(14, 4), constrained_layout=True)
    distributions = [
        ("uzunluk", "Okuma uzunluğu", "Baz"),
        ("gc_yuzdesi", "Okuma başına GC", "%"),
        ("ortalama_phred", "Okuma başına ortalama Phred", "Phred skoru"),
    ]
    for ax, (column, title, unit) in zip(axes, distributions):
        sns.histplot(
            data=sample_df, x=column, hue="okuma", bins=50,
            stat="density", common_norm=False, element="step", fill=False, ax=ax,
        )
        ax.set(title=title, xlabel=unit, ylabel="Yoğunluk")
    fig.suptitle(f"DRR031244 · her dosyadan en çok {SAMPLE_SIZE:,} rastgele okuma")
    distribution_plot = PLOTS / "read_distributions.png"
    fig.savefig(distribution_plot, dpi=180)
    plt.close(fig)
    print(f"Grafikler kaydedildi: {summary_plot} ve {distribution_plot}")


if __name__ == "__main__":
    main()
