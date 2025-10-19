# -
1、按照财务岗位的划分类汇集相关内容

出纳

往来会计

成本会计

资产会计  

税务会计

总账会计   

会计报表 

---

学习计划工具

提供一个简单的考试倒计时学习计划生成器：scripts/generate_plan.py

用法示例：

```
python scripts/generate_plan.py --exam-date 2025-06-01 --weekly-hours 12
```

可选参数：
- --start-date 自定义开始日期（默认今天），格式 YYYY-MM-DD
- --domains 自定义 5 个学习领域名称（逗号分隔）
- --output 输出文件名（默认 plan.md）
