# 原始材料保存说明

本仓库保存项目卡、技术梳理、简历与面试素材、证据定位、文件校验值和视频抽帧。论文、签字记录、原始视频及压缩包保留在本地，没有随仓库上传。

## 在本地找到原件

首次整理时，原件位于仓库目录旁的`验收材料/`文件夹。建议保留这样的相对位置：

```text
工作区/
├── resume-bank/       # 本项目库，GitHub仓库名为project-bank
└── 验收材料/          # 原始论文、过程材料和视频
```

本库的源文件清单中，`source`字段以工作区为基准，例如`验收材料/01_陈纪坤_2022110697_ZX_LW.pdf`。它是原件定位信息，不是仓库内可下载文件的链接。只克隆GitHub仓库不会自动获得这些原件。

## 证据入口

- [原始材料索引](../project-notes/capsule-magnetic-soft-robot/原始材料索引.md)：23个源文件、体积、读取范围及视频时长。
- [证据与口径](../project-notes/capsule-magnetic-soft-robot/证据与口径.md)：论文页码、测试条件、数字适用范围及版本差异。
- [源文件清单与SHA-256](../project-notes/capsule-magnetic-soft-robot/evidence/source-manifest.json)：以文件名和哈希识别原件，不保存本机绝对路径。
- [视频元数据与抽帧位置](../project-notes/capsule-magnetic-soft-robot/evidence/media-index.json)：`source`指本地原视频；每个`image`相对于该JSON所在目录，样本帧已随仓库保存。
- [视频抽帧总览](../project-notes/capsule-magnetic-soft-robot/evidence/video-contact-sheet.jpg)：六段视频各三个采样时刻的画面。

主要技术证据是`01_陈纪坤_2022110697_ZX_LW.pdf`签字归档论文；长文件名论文PDF作为文本检索对照。已填写的过程管理记录用于核对验收、答辩和日期，空白表格不作为结果证明。

## 后续补充

CAD模型、Abaqus工程、INP、UEL和实验原始表格按本人安排后续整理，当前不要求补齐。新增原件时先确认可分享范围，再更新文件索引、证据定位与项目条目；大体积仿真结果和视频可继续留在本地。

论文与过程文件包含姓名、学号和签字，部分代码及平台来源于实验室。仓库中的整理文档不会改变原材料的知识产权与使用权限；对外展示时选择已确认可分享的内容。
