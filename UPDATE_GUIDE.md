# 项目库更新指南

这个仓库用于持续维护项目经历。仓库根目录就是本地的`resume-bank`文件夹。当前可直接通过GitHub网页更新，无需先配置本机Git登录。

## 更新已有项目

1. 修改`projects/capsule-magnetic-soft-robot.md`中的个人贡献、成果或状态。
2. 若数字或技术结论发生变化，同步修改对应的`证据与口径.md`，说明来源与测试条件。
3. 按需要同步`项目梳理.md`、`简历与面试素材.md`和`信息确认记录.md`。
4. 在[更新记录](CHANGELOG.md)顶部补充日期、变更及其依据。

## 通过GitHub网页更新

打开仓库，进入要修改的Markdown文件，点击编辑按钮，完成后提交更改。提交说明可写为“补充UEL修改内容”或“更新机构设计版项目描述”。

如果在本地改好了多个文件，可以在仓库对应目录选择`Add file → Upload files`，上传变更后的文件并提交。子目录中的文件需要进入对应目录后上传，保持原路径；完整项目不要作为ZIP放进仓库，也不要额外嵌套一层`resume-bank/`。

网页上传不会使用本地`.gitignore`，请自行选择本次应更新的文档或图片。`sources/originals/`、`applications/`内的投递资料、账号配置及原始大文件不作为常规上传内容。

## 使用Git更新

本机完成GitHub登录后，首次从GitHub克隆仓库，再在克隆目录中维护内容，可以保持本地与远程历史一致：

```powershell
git clone https://github.com/xihui111/project-bank.git
Set-Location project-bank
```

每次开始修改前同步：

```powershell
git pull --ff-only
```

修改并检查内容后，提交和推送：

```powershell
git status
git add README.md CHANGELOG.md projects project-notes sources templates base-profile.md UPDATE_GUIDE.md .gitignore .gitattributes
git diff --cached --stat
git commit -m "Update project documentation"
git push
```

只对本次需要提交的路径执行`git add`即可。私人仓库需要有权限的GitHub账号；密码、访问令牌或其他登录信息不要写进仓库或粘贴到聊天中。

## 新增一个项目

复制[项目模板](templates/project-card.md)到`projects/<新项目ID>.md`，填写真实周期、个人职责、成果与证据；在`project-notes/<新项目ID>/`补充详细说明，再更新首页项目索引。

## 后续补充源模型或数据

先在本地保留原件，并在原始材料索引中记录文件名、用途和版本。若确需上传，选用适合分享、体积可控的文件，移除原件对应的忽略规则后再单独提交；大体积数据可以单独管理并在索引中给出访问位置。

材料补充属于后续工作，当前项目档案不以补齐源模型或原始数据为前提。
