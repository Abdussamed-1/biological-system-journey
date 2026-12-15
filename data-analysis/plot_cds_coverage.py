"""Plot MG1655 reference CDS coverage from aligned KKo001 reads."""

import os
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "results" / "alignment"
PLOTS = ROOT / "results" / "plots"
BED_COLUMNS = ["chrom", "start", "end", "gene", "score", "strand"]


def main() -> None:
    os.environ.setdefault("MPLCONFIGDIR", str(ROOT / "results" / ".matplotlib"))
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np
    import pandas as pd
    import seaborn as sns

    breadth_path = OUT / "CDS_breadth.tsv"
    depth_path = OUT / "CDS_mean_depth.tsv"
    if not breadth_path.exists() or not depth_path.exists():
        raise SystemExit("Önce `bash data-analysis/run_alignment.sh` çalıştırın.")

    breadth = pd.read_csv(
        breadth_path, sep="\t", header=None,
        names=BED_COLUMNS + ["read_overlaps", "covered_bases", "cds_length", "breadth_fraction"],
    )
    depth = pd.read_csv(
        depth_path, sep="\t", header=None,
        names=BED_COLUMNS + ["mean_depth"],
    )
    if not breadth[BED_COLUMNS].equals(depth[BED_COLUMNS]):
        raise ValueError("CDS kapsam dosyalarının satırları eşleşmiyor.")
    breadth["mean_depth"] = depth["mean_depth"]
    breadth["position_mb"] = (breadth["start"] + breadth["end"]) / 2 / 1_000_000
    breadth["log_depth"] = np.log10(1 + breadth["mean_depth"])
    breadth["breadth_class"] = np.select(
        [
            breadth["breadth_fraction"] == 0,
            breadth["breadth_fraction"] < 0.5,
            breadth["breadth_fraction"] < 0.95,
        ],
        ["0%", ">0–<50%", "50–<95%"],
        default="≥95%",
    )
    summary_path = OUT / "CDS_coverage.tsv"
    breadth.to_csv(summary_path, sep="\t", index=False)

    sns.set_theme(style="whitegrid", palette="colorblind")
    fig, axes = plt.subplots(1, 2, figsize=(14, 5), constrained_layout=True)
    sns.scatterplot(
        data=breadth, x="position_mb", y="log_depth", ax=axes[0],
        s=14, alpha=0.55, linewidth=0,
    )
    axes[0].set(
        title="CDS başına ortalama okuma derinliği",
        xlabel="MG1655 referans konumu (Mb)", ylabel="log10(1 + ortalama derinlik)",
    )

    sns.countplot(
        data=breadth, x="breadth_class",
        order=["0%", ">0–<50%", "50–<95%", "≥95%"], ax=axes[1],
    )
    axes[1].set(
        title="CDS bölgelerinin kapsanan oranı",
        xlabel="En az bir okuma ile kapsanan baz oranı", ylabel="CDS sayısı",
    )
    for container in axes[1].containers:
        axes[1].bar_label(container)
    fig.suptitle("KKo001 okumaları → E. coli K-12 MG1655 referansı (MAPQ ≥ 20)")
    PLOTS.mkdir(parents=True, exist_ok=True)
    plot_path = PLOTS / "MG1655_CDS_coverage.png"
    fig.savefig(plot_path, dpi=180)
    plt.close(fig)

    total = len(breadth)
    fully_covered = int((breadth["breadth_fraction"] >= 0.95).sum())
    zero_covered = int((breadth["breadth_fraction"] == 0).sum())
    print(f"CDS kaydı: {total}")
    print(f"En az %95 kapsanan CDS: {fully_covered} ({100 * fully_covered / total:.1f}%)")
    print(f"Hiç kapsanmayan CDS: {zero_covered} ({100 * zero_covered / total:.1f}%)")
    print(f"Ortanca CDS derinliği: {breadth['mean_depth'].median():.1f} okuma/baz")
    print(f"Tablo: {summary_path}")
    print(f"Grafik: {plot_path}")


if __name__ == "__main__":
    main()
