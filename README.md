# 胶囊式磁性软体机器人设计制造与运动研究

本项目围绕胶囊式磁性软体机器人的结构与磁化设计、磁力耦合仿真、制造及运动开展研究。面向不同管腔条件，采用**主动磁驱推进与被动蠕动随动互补的多模态运动设计**，兼顾运动可控性与环境顺应性，探索软体胶囊对不同受限环境的适应能力。

主动运动通过外部磁场实现滚动和螺旋推进；被动运动利用模拟蠕动产生的外部作用实现随动。项目分别完成了两类运动实验，并开展弯曲管道运动及模拟释药演示。这里的“协同适应”指两类运动能力的互补设计，联合驱动与模式自动切换仍有待进一步验证。

本仓库按**一个完整研究项目**维护，收录研究说明、STEP模型、Abaqus/UEL输入与源码、历史运行核查、论文原文和实验视频入口。

## 代表结果

| 结果 | 测试条件与适用范围 |
|---|---|
| **螺旋推进峰值11.6 mm/s** | 内径13 mm管道、11 mT、2 Hz；沿用论文图4-6报告值 |
| **湿态薄片摩擦系数约降低59.4%** | PDMS方形薄片湿态对照试验，摩擦系数约0.254降至0.103；不等同于整机管道运动阻力降幅 |
| 主动磁驱与被动随动两类运动能力 | 分别完成直管/弯曲管道磁驱运动与乳胶管模拟蠕动随动实验 |

更多条件、证据位置及限制见[实验结果](docs/experimental-results.md)。上述实验结果不由本次仿真核查重新计算。

## 运动演示

| 主动磁驱螺旋推进 | 模拟蠕动被动随动 |
|---|---|
| [![主动磁驱螺旋推进](media/previews/active-helical.jpg)](https://github.com/xihui111/magnetic-soft-capsule-robot/releases/download/v1.0.0-materials/helical-propulsion.mp4) | [![模拟蠕动被动随动](media/previews/passive-peristalsis.jpg)](https://github.com/xihui111/magnetic-soft-capsule-robot/releases/download/v1.0.0-materials/passive-peristalsis.mp4) |
| 外部旋转磁场驱动机体旋转，螺旋结构转化为轴向运动 | 压缩环与柔性管道近似模拟蠕动，观察胶囊随动 |

![弯曲管道中的胶囊样机](media/previews/curved-pipe.jpg)

[全部6段原始MP4及说明](media/README.md) · [论文PDF与可编辑原文](paper/README.md) · [原始材料下载](https://github.com/xihui111/magnetic-soft-capsule-robot/releases/tag/v1.0.0-materials)

## 技术路线

1. **结构与磁化设计：**使用SolidWorks设计非等径主体与双线螺旋结构，结合磁化分布实现外场响应；论文标称整体尺寸9 mm × 15 mm、壁厚0.8 mm。
2. **磁力耦合仿真：**使用Abaqus及在已有代码基础上修改适配的UEL研究磁场下的结构变形。原始输入、网格、运行日志和结果图均保留。
3. **材料与制造：**配制PDMS/钕铁硼复合软材料，使用磁性可编程光固化系统分体打印并装配样机。
4. **表面减摩：**附加水凝胶涂层，并通过湿态薄片对照试验评估界面摩擦特性。
5. **多模态运动与功能测试：**开展滚动、螺旋推进、弯曲管道、模拟蠕动随动及模拟药物释放实验，使用Origin处理数据。

## 仓库结构

```text
cad/                         STEP主模型与仿真几何变体
simulation/abaqus/            UEL、输入文件、网格include与运行日志
simulation/results-preview/  原始result_new导出图
docs/                        项目、实验、CAD、仿真与复现说明
paper/                       论文及验收原文下载入口
media/                       原始MP4入口与预览图
data/                        文件校验清单与只读核查记录
scripts/                     材料校验工具
```

## 阅读与下载

- [项目概述与研究内容](docs/project-overview.md)
- [实验结果与证据条件](docs/experimental-results.md)
- [CAD模型核查](docs/cad-review.md)
- [Abaqus工程与历史运行核查](docs/simulation-review.md)
- [材料使用与复现说明](docs/reproduction.md)
- [数据来源与完整性](docs/data-provenance.md)
- [更新方式](UPDATE_GUIDE.md)

CAE、ODB、完整journal和原始论文/视频保存在Release附件中；可读源文件、STEP及结果预览在主仓库中。完整`jn1`按原文件名打包，保留完成与失败的历史工况，不改写原输入。

本次只读核查发现，现存仿真工况存在加载幅值、数值奇异警告及失败工况等需要复核的问题。其原始结果不等同于已完成独立复现或网格验证的工程结论，详见[仿真核查](docs/simulation-review.md)。

## 项目背景与贡献

本项目为陈纪坤在哈尔滨工业大学机电工程学院完成的本科毕业论文，指导教师为孟祥和，研究周期2025.09—2026.06。结构与磁化设计、仿真适配、材料制备打印、涂层和运动/释药实验由本人完成；打印与磁驱设备、C#上位机和LabVIEW平台沿用实验室现有系统。UEL基于既有实现修改适配，原作者声明和引用要求保留，见[第三方说明](THIRD_PARTY_NOTICES.md)。

当前证据为实验室样机及模拟环境研究。仓库暂时保留私人可见性，后续按研究更新补充材料与说明。
