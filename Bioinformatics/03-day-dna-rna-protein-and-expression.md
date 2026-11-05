# Day 3 — From DNA to RNA and Protein: Gene Expression

## Learning goals

Today we will examine how a gene is used by a cell and what gene-expression data can tell us. The aim is not merely to memorize the central dogma. It is to understand why DNA, RNA, and protein measurements answer different questions.

---

## 1. Possessing a gene does not mean using it

A cell can contain a gene without actively using it. Cell type, developmental stage, environment, and molecular signals can all influence which genes are active.

This helps explain why nerve and muscle cells from the same organism can be different:

```text
Nearly the same genome
        +
Different gene-expression patterns
        +
Different protein abundance and activity
        =
Different cellular properties
```

---

## 2. The central dogma

For protein-coding genes, the basic flow of information is commonly summarized as:

```text
DNA --transcription--> RNA --translation--> Protein
```

### Transcription

Information from a DNA region is copied into an RNA molecule. In eukaryotic cells, the initial RNA can pass through several processing steps.

### Translation

A ribosome reads the information in a mature protein-coding mRNA and produces an amino-acid chain.

### An important limitation

This is a starting model, not a complete description of molecular biology. Not every RNA is translated. Protein abundance and activity are also affected by processes beyond mRNA production.

---

## 3. What is gene expression?

Gene expression is the collection of processes through which information in a gene contributes to a functional product.

Different measurements can represent different levels of expression:

- whether an RNA is present;
- RNA abundance;
- alternative RNA forms;
- protein abundance;
- the cellular location of a protein;
- protein modifications and activity.

These measurements are related, but they are not interchangeable.

---

## 4. What can RNA sequencing tell us?

RNA sequencing, or RNA-seq, is a family of methods used to generate sequence-based information about RNA molecules in a sample.

A simplified RNA-seq workflow is:

```text
Cell or tissue sample
        ↓
RNA extraction
        ↓
Library preparation and sequencing
        ↓
Raw reads
        ↓
Quality control
        ↓
Alignment or transcript-level mapping
        ↓
Gene or transcript quantification
        ↓
Comparison between groups
        ↓
Biological interpretation
```

An analysis often produces a numerical table containing genes and samples:

| Gene | Control 1 | Control 2 | Disease 1 | Disease 2 |
|---|---:|---:|---:|---:|
| GENE_A | 120 | 135 | 410 | 390 |
| GENE_B | 85 | 79 | 80 | 91 |
| GENE_C | 300 | 280 | 42 | 55 |

These example values do not directly mean protein abundance or biological importance. Sequencing depth, gene length, quantification method, normalization, and experimental design can affect the values and their interpretation.

---

## 5. DNA data and RNA data answer different questions

| Question | DNA data | RNA data |
|---|---|---|
| Which genetic sequences are present? | Suitable | May be indirect or incomplete |
| Which genes are used under a condition? | Usually insufficient alone | More directly informative |
| Is there a hereditary sequence change? | Can be investigated | May be insufficient alone |
| Do cell types differ in gene activity? | Usually does not explain it | Can be investigated |
| Is protein abundance known exactly? | No | No |

One data type does not replace the other. The biological question should determine which measurements are needed.

---

## 6. Biological and technical variation

Differences between samples can reflect real biology, technical variation, or both.

### Examples of biological variation

- genetic differences between individuals;
- age and biological sex;
- cell type;
- disease state;
- environmental conditions.

### Examples of technical variation

- RNA quality;
- library-preparation batch;
- sequencing depth;
- instrument or processing date;
- analysis method.

Experimental design, biological replication, and accurate metadata help us distinguish these effects.

---

## 7. Where will Linux and Python be used?

An RNA-seq project can contain many large files.

Later, Linux will help us:

- organize raw data;
- run quality-control and analysis tools;
- connect analysis stages;
- store logs and results.

Python will help us:

- read gene-expression tables;
- combine them with sample metadata;
- perform data checks and summaries;
- create plots and reports.

We are not writing this code yet. We first need to understand which experimental process produced each table and measurement.

---

## 8. Example research question

> Which genes change their RNA abundance when cells are exposed to a drug?

A study might proceed as follows:

1. Define control and treatment groups.
2. Plan enough biological replicates.
3. Extract and sequence RNA.
4. Evaluate raw-data quality.
5. Calculate gene-level measurements.
6. Compare groups statistically.
7. Investigate the biological roles of changing genes.
8. Validate important findings using independent methods when appropriate.

A change in RNA abundance does not prove that the drug directly affects that gene or that protein abundance changes in the same direction.

---

## 9. End-of-day activity

For each question below, decide whether DNA, RNA, or protein data should be the main starting point. Explain your reasoning.

1. A family may carry a hereditary DNA change.
2. Two cell types may use different genes.
3. The abundance and activity of an enzyme may change after treatment.

More than one data type may be necessary.

## 10. Self-check

- [ ] I can distinguish transcription from translation.
- [ ] I understand the difference between possessing and expressing a gene.
- [ ] I know that RNA abundance does not determine protein abundance exactly.
- [ ] I can list the main stages of an RNA-seq analysis.
- [ ] I can give examples of biological and technical variation.

## Previous and next lessons

- [Day 2 — DNA, Genomes, and Genetic Data](02-day-dna-genome-and-genetic-data.md)
- [Day 4 — From Omics Data to Biological Interpretation](04-day-omics-to-biological-interpretation.md)

## References

- Klug, W. S., et al. *Concepts of Genetics*, 12th edition. Pearson, 2019.
- This lesson uses the central-dogma and omics framework in the user-provided “Bioinformatics Series #01” text.
