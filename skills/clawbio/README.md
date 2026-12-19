# ⚙️ ClawBio Pipelines

> 生信流程编排与协调技能 · Bioinformatics pipeline orchestration skills
> `GWAS · Single-cell · Structural biology · Ancestry · Pharmacogenomics`

<!-- source-list:start -->

63 local · [ClawBio/ClawBio](https://github.com/ClawBio/ClawBio) · [All topics](../../README.md#browse-by-topic)

## Skills List

| 文件夹 · Folder | 主题 · Topic | 描述 · Description |
| --- | --- | --- |
| [`affinity-proteomics`](affinity-proteomics/SKILL.md) | Proteomics | Unified analysis pipeline for affinity-based proteomics platforms — Olink (PEA, NPX) and SomaLogic SomaScan (SOMAmer, |
| [`analyze-fasta`](analyze-fasta/SKILL.md) | Genomics | Analyze a single FASTA file (nucleotide or protein), compute sequence-level metrics (GC, ORFs, MW, pI, GRAVY, secondary-structure fractions) with Biopython,… |
| [`archaic-introgression`](archaic-introgression/SKILL.md) | Genomics | Detect Neanderthal and Denisovan introgression segments from modern human genomes |
| [`bgpt-mcp`](bgpt-mcp/SKILL.md) | Proteomics | Search scientific papers via the BGPT MCP server and retrieve structured experimental data — methods, results, |
| [`bio-orchestrator`](bio-orchestrator/SKILL.md) | Bioinformatics Utilities | Meta-agent that routes bioinformatics requests to specialised sub-skills. Handles file type detection, analysis |
| [`bioconductor-bridge`](bioconductor-bridge/SKILL.md) | Workflow Orchestration | Bioconductor package discovery, workflow recommendation, setup inspection, and starter code generation grounded |
| [`cell-detection`](cell-detection/SKILL.md) | Genomics | Cell segmentation in fluorescence microscopy images. Supports Cellpose/cpsam (Cellpose 4.0) with additional backends |
| [`claw-ancestry-pca`](claw-ancestry-pca/SKILL.md) | Genomics | Ancestry decomposition PCA against the Simons Genome Diversity Project |
| [`claw-metagenomics`](claw-metagenomics/SKILL.md) | Genomics | Shotgun metagenomics profiling — taxonomy, resistome, and functional pathways |
| [`claw-methylation-cycle`](claw-methylation-cycle/SKILL.md) | Epigenomics | Methylation cycle analysis skill for ClawBio. Produces enzymatic activity |
| [`claw-semantic-sim`](claw-semantic-sim/SKILL.md) | Clinical and Medical | Semantic Similarity Index for disease research literature using PubMedBERT embeddings |
| [`clinical-trial-finder`](clinical-trial-finder/SKILL.md) | Genomics | Find clinical trials for a gene, variant, or condition from ClinicalTrials.gov + EUCTR, with FHIR R4 output |
| [`clinical-variant-reporter`](clinical-variant-reporter/SKILL.md) | Genomics | Classify germline variants from VCF/BCF files according to the ACMG/AMP 2015 28-criteria evidence framework and |
| [`clinpgx`](clinpgx/SKILL.md) | Genomics | Query the ClinPGx API for pharmacogenomic gene-drug data, clinical annotations, CPIC guidelines, and FDA drug |
| [`crispr-screen-triage`](crispr-screen-triage/SKILL.md) | Biology and AI | Deterministic CRISPR screen hit ranking from local guide-level count tables |
| [`de-summary`](de-summary/SKILL.md) | Transcriptomics | Summarise pre-computed differential expression results with ranked gene lists, biological themes, and publication-ready |
| [`diff-visualizer`](diff-visualizer/SKILL.md) | Single-Cell Analysis | Rich downstream visualisation and reporting for bulk RNA-seq differential expression and scRNA marker/contrast |
| [`dnasp`](dnasp/SKILL.md) | Biology and AI | Full reimplementation of DnaSP 6 for population genetics analysis of aligned DNA sequences. Covers nucleotide diversity, haplotype statistics, neutrality tests… |
| [`drug-photo`](drug-photo/SKILL.md) | Clinical and Medical | Medication photo to personalised PGx dosage card via Claude vision — snap a pill, get genotype-informed guidance |
| [`eqtl-catalogue-region-fetch`](eqtl-catalogue-region-fetch/SKILL.md) | Database Query | Fetch a region of cis-eQTL summary statistics from EBI eQTL Catalogue v7+ via tabix-on-FTP. Use when an agent needs eQTL beta / SE / p-value for every variant… |
| [`equity-scorer`](equity-scorer/SKILL.md) | Genomics | Compute HEIM diversity and equity metrics from VCF or ancestry data. Generates heterozygosity, FST, PCA plots, |
| [`fastreer`](fastreer/SKILL.md) | Biology and AI | Phylogenetic distance matrices and trees from VCF or FASTA data using the fastreeR hybrid Java/Python toolkit (VCF2TREE, VCF2DIST, DIST2TREE, FASTA2DIST). |
| [`fine-mapping`](fine-mapping/SKILL.md) | Genomics | Statistical fine-mapping of GWAS loci using SuSiE, SuSiE-inf, and Approximate Bayes Factors to identify credible |
| [`flow-bio`](flow-bio/SKILL.md) | Genomics | Flow.bio API bridge — authenticate, browse pipelines/samples/projects, search, upload data, launch pipeline executions, |
| [`galaxy-bridge`](galaxy-bridge/SKILL.md) | Bioinformatics Utilities | Galaxy tool discovery, intelligent recommendation, and execution — 8,000+ bioinformatics tools from usegalaxy.org |
| [`genome-compare`](genome-compare/SKILL.md) | Genomics | Compare your genome to George Church (PGP-1) and estimate ancestry composition via IBS and EM admixture |
| [`genome-match`](genome-match/SKILL.md) | Genomics | Score genetic compatibility across all male-female pairings in a Genomebook generation |
| [`gwas-catalog-region-fetch`](gwas-catalog-region-fetch/SKILL.md) | Genomics | Fetch a region of GWAS summary statistics from the NHGRI-EBI GWAS Catalog harmonised collection via tabix-on-FTP. Use when an agent needs GWAS beta / SE /… |
| [`gwas-lookup`](gwas-lookup/SKILL.md) | Genomics | Federated variant lookup across 9 genomic databases — GWAS Catalog, Open Targets, PheWeb (UKB, FinnGen, BBJ), |
| [`gwas-pipeline`](gwas-pipeline/SKILL.md) | Genomics | End-to-end GWAS automation wrapping PLINK2 for genotype QC and REGENIE for two-step whole-genome regression association |
| [`gwas-prs`](gwas-prs/SKILL.md) | Genomics | Calculate polygenic risk scores from DTC genetic data using the PGS Catalog |
| [`illumina-bridge`](illumina-bridge/SKILL.md) | Bioinformatics Utilities | Import DRAGEN-exported Illumina result bundles into ClawBio for local tertiary analysis and downstream routing. |
| [`lit-synthesizer`](lit-synthesizer/SKILL.md) | Proteomics | Search PubMed and bioRxiv for bioinformatics literature, synthesise results into a structured report, and build |
| [`mendelian-randomisation`](mendelian-randomisation/SKILL.md) | Genomics | Two-sample Mendelian Randomisation from GWAS summary statistics with IVW, MR-Egger, weighted median/mode, and |
| [`methylation-clock`](methylation-clock/SKILL.md) | Epigenomics | Compute epigenetic age from DNA methylation arrays using PyAging clocks from GEO accessions or local files. |
| [`multiqc-reporter`](multiqc-reporter/SKILL.md) | Genomics | Aggregates QC reports from any bioinformatics tool outputs (FastQC, fastp, STAR, Picard, samtools, etc.) into |
| [`ncbi-datasets`](ncbi-datasets/SKILL.md) | Database Query | Download genomes, genes, virus sequences, and taxonomy data from NCBI using the datasets and dataformat CLI tools. |
| [`nfcore-rnaseq-wrapper`](nfcore-rnaseq-wrapper/SKILL.md) | Genomics | Wrapper skill for running nf-core/rnaseq bulk RNA-seq preprocessing from FASTQ or BAM inputs with strict preflight, reproducibility outputs, and downstream… |
| [`nfcore-scrnaseq-wrapper`](nfcore-scrnaseq-wrapper/SKILL.md) | Single-Cell Analysis | Wrapper skill for running nf-core/scrnaseq upstream single-cell RNA-seq preprocessing from FASTQ with strict preflight, reproducibility outputs, and downstream… |
| [`nutrigx-advisor`](nutrigx-advisor/SKILL.md) | Genomics | Personalised nutrition report from consumer genetic data (23andMe, AncestryDNA, VCF) — interrogates nutritionally-relevant |
| [`omics-target-evidence-mapper`](omics-target-evidence-mapper/SKILL.md) | Multi-Omics Integration | Aggregate public target-level evidence across omics and translational sources for research triage. |
| [`pharmgx-reporter`](pharmgx-reporter/SKILL.md) | Genomics | Pharmacogenomic report from DTC genetic data (23andMe/AncestryDNA) — 12 genes, 31 SNPs, 51 drugs |
| [`profile-report`](profile-report/SKILL.md) | Genomics | Unified personal genomic profile report — reads a PatientProfile JSON and synthesizes all skill results into |
| [`proteomics-clock`](proteomics-clock/SKILL.md) | Proteomics | Compute organ-specific biological age from Olink proteomic data using Goeminne et al. (2025) elastic net aging |
| [`proteomics-de`](proteomics-de/SKILL.md) | Transcriptomics | Differential expression analysis for label-free quantitative (LFQ) intensity data with standard MaxQuant and |
| [`pubmed-summariser`](pubmed-summariser/SKILL.md) | Literature and Scientific Writing | Search PubMed for a gene name or disease term and generate a structured research briefing of the top recent English-language |
| [`rare-disease-rnaseq`](rare-disease-rnaseq/SKILL.md) | Transcriptomics | Blood RNA-seq expression-outlier detection for rare-disease diagnostics. Cases scored against a control reference panel; outliers ranked and filtered by a… |
| [`recombinator`](recombinator/SKILL.md) | Genomics | Produce offspring genomes from parent pairs via meiotic recombination, mutation, and clinical evaluation |
| [`repro-enforcer`](repro-enforcer/SKILL.md) | Bioinformatics Utilities | Export any bioinformatics analysis as a reproducible bundle with Conda environment, Singularity container definition, |
| [`rnaseq-de`](rnaseq-de/SKILL.md) | Transcriptomics | Differential expression analysis for bulk RNA-seq and pseudo-bulk count matrices with QC, PCA, and contrast testing. |
| [`scrna-embedding`](scrna-embedding/SKILL.md) | Single-Cell Analysis | Local scVI/scANVI-based single-cell latent embedding and batch-aware integration from raw-count .h5ad or 10x |
| [`scrna-orchestrator`](scrna-orchestrator/SKILL.md) | Single-Cell Analysis | Local Scanpy pipeline for single-cell RNA-seq QC, optional doublet detection, clustering, marker discovery, optional |
| [`seq-wrangler`](seq-wrangler/SKILL.md) | Genomics | NGS read QC, alignment, and BAM processing pipeline. Wraps FastQC, BWA/Bowtie2/Minimap2, SAMtools, and MultiQC for automated read-to-BAM workflows. |
| [`skill-builder`](skill-builder/SKILL.md) | Proteomics | Scaffold a new ClawBio skill from a spec file (JSON/YAML) or interactively — generates SKILL.md, Python skeleton, tests, and updates catalog.json |
| [`soul2dna`](soul2dna/SKILL.md) | Genomics | Compile SOUL.md character profiles into synthetic diploid genomes (.genome.json) via trait-to-allele mapping |
| [`struct-predictor`](struct-predictor/SKILL.md) | Proteomics | Protein structure prediction with Boltz-2. Accepts YAML inputs (single protein or multi-chain complex), runs |
| [`target-validation-scorer`](target-validation-scorer/SKILL.md) | Clinical and Medical | Evidence-grounded target validation scoring with GO/NO-GO decisions for drug discovery campaigns |
| [`turingdb-graph`](turingdb-graph/SKILL.md) | Database Query | Build, query, and analyse biomedical knowledge graphs in TuringDB, a columnar graph database with git-like versioning. |
| [`ukb-navigator`](ukb-navigator/SKILL.md) | Database Query | Semantic search across UK Biobank's 12,000+ data fields and publications — find the right variables for your |
| [`variant-annotation`](variant-annotation/SKILL.md) | Genomics | Annotate VCF variants with Ensembl VEP REST, ClinVar significance, gnomAD/population frequency context, and prioritized |
| [`vcf-annotator`](vcf-annotator/SKILL.md) | Genomics | Annotate VCF variants with Ensembl VEP, ClinVar, and gnomAD. Ranks variants by impact (HIGH/MODERATE/LOW/MODIFIER) and generates a reproducible report. |
| [`wes-clinical-report-en`](wes-clinical-report-en/SKILL.md) | Genomics | Generates professional clinical PDF reports in English from WES (Whole Exome Sequencing) data with clinical interpretation |
| [`wes-clinical-report-es`](wes-clinical-report-es/SKILL.md) | Genomics | Generates professional clinical PDF reports in Spanish from WES (Whole Exome Sequencing) data with clinical interpretation, |

<!-- source-list:end -->
