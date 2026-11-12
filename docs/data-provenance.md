# 材料来源与完整性

当前资料来自本项目本地提供的三部分：`验收材料/`中的论文与视频、`jn1/`中的Abaqus工程及输出，以及`jiaonang.STEP`主模型。

## 主仓库与附件

主仓库保留源模型、可读仿真输入/源码/日志、原始结果图和研究说明。完整Abaqus工程与结果库、论文原文及MP4以版本化[Release附件](https://github.com/xihui111/magnetic-soft-capsule-robot/releases/tag/v1.0.0-materials)保存。

[materials-manifest.json](../data/materials-manifest.json)记录原文件名、目标路径、文件体积与SHA-256，并逐项列出两个压缩包中的原件。仓库文件和附件原件均按字节复制，不调整视频帧率、压缩视频或改写仿真输入。压缩包使用无损ZIP压缩。

已有论文ZIP与其DOCX、技术资料ZIP与解压目录重复，本次不嵌套复制这两个旧ZIP。保留其展开后的论文和验收原件。六段视频的哈希各不相同，全部保留。

## 校验

下载附件后，可用[release-SHA256SUMS.txt](../data/release-SHA256SUMS.txt)核对9个主要附件。Release另附相同的`SHA256SUMS.txt`；校验清单不包含它自身的哈希。

使用Python标准库校验本地仓库及已下载附件：

```powershell
python scripts/verify_materials.py
python scripts/verify_materials.py --assets-dir <附件所在目录>
```

该脚本检查材料复制完整性，不验证物理模型正确性或实验结论。

## 本轮读取范围

- 论文、验收记录与技术文档：读取文字，核对相关签字扫描页及关键图表。
- 视频：核对文件哈希、时长、分辨率及已有抽帧；没有逐帧重算速度、释放比例或轨迹误差。
- STEP/SAT：核对头部、单位、拓扑、解析曲面与模型关联；未取得几何内核重算的精确包络和体积。
- UEL、INP、网格、参数替换文件、日志及journal：解析并交叉比对。
- ODB：使用安装版Abaqus Python只读提取元数据、场输出和帧信息，读取前后哈希一致；未重新求解。

只读核查记录位于[inspection目录](../data/inspection/)，它们是本轮归档时生成的审阅记录，不冒充原研究的实验数据或求解运行。

## 研究状态与限制

11.6 mm/s及薄片减摩约59.4%沿用论文报告并保留实验条件。历史仿真存在完成但带警告、旧作业失败、加载幅值及输出解释等待核对项。完整数值复现和原始实验表格复算尚未完成。

当前仓库保留私人可见性。原始文档、CAD头部和日志可能带有作者、学号、签字、软件导出记录及工作路径；按本次原件归档要求保存，未在首页额外展示个人签字等内容。
