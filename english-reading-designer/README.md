# English Reading Designer 3.0
教师端 AI 辅助教学设计 Skill，学生端静态交互式网页。
解压后保留完整 english-reading-designer 文件夹。阅读 SKILL.md 与 references，
将教师提供的合法文本及教学要求转为 lesson JSON，校验并生成平台。
```
python scripts/validate.py examples/forum-demo.json examples/speech-demo.json
python scripts/build.py examples/forum-demo.json examples/speech-demo.json --output examples/index.html
```
双击 examples/index.html 体验原创公开示例。教材数据不包含在本 Skill 包内。
私有教材构建须使用 --local；该参数不是公开传播授权。
无真实账号、后台、实时 AI 或跨设备同步；本地记录可导出，开放作答需人工评价。
原生 Skill 安装依赖宿主，未在 Hermes 等平台实际安装验证。

V1.0.2: 学习报告使用 Print / Save PDF，先预览再通过浏览器打印或另存 PDF，不再提供 JSON 下载。报告含已检查作答及写作草稿，请注意隐私。
