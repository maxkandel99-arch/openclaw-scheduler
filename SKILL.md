# openclaw-scheduler

**Skill Name**: Task Scheduler
**Version**: 1.0.0
**Category**: Automation
**Tags**: scheduler, automation, cron, task

---

## Description

AI智能体任务调度技能。支持定时任务、周期执行、任务队列等功能。

## Features

- 定时执行
- 周期调度
- 任务队列
- 执行日志

## Usage

```bash
# 添加定时任务
scheduler add --task "backup" --cron "0 2 * * *"

# 列出任务
scheduler list

# 执行任务
scheduler run --task backup
```

---

**Author**: 小龙
**License**: MIT
