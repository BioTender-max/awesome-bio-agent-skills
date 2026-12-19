# 🔬 BioClaw Core

> BioClaw 内置生信核心技能 · BioClaw built-in bioinformatics skills
> `Database queries · Sequencing analysis · Visualization`

<!-- source-list:start -->

37 local · [Runchuan-BU/BioClaw](https://github.com/Runchuan-BU/BioClaw) · [All topics](../../README.md#browse-by-topic)

## Skills List

| 文件夹 · Folder | 主题 · Topic | 描述 · Description |
| --- | --- | --- |
| [`atac-seq`](atac-seq/SKILL.md) | Epigenomics | ATAC-seq processing with assay QC, MACS3 peak calling, consensus peak matrices, differential accessibility, and motif or footprint follow-up. |
| [`bio-analysis-system`](bio-analysis-system/SKILL.md) | Bioinformatics Utilities | \*\*Step 5: Analysis system design (分析方法体系构建)\*\* |
| [`bio-dataset-search`](bio-dataset-search/SKILL.md) | Database Query | \*\*Step 3: Dataset search and task matching (数据集搜索与匹配)\*\* |
| [`bio-figure-design`](bio-figure-design/SKILL.md) | Visualization | \*\*Step 6: Figure design (Figure 详细设计)\*\* |
| [`bio-human-feedback`](bio-human-feedback/SKILL.md) | Biology and AI | \*\*Phase 2.6: Human review checkpoint (人类反馈验证)\*\* |
| [`bio-innovation-check`](bio-innovation-check/SKILL.md) | Biology and AI | \*\*Step 1: Innovation assessment (创新性检测)\*\* |
| [`bio-manuscript-pipeline`](bio-manuscript-pipeline/SKILL.md) | Literature and Scientific Writing | \*\*End-to-end pipeline from structured research input to a full manuscript plan (一条龙 Pipeline)\*\* |
| [`bio-manuscript-refine`](bio-manuscript-refine/SKILL.md) | Literature and Scientific Writing | \*\*Refine loop: three-reviewer iterative refinement (三审稿人迭代优化)\*\* |
| [`bio-manuscript-text`](bio-manuscript-text/SKILL.md) | Literature and Scientific Writing | \*\*Step 7: Manuscript drafting (论文文案生成)\*\* |
| [`bio-metric-system`](bio-metric-system/SKILL.md) | Biology and AI | \*\*Step 4: Metric system design (评价指标体系构建)\*\* |
| [`bio-ppt-generate`](bio-ppt-generate/SKILL.md) | Biology and AI | \*\*Presentation generation (组会汇报 PPT)\*\* |
| [`bio-task-system`](bio-task-system/SKILL.md) | Biology and AI | \*\*Step 2: Task system design (任务体系构建)\*\* |
| [`bio-tools`](bio-tools/SKILL.md) | Database Query | Biology research tools reference. Always available inside agent containers. |
| [`blast-search`](blast-search/SKILL.md) | Proteomics | Run BLAST sequence similarity searches. Use when the user asks to BLAST a sequence, find similar sequences, identify a gene/protein, or do homology search.… |
| [`cell-annotation`](cell-annotation/SKILL.md) | Single-Cell Analysis | Automated and marker-guided single-cell cell type annotation using CellTypist, marker review, reference transfer, and confidence-aware label curation. |
| [`chip-seq`](chip-seq/SKILL.md) | Epigenomics | ChIP-seq peak calling and downstream interpretation with MACS3, signal track export, annotation, motif analysis, and differential binding review. |
| [`differential-expression`](differential-expression/SKILL.md) | Transcriptomics | Bulk transcriptomics differential expression with count-aware modeling, design validation, contrast handling, thresholded exports, and publication-ready DE… |
| [`metagenomics`](metagenomics/SKILL.md) | Genomics | Shotgun metagenomics workflow with host-depletion-aware QC, taxonomic profiling, functional profiling, AMR follow-up, and reproducible community output tables. |
| [`proteomics`](proteomics/SKILL.md) | Proteomics | Mass spectrometry proteomics QC, quantification, comparative analysis, and export for DDA, DIA, and protein-level result tables. |
| [`query-alphafold`](query-alphafold/SKILL.md) | Proteomics | Query AlphaFold protein structure predictions. Use when user asks about protein structure, 3D structure, protein folding, or structure prediction. Triggers on… |
| [`query-clinvar`](query-clinvar/SKILL.md) | Genomics | Query ClinVar for clinical variant significance. Use when user asks about variant pathogenicity, genetic variants, clinical significance, or disease-causing… |
| [`query-ensembl`](query-ensembl/SKILL.md) | Genomics | Query Ensembl for genomic data. Use when user asks about gene coordinates, genomic sequences, variants, gene structure, exons, transcripts, or species… |
| [`query-geo`](query-geo/SKILL.md) | Transcriptomics | Query NCBI GEO for gene expression datasets. Use when user asks about RNA-seq datasets, microarray data, expression data, GEO accessions, or finding public… |
| [`query-interpro`](query-interpro/SKILL.md) | Proteomics | Query InterPro for protein domains and families. Use when user asks about protein domains, functional sites, protein families, domain architecture, or motifs.… |
| [`query-kegg`](query-kegg/SKILL.md) | Pathway Analysis | Query KEGG for biological pathways and gene info. Use when user asks about metabolic pathways, signaling pathways, pathway genes, or KEGG IDs. Triggers on… |
| [`query-opentarget`](query-opentarget/SKILL.md) | Clinical and Medical | Query OpenTargets for drug targets, disease associations, and therapeutic evidence. Use when user asks about drug targets, disease mechanisms, target… |
| [`query-pdb`](query-pdb/SKILL.md) | Proteomics | Query RCSB PDB for experimental protein structures. Use when user asks about crystal structures, X-ray, cryo-EM, NMR structures, or PDB IDs. Triggers on "pdb",… |
| [`query-reactome`](query-reactome/SKILL.md) | Pathway Analysis | Query Reactome for biological pathways and reactions. Use when user asks about signaling cascades, biological processes, pathway diagrams, or reaction details.… |
| [`query-stringdb`](query-stringdb/SKILL.md) | Proteomics | Query STRING for protein-protein interactions. Use when user asks about protein interactions, interaction networks, binding partners, or interactome. Triggers… |
| [`query-uniprot`](query-uniprot/SKILL.md) | Proteomics | Query UniProt protein database. Use when user asks about protein sequences, functions, annotations, domains, or protein identifiers. Triggers on "uniprot",… |
| [`report-template`](report-template/SKILL.md) | Visualization | Publication-quality PDF report generation using Typst templates. Produces professional scientific reports with colored section bands, styled tables, figure… |
| [`scrna-preprocessing-clustering`](scrna-preprocessing-clustering/SKILL.md) | Single-Cell Analysis | Standard scRNA-seq preprocessing and clustering with Scanpy. Use for QC, normalization, HVG selection, PCA, neighbor graph construction, UMAP, Leiden… |
| [`sds-gel-review`](sds-gel-review/SKILL.md) | Transcriptomics | Review SDS-PAGE or protein purification gel images using DNA sequence, protein sequence, base-pair length, expected protein size, and lane labels. Use when the… |
| [`sec-report`](sec-report/SKILL.md) | Genomics | SEC (size-exclusion chromatography) analysis with peak detection, oligomer classification, and publication-quality PDF report generation via Typst templates.… |
| [`sequence-analysis`](sequence-analysis/SKILL.md) | Proteomics | Analyze DNA/RNA/protein sequences. Use when the user provides a sequence and asks for analysis, translation, GC content, ORFs, motifs, restriction sites, or… |
| [`skills-hub`](skills-hub/SKILL.md) | Workflow Orchestration | Browse and install community skills from the BioClaw Skills Hub. Use when a user's task is not covered by built-in skills, or when the user asks about… |
| [`structural-biology`](structural-biology/SKILL.md) | Proteomics | Structure retrieval, confidence-aware AlphaFold DB usage, coordinate download, PAE and pLDDT interpretation, and structure-guided biological annotation. |

<!-- source-list:end -->
