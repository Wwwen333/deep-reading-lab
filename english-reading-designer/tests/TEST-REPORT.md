# Deep Reading Lab · Skill 3.0 综合测试报告

## 测试对象
四单元正式教材本地版，Unit 1 V1.2.1、Unit 2 V1.1、Unit 3 V1.1、
Unit 4 V1.2.1。20 + 21 + 20 + 16 = 77项记录活动，其中65项客观活动、
12项开放活动，34处原文挖空。原有课文、任务字段与答案逐项比对；
仅补充通用呈现元数据（尤其Unit 4 原硬编码支架）和教师指南。

## 实际测试结果
| 检查项目 | 结果 |
|---|---|
| 原文及全部既有教学任务字段逐项一致 | PASS |
| 四单元 JSON Schema、语义/锚点校验及构建 | PASS |
| U1 全20项、U2 全21项、U3 全20项、U4 全16项 | PASS |
| 同段主题句选择、段落范围、时间排序、证据选择与匹配 | PASS |
| 分类挖空、原文切换、空白与错误检查、合法替代答案、Enter跳转 | PASS |
| U3 Contrast 四处高亮与定位、U4 精确三部分定义、文体提示 | PASS（定义通过数据一致性和渲染结构检查） |
| 两项开放迁移任务保存与模型显示、独立查看答案不计完成 | PASS |
| 首页、单元切换、跨单元记录隔离 | PASS |
| 评价汇总及报告 JSON 内容 | PASS |
| 错题跳转、单元重置、全局清空 | PASS |
| 教师指南20个阶段条目 | PASS |
| 390px 首页、学习中心、指南及U1五阶段宽度 | PASS |
| 存储拒绝时会话内保留、提示与汇总 | PASS（独立原创示例测试） |
| 模拟本地存储快照恢复、续学及清空后恢复 | PASS（模拟，不是真实原生存储刷新） |
| 拒绝不带--local的教材构建 | PASS |
| 原创两单元示例构建、切换及指南 | PASS |
| 实际稳定URL刷新、跨关闭重开及真实GitHub部署 | NOT TESTED |

## 统计验证
自动化测试故意让每个单元的第一个空首次答错，随后改对。
期望完成77/77，客观65项中首次正确61项（94%），最近65项（100%）；
浏览器实际汇总及导出报告与预期相符。再制造一处未解决错误，最近正确率98%；
重置U4后完成61/77，清空后0/77且两项正确率显示—。
上述均为模拟测试数据，不是学生真实学习结果。

## 环境及局限
实际 Chromium + Playwright DOM 操作，无未捕获JavaScript异常。
当前环境拦截网页地址导航（ERR_BLOCKED_BY_ADMINISTRATOR），即使路由模拟亦无法使用。
因此使用内存HTML文档和可控localStorage替身验证存储写入/读取逻辑与重新初始化；
另用禁止存储的真实浏览器文档验证会话回退。不能声称已验证真实原生持久化。
手机窄屏最初出现单元选择器溢出，已修正并复测。
Python启动存在与本项目无关的电子表格库预热警告，最终测试退出码0。
真实课堂用时、效果、无障碍完整审查、跨浏览器以及原生Skill安装尚未验证。
公开展示应使用原创示例或已授权文本，不公开教材全文或学生报告。


## V1.0.2 report update
Replaced JSON downloads with readable in-page reports and native Print / Save PDF. Chromium tests verified single-unit and aggregate report totals, draft display, print invocation, actual A4 PDF rendering and extraction, mobile width and return navigation. Native OS print dialog selection remains a manual browser check. No curriculum or scoring changes. Older JSON test results above describe the previous release.
