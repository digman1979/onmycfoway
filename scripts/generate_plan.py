import argparse
from dataclasses import dataclass
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import List, Optional, Tuple


DEFAULT_DOMAINS = [
    "领域一：基础知识",
    "领域二：核心概念",
    "领域三：题型训练",
    "领域四：强化提升",
    "领域五：综合应用",
]


@dataclass
class WeekPlan:
    index: int
    start: date
    end: date
    focus: Optional[str]  # None for review weeks
    checklist: List[str]


def daterange_week(start: date, weeks: int) -> List[Tuple[date, date]]:
    ranges: List[Tuple[date, date]] = []
    for i in range(weeks):
        s = start + timedelta(days=i * 7)
        e = s + timedelta(days=6)
        ranges.append((s, e))
    return ranges


def even_chunks(total: int, parts: int) -> List[int]:
    if parts <= 0:
        return []
    base = total // parts
    rem = total % parts
    return [base + (1 if i < rem else 0) for i in range(parts)]


def allocate_domain_sequence(pre_weeks: int, domains: List[str]) -> List[str]:
    # Allocate pre-review weeks across the 5 domains as evenly as possible, in order
    domains = (domains or DEFAULT_DOMAINS)[:5]
    if pre_weeks <= 0:
        return []
    sizes = even_chunks(pre_weeks, 5)
    seq: List[str] = []
    for i, size in enumerate(sizes):
        seq.extend([domains[i]] * size)
    # seq length equals pre_weeks (some trailing domains may have size 0)
    return seq[:pre_weeks]


def format_hours(h: float) -> str:
    if abs(h - round(h)) < 1e-9:
        return str(int(round(h)))
    return f"{h:.1f}".rstrip("0").rstrip(".")


def build_week_checklist(weekly_hours: float, is_review: bool, sim_index: Optional[int] = None) -> List[str]:
    if is_review:
        items = [
            f"- [ ] 全真模拟卷（第{sim_index}次）",
            "- [ ] 模拟卷订正与复盘",
            "- [ ] 高频错题回顾",
            "- [ ] 知识框架梳理与薄弱点强化",
        ]
        return items
    read_h = weekly_hours * 0.4
    note_h = weekly_hours * 0.2
    exercise_h = weekly_hours * 0.3
    review_h = max(0.0, weekly_hours - (read_h + note_h + exercise_h))
    items = [
        f"- [ ] 阅读/视频学习：{format_hours(read_h)} 小时",
        f"- [ ] 笔记与总结：{format_hours(note_h)} 小时",
        f"- [ ] 习题演练：{format_hours(exercise_h)} 小时",
        f"- [ ] 错题复盘：{format_hours(review_h)} 小时",
        "- [ ] 每日打卡（至少5天）",
    ]
    return items


def parse_date(d: str) -> date:
    return datetime.strptime(d, "%Y-%m-%d").date()


def build_plan(
    exam_date: date,
    weekly_hours: float,
    start_date: Optional[date] = None,
    domain_names: Optional[List[str]] = None,
) -> str:
    start = start_date or date.today()
    if exam_date <= start:
        raise ValueError("考试日期必须晚于开始日期")

    total_days = (exam_date - start).days
    total_weeks = (total_days + 6) // 7  # ceil to cover incomplete week

    review_weeks = min(6, max(0, total_weeks))
    pre_weeks = max(0, total_weeks - review_weeks)

    week_ranges = daterange_week(start, total_weeks)

    domain_seq = allocate_domain_sequence(pre_weeks, domain_names or DEFAULT_DOMAINS)

    lines: List[str] = []
    lines.append("# 考试倒计时学习计划")
    lines.append("")
    lines.append(f"目标考试日期：{exam_date.isoformat()}  |  每周学习时长：{format_hours(weekly_hours)} 小时")
    lines.append(
        f"从 {start.isoformat()} 到 {exam_date.isoformat()} 共 {total_weeks} 周；预留最后 6 周用于全真模拟与复习。"
    )
    lines.append("")
    lines.append("示例命令：")
    lines.append(
        "```\npython scripts/generate_plan.py --exam-date 2025-06-01 --weekly-hours 12\n```"
    )
    lines.append("")

    sim_counter = 1
    for idx, (s, e) in enumerate(week_ranges, start=1):
        is_review = idx > pre_weeks
        lines.append(f"## 第{idx}周（{s.isoformat()} ~ {e.isoformat()}）")
        if is_review:
            lines.append("周目标：全真模拟与系统复习")
            checklist = build_week_checklist(weekly_hours, is_review=True, sim_index=sim_counter)
            sim_counter += 1
        else:
            focus = domain_seq[idx - 1]
            lines.append(f"周目标：{focus}")
            checklist = build_week_checklist(weekly_hours, is_review=False)
        lines.extend(checklist)
        lines.append("")

    return "\n".join(lines).rstrip() + "\n"


def main(argv: Optional[List[str]] = None) -> None:
    parser = argparse.ArgumentParser(description="生成考试倒计时学习计划（plan.md）")
    parser.add_argument("--exam-date", required=True, help="目标考试日期，格式 YYYY-MM-DD")
    parser.add_argument("--weekly-hours", required=True, type=float, help="每周学习时长（小时）")
    parser.add_argument(
        "--start-date", help="计划开始日期（默认今天），格式 YYYY-MM-DD", default=None
    )
    parser.add_argument(
        "--domains",
        help="自定义5个领域名称，以逗号分隔（可选）",
        default=None,
    )
    parser.add_argument(
        "--output",
        help="输出文件路径（默认 plan.md）",
        default="plan.md",
    )

    args = parser.parse_args(argv)

    exam = parse_date(args.exam_date)
    start = parse_date(args.start_date) if args.start_date else None
    domains = None
    if args.domains:
        domains = [x.strip() for x in args.domains.split(",") if x.strip()]
        if len(domains) < 5:
            # pad to 5 with defaults
            pad = DEFAULT_DOMAINS[len(domains) : 5]
            domains.extend(pad)
        elif len(domains) > 5:
            domains = domains[:5]

    content = build_plan(exam, weekly_hours=args.weekly_hours, start_date=start, domain_names=domains)

    output_path = Path(args.output)
    output_path.write_text(content, encoding="utf-8")
    print(f"已生成学习计划：{output_path.resolve()}")


if __name__ == "__main__":
    main()
