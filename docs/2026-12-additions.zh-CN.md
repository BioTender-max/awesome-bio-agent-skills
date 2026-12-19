# 2026 年 12 月增量收录清单

[中文指南](zh-CN.md) · [完整外链目录](EXTERNAL.md) · [v4 索引](../bioskill_index_v4.csv)

本轮新增 **50 个外链技能**，涉及 20 个上游项目。其中 18 个首次收录，另两个是已有的 ClawBio 和 K-Dense。新增条目链接到固定提交，保留了仓库内已有文件和安装路径。

查找论文或审稿时，可以先用 `verify-refs` 核对引用，再用 `retraction-watch-research` 查看相关通知。整理开放数据时，`zenodo-guide` 可帮助核对版本，`reproducible-repo` 可帮助整理引用和共享说明。

本次检查覆盖入口文件、对应版本的许可声明和已有目录的重复情况。没有运行这些第三方技能。外部服务、数据集和组件的使用条件可能另有规定。

## 文献检索与科研写作（14）

| 技能 | 用途 | 上游项目 | 许可依据 |
| --- | --- | --- | --- |
| [fulltext-retrieval](https://github.com/Aperivue/medsci-skills/tree/433c4b6261fc4f77ed1229ddf09f1f371d20ac1f/skills/fulltext-retrieval) | 批量查找 DOI 对应的开放获取全文，列出仍需人工获取的论文。 | Aperivue/medsci-skills | [MIT](https://github.com/Aperivue/medsci-skills/blob/433c4b6261fc4f77ed1229ddf09f1f371d20ac1f/LICENSE) |
| [manage-refs](https://github.com/Aperivue/medsci-skills/tree/433c4b6261fc4f77ed1229ddf09f1f371d20ac1f/skills/manage-refs) | 检查文内引文、参考文献键和 Word 交叉引用，支持 Pandoc 排版。 | Aperivue/medsci-skills | [MIT](https://github.com/Aperivue/medsci-skills/blob/433c4b6261fc4f77ed1229ddf09f1f371d20ac1f/LICENSE) |
| [obsidian-paper-vault](https://github.com/Aperivue/medsci-skills/tree/433c4b6261fc4f77ed1229ddf09f1f371d20ac1f/skills/obsidian-paper-vault) | 把 PDF 或 Zotero 文献整理成 Obsidian 笔记，按论文建立关联。 | Aperivue/medsci-skills | [MIT](https://github.com/Aperivue/medsci-skills/blob/433c4b6261fc4f77ed1229ddf09f1f371d20ac1f/LICENSE) |
| [verify-refs](https://github.com/Aperivue/medsci-skills/tree/433c4b6261fc4f77ed1229ddf09f1f371d20ac1f/skills/verify-refs) | 对照 PubMed 和 Crossref 查找引文错配，输出核对报告。 | Aperivue/medsci-skills | [MIT](https://github.com/Aperivue/medsci-skills/blob/433c4b6261fc4f77ed1229ddf09f1f371d20ac1f/LICENSE) |
| [paper-corpus-rag](https://github.com/KalarisLabs/research-agent-skills/tree/bfae64b1ed7c07e217021f8127026aac1e0691fe/skills/paper-corpus-rag) | 在本地论文库中检索原文段落和页码，依赖 SQLite FTS5。 | KalarisLabs/research-agent-skills | [MIT](https://github.com/KalarisLabs/research-agent-skills/blob/bfae64b1ed7c07e217021f8127026aac1e0691fe/LICENSE) |
| [reference-manager-interop](https://github.com/KalarisLabs/research-agent-skills/tree/bfae64b1ed7c07e217021f8127026aac1e0691fe/skills/reference-manager-interop) | 在 RIS、BibTeX、CSL-JSON 等文献格式间转换。 | KalarisLabs/research-agent-skills | [MIT](https://github.com/KalarisLabs/research-agent-skills/blob/bfae64b1ed7c07e217021f8127026aac1e0691fe/LICENSE) |
| [reproducibility-statement](https://github.com/KalarisLabs/research-agent-skills/tree/bfae64b1ed7c07e217021f8127026aac1e0691fe/skills/reproducibility-statement) | 起草数据和代码可用性声明、作者贡献与披露清单。 | KalarisLabs/research-agent-skills | [MIT](https://github.com/KalarisLabs/research-agent-skills/blob/bfae64b1ed7c07e217021f8127026aac1e0691fe/LICENSE) |
| [research-knowledge-graph](https://github.com/KalarisLabs/research-agent-skills/tree/bfae64b1ed7c07e217021f8127026aac1e0691fe/skills/research-knowledge-graph) | 把论文、作者和引文关系整理为图数据，可选用 OpenAlex 补充记录。 | KalarisLabs/research-agent-skills | [MIT](https://github.com/KalarisLabs/research-agent-skills/blob/bfae64b1ed7c07e217021f8127026aac1e0691fe/LICENSE) |
| [systematic-review-prisma](https://github.com/KalarisLabs/research-agent-skills/tree/bfae64b1ed7c07e217021f8127026aac1e0691fe/skills/systematic-review-prisma) | 整理去重、双人筛选和排除记录，供绘制 PRISMA 流程图。 | KalarisLabs/research-agent-skills | [MIT](https://github.com/KalarisLabs/research-agent-skills/blob/bfae64b1ed7c07e217021f8127026aac1e0691fe/LICENSE) |
| [retraction-watch-research](https://github.com/ToruOkadaOi/retraction_api/tree/47e4225db7d52467c702c181013f80522156b34b/skills/retraction-watch-research) | 通过第三方接口查询 DOI 或 PMID 关联的撤稿、更正等通知。 | ToruOkadaOi/retraction_api | [MIT](https://github.com/ToruOkadaOi/retraction_api/blob/47e4225db7d52467c702c181013f80522156b34b/LICENSE) |
| [nature-polishing](https://github.com/Yuan1z0825/nature-skills/tree/53cecc0d65c9a0113bd34e00e1e0567c8c38f60e/skills/nature-polishing) | 对照中英文稿件检查术语、单位、数值精度和结论措辞，来自社区项目。 | Yuan1z0825/nature-skills | [Apache-2.0](https://github.com/Yuan1z0825/nature-skills/blob/53cecc0d65c9a0113bd34e00e1e0567c8c38f60e/LICENSE) |
| [medical-literature](https://github.com/leexrisy/dsh-plugin-medical-literature/tree/4cd06ef2e44097a1c054ba599c9af2e6e230249f/skills/medical-literature) | 用 DeepSeek Harness 插件查询 PubMed 和 Europe PMC，支持 GB/T 7714 引用格式。 | leexrisy/dsh-plugin-medical-literature | [MIT](https://github.com/leexrisy/dsh-plugin-medical-literature/blob/4cd06ef2e44097a1c054ba599c9af2e6e230249f/LICENSE) |
| [pico-extractor](https://github.com/salikkhann/openmedskills/tree/795d892c4baff18751bf94aee82f0fcb2798cc4c/skills/evidence-synthesis/pico-extractor) | 从摘要中整理研究对象、干预、对照和结局，供审稿人复核。 | salikkhann/openmedskills | [CC-BY-4.0](https://github.com/salikkhann/openmedskills/blob/795d892c4baff18751bf94aee82f0fcb2798cc4c/README.md) |
| [risk-of-bias-assistant](https://github.com/salikkhann/openmedskills/tree/795d892c4baff18751bf94aee82f0fcb2798cc4c/skills/evidence-synthesis/risk-of-bias-assistant) | 标出研究摘要中的潜在偏倚及依据，由评审者判断。 | salikkhann/openmedskills | [CC-BY-4.0](https://github.com/salikkhann/openmedskills/blob/795d892c4baff18751bf94aee82f0fcb2798cc4c/README.md) |

## 科研数据与可复现性（10）

| 技能 | 用途 | 上游项目 | 许可依据 |
| --- | --- | --- | --- |
| [migrate-datapkg-to-zenodo](https://github.com/Bioconductor/ai-agent-skills/tree/a6f2fa22ebaff0a01272233aa62141b33c0203c5/skills/migrate-datapkg-to-zenodo) | 规划从 R 数据包迁移到 Zenodo，同时保留原有访问方式。 | Bioconductor/ai-agent-skills | [MIT](https://github.com/Bioconductor/ai-agent-skills/blob/a6f2fa22ebaff0a01272233aa62141b33c0203c5/LICENSE) |
| [evaluate-dataset](https://github.com/FAIR4AI-Bio/evaluator/tree/2ca5b9998a4163fa4e4ce790d5318ad0afdd3790/skills/evaluate-dataset) | 用 FAIR4AI-Bio 清单评估生态和生物多样性数据集的文档质量。 | FAIR4AI-Bio/evaluator | [MIT](https://github.com/FAIR4AI-Bio/evaluator/blob/2ca5b9998a4163fa4e4ce790d5318ad0afdd3790/LICENSE) |
| [fair4ai-scoring](https://github.com/FAIR4AI-Bio/evaluator/tree/2ca5b9998a4163fa4e4ce790d5318ad0afdd3790/skills/fair4ai-scoring) | 从已完成的评估记录计算 FAIR4AI 量化分数。 | FAIR4AI-Bio/evaluator | [MIT](https://github.com/FAIR4AI-Bio/evaluator/blob/2ca5b9998a4163fa4e4ce790d5318ad0afdd3790/LICENSE) |
| [retrieve-metadata](https://github.com/FAIR4AI-Bio/evaluator/tree/2ca5b9998a4163fa4e4ce790d5318ad0afdd3790/skills/retrieve-metadata) | 从数据集网页或本地目录提取元数据，供后续复核。 | FAIR4AI-Bio/evaluator | [MIT](https://github.com/FAIR4AI-Bio/evaluator/blob/2ca5b9998a4163fa4e4ce790d5318ad0afdd3790/LICENSE) |
| [summarize-outputs](https://github.com/FAIR4AI-Bio/evaluator/tree/2ca5b9998a4163fa4e4ce790d5318ad0afdd3790/skills/summarize-outputs) | 汇总多份 FAIR4AI 评估结果并筛掉旧版本。 | FAIR4AI-Bio/evaluator | [MIT](https://github.com/FAIR4AI-Bio/evaluator/blob/2ca5b9998a4163fa4e4ce790d5318ad0afdd3790/LICENSE) |
| [bids](https://github.com/K-Dense-AI/scientific-agent-skills/tree/157fc7be3a4b6784821be0b58fa19d69b26990e0/skills/bids) | 核查神经影像数据的 BIDS 目录结构和元数据。 | K-Dense-AI/scientific-agent-skills | [CC-BY-4.0](https://github.com/K-Dense-AI/scientific-agent-skills/blob/157fc7be3a4b6784821be0b58fa19d69b26990e0/skills/bids/SKILL.md) |
| [nwb-conversion](https://github.com/K-Dense-AI/scientific-agent-skills/tree/157fc7be3a4b6784821be0b58fa19d69b26990e0/skills/nwb-conversion) | 将支持的神经影像与行为记录转换为 NWB，并检查时间戳与往返一致性。 | K-Dense-AI/scientific-agent-skills | [MIT](https://github.com/K-Dense-AI/scientific-agent-skills/blob/157fc7be3a4b6784821be0b58fa19d69b26990e0/skills/nwb-conversion/SKILL.md) |
| [zenodo-guide](https://github.com/cyanheads/zenodo-mcp-server/tree/991ea6e9d7e72b40a94223d1f98cf2dbd2cd6595/skills/zenodo-guide) | 通过 Zenodo MCP 核对论文引用的数据或软件版本。 | cyanheads/zenodo-mcp-server | [Apache-2.0](https://github.com/cyanheads/zenodo-mcp-server/blob/991ea6e9d7e72b40a94223d1f98cf2dbd2cd6595/LICENSE) |
| [dandiset-metadata](https://github.com/dandi/dandi-skills/tree/94da9442b73c1f0d54c5aacad9fb85075bf7c62e/dandiset-metadata) | 核对 DANDI 数据集中的作者标识、机构、资助与关联文献。 | dandi/dandi-skills | [Apache-2.0](https://github.com/dandi/dandi-skills/blob/94da9442b73c1f0d54c5aacad9fb85075bf7c62e/LICENSE) |
| [reproducible-repo](https://github.com/drarunmitra/research-skills/tree/e1a44adcae7df60bab324ed4512a108922fe5d38/reproducible-repo) | 整理论文配套仓库的引用文件、Zenodo 元数据和受限数据说明。 | drarunmitra/research-skills | [CC-BY-4.0](https://github.com/drarunmitra/research-skills/blob/e1a44adcae7df60bab324ed4512a108922fe5d38/LICENSE) |

## 临床研究与健康数据标准（10）

| 技能 | 用途 | 上游项目 | 许可依据 |
| --- | --- | --- | --- |
| [azure-health-data-services](https://github.com/MicrosoftDocs/Agent-Skills/tree/4b93b1c4f5b4e0af1b3f04d121d25c7a3931335b/skills/azure-health-data-services) | 查阅微软 FHIR、DICOM 数据交换和服务限制文档。 | MicrosoftDocs/Agent-Skills | [CC-BY-4.0](https://github.com/MicrosoftDocs/Agent-Skills/blob/4b93b1c4f5b4e0af1b3f04d121d25c7a3931335b/LICENSE) |
| [km-digitizer](https://github.com/RConsortium/pharma-skills/tree/d6afd507eb49ccf73b53d6ec7e4dbd8ae873ff51/km-digitizer) | 从已发表的 Kaplan–Meier 图估读曲线，重建值需标明为估计。 | RConsortium/pharma-skills | [MIT](https://github.com/RConsortium/pharma-skills/blob/d6afd507eb49ccf73b53d6ec7e4dbd8ae873ff51/km-digitizer/LICENSE) |
| [rounding](https://github.com/RConsortium/pharma-skills/tree/d6afd507eb49ccf73b53d6ec7e4dbd8ae873ff51/rounding) | 检查临床统计表的显示精度、重复舍入和 R 与 SAS 的舍入差异。 | RConsortium/pharma-skills | [MIT](https://github.com/RConsortium/pharma-skills/blob/d6afd507eb49ccf73b53d6ec7e4dbd8ae873ff51/rounding/LICENSE) |
| [fhir-extensions](https://github.com/cqframework/cqf-skills/tree/1e3925e35644237080b039ee306ee4576a1896a3/skills/fhir-extensions) | 检索 FHIR R4 扩展的适用范围、类型和弃用状态。 | cqframework/cqf-skills | [CC0-1.0](https://github.com/cqframework/cqf-skills/blob/1e3925e35644237080b039ee306ee4576a1896a3/LICENSE) |
| [modelinfo-docs](https://github.com/cqframework/cqf-skills/tree/1e3925e35644237080b039ee306ee4576a1896a3/skills/modelinfo-docs) | 根据 CQL ModelInfo XML 生成和核查数据字典。 | cqframework/cqf-skills | [CC0-1.0](https://github.com/cqframework/cqf-skills/blob/1e3925e35644237080b039ee306ee4576a1896a3/LICENSE) |
| [uscore](https://github.com/cqframework/cqf-skills/tree/1e3925e35644237080b039ee306ee4576a1896a3/skills/uscore) | 对照美国 US Core 不同版本的 FHIR 字段和术语要求。 | cqframework/cqf-skills | [CC0-1.0](https://github.com/cqframework/cqf-skills/blob/1e3925e35644237080b039ee306ee4576a1896a3/LICENSE) |
| [omop-migration-mapper](https://github.com/dermatologist/pyomop/tree/90096dfbde4cce6ac2ffd71fa63a45b5cda56209/.agents/skills/omop-migration-mapper) | 根据源表结构起草 OMOP 数据映射，供迁移前人工确认。 | dermatologist/pyomop | [GPL-3.0](https://github.com/dermatologist/pyomop/blob/90096dfbde4cce6ac2ffd71fa63a45b5cda56209/LICENSE) |
| [etl-to-omop-cdm](https://github.com/maziyarpanahi/openmed/tree/d107fec6d7e741b203c2f756bfcf8e2c307a61ca/skills/etl-to-omop-cdm) | 将已有编码的 OpenMed 记录映射到 OMOP 表，需另备 OHDSI 词表。 | maziyarpanahi/openmed | [Apache-2.0](https://github.com/maziyarpanahi/openmed/blob/d107fec6d7e741b203c2f756bfcf8e2c307a61ca/LICENSE) |
| [generating-synthea-data](https://github.com/maziyarpanahi/openmed/tree/d107fec6d7e741b203c2f756bfcf8e2c307a61ca/skills/generating-synthea-data) | 使用 Synthea 创建软件测试用的合成健康记录。 | maziyarpanahi/openmed | [Apache-2.0](https://github.com/maziyarpanahi/openmed/blob/d107fec6d7e741b203c2f756bfcf8e2c307a61ca/LICENSE) |
| [parsing-hl7v2-messages](https://github.com/maziyarpanahi/openmed/tree/d107fec6d7e741b203c2f756bfcf8e2c307a61ca/skills/parsing-hl7v2-messages) | 拆解 HL7 v2 消息的段与字段。解析后仍需另行处理隐私信息。 | maziyarpanahi/openmed | [Apache-2.0](https://github.com/maziyarpanahi/openmed/blob/d107fec6d7e741b203c2f756bfcf8e2c307a61ca/LICENSE) |

## 科学可视化（5）

| 技能 | 用途 | 上游项目 | 许可依据 |
| --- | --- | --- | --- |
| [data-extractor](https://github.com/ClawBio/ClawBio/tree/42b83cff1476e39794f4ee3eb4fe61a49ed5a5c0/skills/data-extractor) | 通过坐标校准从图片估读图表数值，结果需要对照原始数据。 | ClawBio/ClawBio | [MIT](https://github.com/ClawBio/ClawBio/blob/42b83cff1476e39794f4ee3eb4fe61a49ed5a5c0/LICENSE) |
| [nature-figure](https://github.com/Yuan1z0825/nature-skills/tree/53cecc0d65c9a0113bd34e00e1e0567c8c38f60e/skills/nature-figure) | 检查 PDF 图版的面板对齐与图文遮挡，来自社区项目。 | Yuan1z0825/nature-skills | [Apache-2.0](https://github.com/Yuan1z0825/nature-skills/blob/53cecc0d65c9a0113bd34e00e1e0567c8c38f60e/LICENSE) |
| [report-infographic-plates](https://github.com/drarunmitra/research-skills/tree/e1a44adcae7df60bab324ed4512a108922fe5d38/report-infographic-plates) | 将 Typst 或 Quarto 报告图版中的数字与原始结果表逐项核对。 | drarunmitra/research-skills | [CC-BY-4.0](https://github.com/drarunmitra/research-skills/blob/e1a44adcae7df60bab324ed4512a108922fe5d38/LICENSE) |
| [alt-text](https://github.com/posit-dev/skills/tree/2cacc6651c71834cdfa2055be63642c743669c2a/alt-text) | 为 Quarto 和 pkgdown 图表撰写或审查无障碍替代文本。 | posit-dev/skills | [MIT](https://github.com/posit-dev/skills/blob/2cacc6651c71834cdfa2055be63642c743669c2a/LICENSE) |
| [ggsql](https://github.com/posit-dev/skills/tree/2cacc6651c71834cdfa2055be63642c743669c2a/ggsql/ggsql) | 在 SQL 查询中加入 ggsql 图形规范，用于绘制统计图。 | posit-dev/skills | [MIT](https://github.com/posit-dev/skills/blob/2cacc6651c71834cdfa2055be63642c743669c2a/LICENSE) |

## 工作流与质量检查（5）

| 技能 | 用途 | 上游项目 | 许可依据 |
| --- | --- | --- | --- |
| [ig-publisher](https://github.com/cqframework/cqf-skills/tree/1e3925e35644237080b039ee306ee4576a1896a3/skills/ig-publisher) | 构建 FHIR 实施指南并审读 IG Publisher 的质量报告。 | cqframework/cqf-skills | [CC0-1.0](https://github.com/cqframework/cqf-skills/blob/1e3925e35644237080b039ee306ee4576a1896a3/LICENSE) |
| [nextflow-history](https://github.com/seqeralabs/nextflow-plugin/tree/99547ef9241f9e0b826ac81f5f0847ccd79a5998/plugins/nextflow/skills/nextflow-history) | 回顾 Nextflow 的本地运行历史与缓存记录。 | seqeralabs/nextflow-plugin | [Apache-2.0](https://github.com/seqeralabs/nextflow-plugin/blob/99547ef9241f9e0b826ac81f5f0847ccd79a5998/LICENSE) |
| [nextflow-schema](https://github.com/seqeralabs/nextflow-plugin/tree/99547ef9241f9e0b826ac81f5f0847ccd79a5998/plugins/nextflow/skills/nextflow-schema) | 检查工作流参数与样本表的输入规范。 | seqeralabs/nextflow-plugin | [Apache-2.0](https://github.com/seqeralabs/nextflow-plugin/blob/99547ef9241f9e0b826ac81f5f0847ccd79a5998/LICENSE) |
| [nf-data-lineage](https://github.com/seqeralabs/nextflow-plugin/tree/99547ef9241f9e0b826ac81f5f0847ccd79a5998/plugins/nextflow/skills/nf-data-lineage) | 根据 Nextflow 留存的来源记录追溯输出和输入之间的关系。 | seqeralabs/nextflow-plugin | [Apache-2.0](https://github.com/seqeralabs/nextflow-plugin/blob/99547ef9241f9e0b826ac81f5f0847ccd79a5998/LICENSE) |
| [nf-test](https://github.com/seqeralabs/nextflow-plugin/tree/99547ef9241f9e0b826ac81f5f0847ccd79a5998/plugins/nextflow/skills/nf-test) | 为 Nextflow 模块和工作流编写与审阅测试。 | seqeralabs/nextflow-plugin | [Apache-2.0](https://github.com/seqeralabs/nextflow-plugin/blob/99547ef9241f9e0b826ac81f5f0847ccd79a5998/LICENSE) |

## 生物信息软件开发（4）

| 技能 | 用途 | 上游项目 | 许可依据 |
| --- | --- | --- | --- |
| [bioc-pkg-dev](https://github.com/Bioconductor/ai-agent-skills/tree/a6f2fa22ebaff0a01272233aa62141b33c0203c5/skills/bioc-pkg-dev) | 梳理 Bioconductor 软件包提交、评审跟踪和后续维护步骤。 | Bioconductor/ai-agent-skills | [MIT](https://github.com/Bioconductor/ai-agent-skills/blob/a6f2fa22ebaff0a01272233aa62141b33c0203c5/LICENSE) |
| [bioc-pkg-review](https://github.com/Bioconductor/ai-agent-skills/tree/a6f2fa22ebaff0a01272233aa62141b33c0203c5/skills/bioc-pkg-review) | 在投稿前按 Bioconductor 软件包评审清单自查。 | Bioconductor/ai-agent-skills | [MIT](https://github.com/Bioconductor/ai-agent-skills/blob/a6f2fa22ebaff0a01272233aa62141b33c0203c5/LICENSE) |
| [build-check-bioccheck](https://github.com/Bioconductor/ai-agent-skills/tree/a6f2fa22ebaff0a01272233aa62141b33c0203c5/skills/build-check-bioccheck) | 对照 R 与 BiocCheck 的结果，区分软件缺陷和环境问题。 | Bioconductor/ai-agent-skills | [MIT](https://github.com/Bioconductor/ai-agent-skills/blob/a6f2fa22ebaff0a01272233aa62141b33c0203c5/LICENSE) |
| [improve-code-coverage](https://github.com/Bioconductor/ai-agent-skills/tree/a6f2fa22ebaff0a01272233aa62141b33c0203c5/skills/improve-code-coverage) | 用 covr 发现 R 包缺少测试的分支，并检查无效断言。 | Bioconductor/ai-agent-skills | [MIT](https://github.com/Bioconductor/ai-agent-skills/blob/a6f2fa22ebaff0a01272233aa62141b33c0203c5/LICENSE) |

## 公共数据库检索（2）

| 技能 | 用途 | 上游项目 | 许可依据 |
| --- | --- | --- | --- |
| [bigquery-public](https://github.com/ClawBio/ClawBio/tree/42b83cff1476e39794f4ee3eb4fe61a49ed5a5c0/skills/bigquery-public) | 只读查询 BigQuery 公共数据并保留查询记录，需留意云端费用。 | ClawBio/ClawBio | [MIT](https://github.com/ClawBio/ClawBio/blob/42b83cff1476e39794f4ee3eb4fe61a49ed5a5c0/LICENSE) |
| [biostudies-fetch](https://github.com/ClawBio/ClawBio/tree/42b83cff1476e39794f4ee3eb4fe61a49ed5a5c0/skills/biostudies-fetch) | 按研究记录检索 EMBL-EBI BioStudies 元数据和关联文件。 | ClawBio/ClawBio | [MIT](https://github.com/ClawBio/ClawBio/blob/42b83cff1476e39794f4ee3eb4fe61a49ed5a5c0/LICENSE) |
