本目录包含中文示例题（10-20 道，覆盖五大域：计算机网络、操作系统、数据结构与算法、数据库、编程语言）。

格式说明（YAML）：
- id: 唯一标识
- category: 英文域标识（如 network/os/dsa/database/language）
- domain: 中文域名
- type: 题型（single_choice/multiple_choice/true_false/fill_blank/short_answer）
- difficulty: easy/medium/hard
- tags: 关键词数组
- question: 题干，支持多行与代码块（使用 YAML 多行字符串 |）
- choices: 选项数组（选择题可用）
- answer/answers: 标准答案；单选为字符串或 answer_index，多选/填空为数组；也可提供 answer_indices（基于 choices 的索引，0 起）
- explanation: 解析
- blanks: 填空空格数（填空题可选）

这些示例题同时包含解析所需的字段，并兼容 Anki 导出（question 作为正面、answer/answers 与 explanation 作为背面）。
