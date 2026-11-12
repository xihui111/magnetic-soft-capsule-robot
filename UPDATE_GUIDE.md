# 项目更新方式

此仓库只维护胶囊式磁性软体机器人一个研究项目。新工作按结构、制造、仿真、运动或材料证据分类更新，不需要增加项目卡或求职方向。

## 内容更新

先修改相应`docs/`文档，再同步首页摘要和`CHANGELOG.md`。新增指标需保留工况、样本/重复信息、测量方式及原始来源。主动与被动运动若完成联合实验或模式切换实验，再补充对应控制方法、对照条件和结果。

## GitHub网页更新

在文件页面点击编辑按钮修改Markdown并提交。批量文件可进入对应文件夹后使用`Add file → Upload files`，保留相同相对路径。

原始视频、CAE和ODB等大文件上传到新的Release中，文档链接到具体版本的附件。不要覆盖已有历史结果；补充更正说明并写清新旧版本关系。

## 本地Git更新

首次克隆：

```powershell
git clone https://github.com/xihui111/magnetic-soft-capsule-robot.git
Set-Location magnetic-soft-capsule-robot
```

开始修改前同步`git pull --ff-only`。完成修改后检查并提交本次需要的文件：

```powershell
git status
git add README.md docs CHANGELOG.md
git diff --cached --stat
git commit -m "Update capsule robot research documentation"
git push
```

根据实际变更增加`cad/`、`simulation/`、`media/`或`data/`等路径。私人仓库需使用有权限的GitHub账号登录。原始资料下载及校验见[数据来源](docs/data-provenance.md)。
