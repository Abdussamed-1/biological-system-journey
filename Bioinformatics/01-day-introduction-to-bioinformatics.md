# Day 1 — Introduction to Bioinformatics: From Cells to Data

## Learning goals

The goal of Day 1 is not simply to define bioinformatics as “using computers in biology.” It is to understand how a biological question becomes data that can be analyzed.

By the end of this lesson, you should be able to explain:

- the basic relationship between cells, DNA, RNA, and proteins;
- why cells carrying nearly the same DNA can behave differently;
- what kinds of questions bioinformatics investigates;
- why biological data must be processed computationally;
- where Linux and Python will be used later in the course.

We will not write Linux commands or Python code yet. First, we need to understand where biological data comes from and what it represents.

---

## 1. Everything starts with a biological question

Consider a nerve cell and a muscle cell from the same person. They contain nearly the same genetic information, yet their shapes and functions are very different. One transmits electrical signals, while the other produces force through contraction.

We cannot explain this difference by asking only which genes the cells possess. We must also ask:

- Which genes are active?
- Which RNA molecules are produced?
- Which proteins are present?
- How abundant and active are those proteins?
- How does the cellular environment affect these processes?

Bioinformatics helps us investigate such questions using data obtained from cells and biological experiments.

> A bioinformatics analysis does not begin with a file. It begins with a clear and measurable biological question.

---

## 2. The cell as the biological source of data

The cell is the basic structural and functional unit of life. Molecules inside a cell are continuously:

- produced,
- broken down,
- transported,
- modified,
- and brought into contact with other molecules.

In eukaryotic cells, most DNA is stored in the nucleus and organized into chromosomes together with proteins. Knowing which DNA sequences are present, however, is not enough to describe the current state of a cell.

We need to consider several layers of biological information:

```text
DNA → RNA → Protein → Cellular function
```

This is a useful starting model, but it does not describe every biological process. Not every RNA molecule produces a protein, and proteins can be modified, transported, activated, or degraded after they are produced.

---

## 3. What do DNA, RNA, and proteins represent?

### DNA

DNA is the main carrier of hereditary information. It stores information through the order of four nucleotide bases: adenine (**A**), thymine (**T**), guanine (**G**), and cytosine (**C**).

DNA data mainly tells us about the **genetic potential** of a cell or organism.

### RNA

RNA molecules have several roles in using and regulating genetic information. Messenger RNA (mRNA) can carry information used to produce a protein. Other RNA molecules can have structural or regulatory roles without being translated.

RNA data can help us investigate which genes are being used in a particular cell under particular conditions.

### Proteins

Proteins are made of amino acids. They participate in enzyme activity, molecular transport, cellular structure, signaling, and many other processes.

A protein's three-dimensional structure and interactions are important in addition to its amino-acid sequence. This is one reason the course will eventually lead from sequence analysis to molecular docking.

---

## 4. What is bioinformatics?

Bioinformatics is an interdisciplinary field at the intersection of biology, computer science, mathematics, and statistics.

Example bioinformatics questions include:

- How similar are two DNA sequences?
- Which genetic variants are present in a sample?
- Which genes change their activity between disease and control samples?
- Is a protein sequence similar to a protein with a known function?
- What can we infer about the function or structure of a protein?
- Where might a small molecule bind to a protein?

Bioinformatics is not only about processing data quickly. It involves turning a biological question into computational steps, evaluating the output, and reporting the limitations of the analysis.

---

## 5. From a biological sample to biological knowledge

A study often moves through the following stages:

```text
Biological question
        ↓
Experimental and sampling design
        ↓
Measurement or sequencing
        ↓
Raw data
        ↓
Quality control and preprocessing
        ↓
Computational analysis
        ↓
Statistical evaluation
        ↓
Biological interpretation
        ↓
Experimental validation when needed
```

An error at one stage can affect every stage that follows. A sophisticated analysis cannot automatically repair a poorly designed experiment or unsuitable data.

### Data, results, and interpretation are not the same

- **Raw data** is the initial output from an instrument or experiment.
- **Processed data** has passed through quality control or computational transformation.
- A **result** is a measurement or comparison calculated from the data.
- An **interpretation** explains what the result may mean in the context of the biological question.

Keeping these concepts separate is an important part of scientific thinking.

---

## 6. Where do Linux and Python fit?

Linux and Python are tools for investigating biological questions; they are not the final objective.

Later, we will use Linux to:

- organize data files;
- inspect large files without opening them in a graphical editor;
- run bioinformatics software;
- process multiple samples;
- manage logs and result files.

We will use Python to:

- read sequences and tables;
- validate and transform data;
- automate repeated analysis steps;
- perform calculations and create visualizations;
- make analyses easier to reproduce.

The main relationship is:

```text
Biological question
    +
Appropriate data
    +
An organized Linux analysis environment
    +
Programmable data processing with Python
    =
An interpretable and reproducible study
```

Using Linux or Python does not automatically make a result correct. We still need an appropriate question, suitable data, a valid method, and careful interpretation.

---

## 7. Key terms

| Term | Beginner definition |
|---|---|
| Cell | The basic structural and functional unit of life |
| DNA | The molecule that carries hereditary information |
| Gene | A DNA region that contributes to a functional product |
| Genome | The complete genetic material of a cell or organism |
| RNA | A group of molecules involved in using, regulating, or directly carrying out genetic functions |
| Protein | An amino-acid-based molecule with many possible cellular roles |
| Sequence | The order of nucleotides or amino acids |
| Bioinformatics | The computational study of biological data |
| Raw data | Initial data produced by an experiment or instrument |
| Analysis | Processing data to investigate a defined question |
| Interpretation | Evaluating a result in its biological context |

---

## 8. Common beginner misconceptions

### “DNA alone explains every feature of an organism.”

DNA is important, but gene expression, cellular regulation, environment, and cell type also influence biological traits.

### “Similar sequences must have the same function.”

Sequence similarity is useful evidence, but it is not proof that two molecules have identical functions.

### “A computer-generated result must be correct.”

Every result depends on the data, method, parameters, and assumptions used.

### “More data always produces a better answer.”

Data quality, experimental design, metadata, and suitable analysis are as important as data quantity.

---

## 9. End-of-day activity

Consider the following scenario:

> We want to investigate whether different genes are active in a muscle cell and a nerve cell from the same person.

Answer these questions in your notes:

1. If the two cells have nearly the same DNA, why can they behave differently?
2. Is DNA data alone sufficient for this question?
3. What information might RNA data provide?
4. Why might computational findings require experimental validation?
5. In this study, what could be considered raw data, a result, and an interpretation?

You do not need to describe technical methods yet. Focus on connecting the biological question to the type of data needed.

## 10. Self-check

- [ ] I can explain that DNA, RNA, and proteins represent different biological layers.
- [ ] I know the basic difference between a gene and a genome.
- [ ] I can explain why bioinformatics is interdisciplinary.
- [ ] I can distinguish raw data, results, and interpretation.
- [ ] I understand the future roles of Linux and Python in this course.
- [ ] I know that a computational result is not automatically biological proof.

## Next lesson

[Day 2 — DNA, Genomes, and the Creation of Genetic Data](02-day-dna-genome-and-genetic-data.md)

## References

- Klug, W. S., et al. *Concepts of Genetics*, 12th edition. Pearson, 2019.
- Ohlebusch, E. *Bioinformatics Algorithms: Sequence Analysis, Genome Rearrangements, and Phylogenetic Reconstruction*. 2013.
- This lesson was developed from the conceptual framework in the user-provided “Bioinformatics Series #01” text.
