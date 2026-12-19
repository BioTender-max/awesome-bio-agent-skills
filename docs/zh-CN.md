# BioTender 生物医学智能体技能目录

[按主题浏览](../README.md#browse-by-topic) · [12 月新增 50 项](2026-12-additions.zh-CN.md) · [中文在线检索](https://www.biotender.online/skills/) · [完整索引](../bioskill_index_v4.csv)

## 从研究任务找技能

| 任务 | 推荐入口 | 可以先看 |
| --- | --- | --- |
| 检查论文参考文献 | [文献与科研写作](catalog/literature.md) | `verify-refs` 核对文献记录，`retraction-watch-research` 查撤稿和更正通知 |
| 整理系统综述 | [Kalaris Labs](EXTERNAL.md#kalaris) | `systematic-review-prisma` 整理筛选记录和排除数量，供绘制流程图 |
| 核对数据集版本 | [科研数据与可复现性](catalog/research-data.md) | `zenodo-guide` 区分数据集版本，`dandiset-metadata` 检查 DANDI 元数据 |
| 检查 R 包 | [Bioconductor](EXTERNAL.md#bioconductor) | `bioc-pkg-review` 按提交要求自查，`build-check-bioccheck` 协助解释检查结果 |
| 处理健康数据标准 | [CQF](EXTERNAL.md#cqframework) | `uscore` 对照 FHIR 规范版本，`modelinfo-docs` 生成数据字典 |
| 审核论文配图 | [可视化](catalog/visualization.md) | `nature-figure` 检查 PDF 版面，`alt-text` 补充无障碍图像描述 |

## 离线检索

在仓库根目录用 Python 3.9 或以上版本运行以下命令。搜索只读取本地 CSV，支持仓库内和外链两类条目，无需安装依赖。目录描述以英文为主，建议用英文关键词。

```sh
python3 scripts/search_catalog.py --category literature citation
python3 scripts/search_catalog.py --external --source bioconductor
python3 scripts/search_catalog.py --category research-data metadata --json
```

多词检索要求所有词都命中，默认显示前 10 条，优先展示标题匹配项。`--source` 可以用来源简称或完整仓库名，并保留该来源下的别名。外链的许可依据和使用条件见[外部资源目录](EXTERNAL.md)。

## 预览安装本地技能

想整理文献引用，可以先看 [citation-management](../skills/kdense/citation-management/SKILL.md) 的说明和依赖。电脑已安装 Node.js 18 或以上版本时，在目标项目下运行以下命令即可搜索并预览安装位置。

```sh
npx bioskill search citation
npx bioskill install kdense/citation-management --target generic --dry-run
```

首次运行会联网下载主分支并缓存目录。预览不会把技能写入项目。核对脚本和依赖后，去掉 `--dry-run` 即可安装到当前项目的 `./skills/`。需要刷新缓存时运行 `npx bioskill sync`。本地分支尚未合入主分支时，直接打开当前分支的 CSV 查看新增条目。

## 看懂目录

**同名目录要分开安装。** 当 `cli_name_collision` 为 `yes` 时，不同来源的技能会写入同一个文件夹。例如 `kdense/literature-review` 和 `claude-science/literature-review` 都会写入 `literature-review/`。请选择其中一个，或者通过 `--dir` 指定不同的目标目录。

- **按任务找**　从[七个分析场景](ROADMAP.md)入手，或打开[可视化](catalog/visualization.md)、[生物信息工具](catalog/bioinformatics-general.md)等主题页。
- **按来源找**　查看[来源清单](../README.md#sources)。仓库保留同一内容在不同来源下的路径，主题页只展示一份。
- **看使用条件**　`Local` 表示仓库包含对应目录。`Requires upstream` 表示还需要上游文件。[OmicsClaw](../skills/omicsclaw/README.md) 属于这一类。`External` 和 `External collection` 分别指向外部单项和集合，CLI 不会安装这些链接。

## 离线下载

在 GitHub 选择 **Code → Download ZIP**，即可取得同一版本的索引和文件。旧版 `bioskill_collection_v3.zip` 的目录与当前索引不一致，还包含评测标签，建议停止使用。需要复现实验时，请记录下载对应的提交号。

[数据字段和版本说明](CATALOG.md) · [提交新条目](../contributing.md)
