# 陈纪坤的求职项目库

这个项目库用于积累可复用的简历和面试素材。每个项目保留个人贡献、技术方法、成果、证据与表述限制，再根据具体岗位选取内容。

当前收录 1 个项目，整理日期为 2026-11-11。当前求职方向以机构设计、机械仿真为主；具身智能算法与强化学习为正在学习的方向。

仓库以私人项目档案形式维护，主分支为`main`。当前内容是研究与求职资料，不包含CAD源模型、Abaqus工程、UEL源码或可运行的算法项目。

## 项目索引

| 项目 | 类型与周期 | 已确认的个人工作 | 当前状态 |
|---|---|---|---|
| [胶囊式磁性软体机器人设计制造与运动研究](projects/capsule-magnetic-soft-robot.md) | 本科毕设，2025.09—2026.06 | 结构与磁化设计、仿真、制造、涂层、运动与释药实验 | 已归档；个人贡献已确认；保留少量技术核对项 |

## 使用入口

- [基础信息与方向](base-profile.md)：仅存放已确认的个人背景和求职方向。
- [项目完整梳理](project-notes/capsule-magnetic-soft-robot/项目梳理.md)：理解项目目标、技术路线和完成情况。
- [简历与面试素材](project-notes/capsule-magnetic-soft-robot/简历与面试素材.md)：机构设计版、仿真版及面试问题。
- [证据与口径](project-notes/capsule-magnetic-soft-robot/证据与口径.md)：核查数字、实验条件和材料差异。
- [信息确认记录](project-notes/capsule-magnetic-soft-robot/信息确认记录.md)：保存本人确认和后续可补事项。
- [原始材料索引](project-notes/capsule-magnetic-soft-robot/原始材料索引.md)：回到原论文、过程材料和视频。
- [新项目模板](templates/project-card.md)：后续项目沿用同一结构。
- [更新指南](UPDATE_GUIDE.md)：从GitHub网页修改、上传或使用Git更新。
- [更新记录](CHANGELOG.md)：每次新增、修正与材料补充的记录。
- [原件保存说明](sources/README.md)：论文和视频原件的位置、后续补充方式。

## 当前项目概览

胶囊式磁性软体机器人项目形成了结构与磁化设计、Abaqus磁力耦合仿真、可编程光固化制造、水凝胶涂层及运动/模拟释药测试的完整过程。本人独立完成这些工作，使用实验室现有打印与磁驱平台，UEL在已有代码基础上修改适配。

代表结果包括13 mm管道、11 mT、2 Hz条件下11.6 mm/s的螺旋推进峰值，以及湿态PDMS薄片摩擦系数约0.254降至0.103。实验条件、来源页码及适用边界见[证据与口径](project-notes/capsule-magnetic-soft-robot/证据与口径.md)。

<details>
<summary>查看实验视频抽帧总览</summary>

![六段实验与制造视频的抽样画面](project-notes/capsule-magnetic-soft-robot/evidence/video-contact-sheet.jpg)

视频原件未随仓库上传，抽帧用于识别素材，不替代完整实验复核。

</details>

## 维护方式

一个完整项目对应 `projects/` 中的一张卡片。详细说明、证据和访谈记录放在 `project-notes/<项目ID>/`；原始论文、视频与验收资料在本地单独保存，不随仓库上传。原始材料索引保留文件名、读取范围和校验值，实际保存方式见[原件说明](sources/README.md)。

`status: needs_review` 表示仍有待核对内容，不表示项目尚未完成。本项目已经有验收和答辩通过记录。源模型、仿真工程和原始数据按本人要求后续再补，不阻碍当前归档。

后续投递时，在 `applications/` 中按公司和岗位保存 JD、选用的项目条目和简历版本。可以调整重点、篇幅与叙事顺序，个人责任和实验条件须保持一致。
