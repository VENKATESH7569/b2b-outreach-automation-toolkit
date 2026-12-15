# B2B Outreach Automation Toolkit

[English](README.md) | 简体中文

[![tests](https://github.com/poalrleo/b2b-outreach-automation-toolkit/actions/workflows/tests.yml/badge.svg)](https://github.com/poalrleo/b2b-outreach-automation-toolkit/actions/workflows/tests.yml)

为小型 B2B 外贸团队准备的开源模板与小工具：借助 AI 处理客户询盘、
跟进和内容运营，同时保证任何消息发出前都经过人工审核。

维护者：Leo Liu。源于真实的日常外贸运营：询盘分类、跟进队列、
多语言回复起草，以及独立站 SEO 检查清单。

## 内容一览

- `docs/workflow.md` —— 人在回路的工作流：收集、分类、起草、
  人工批准、发送、记录、跟进。
- `templates/first-touch-email.md` —— 首封开发信结构，附发送前检查清单。
- `templates/follow-up-cadence.md` —— 第 0 / 3 / 10 天的跟进节奏，
  对方一回复即停止。
- `templates/inquiry-followup.md` —— 可复用的跟进消息结构
  （无客户数据、无价格）。
- `templates/lead-fields.md` —— 最小线索 CSV 字段定义，
  附可直接复制的 `templates/leads-template.csv`。
- `templates/seo-checklist.md` —— 产品页发布前 SEO 检查清单。
- `scripts/csv_dedupe.py` —— 按邮箱地址对线索 CSV 去重，
  或用 `--by domain` 按邮箱域名去重，附 dry-run 报告。
- `examples/leads.csv` —— 虚构的示例数据，可直接试跑脚本。

## 原则

1. **人工批准优先。** AI 负责起草；发送前由人批准确切文本。
2. **仓库里不放密钥。** Token、客户名单和价格底线永远不进版本控制。
3. **小步、可审计。** 每个自动化动作都留下人工可复查的日志。
4. **遵守平台规则。** 频率限制和消息上限是工作流的一部分，
   不是要绕开的障碍。

## 适合谁

借助 AI 处理询盘和跟进、但坚持每条消息都由人工批准后才发送的
小型外贸或 B2B 团队。

它**不是**群发邮件或抓取工具：没有发送器、没有联系方式采集，
也不会绕过任何平台规则或发送上限。

## 快速开始

用虚构示例数据试一下（5 行，其中一个重复地址）：

```bash
python3 scripts/csv_dedupe.py examples/leads.csv --dry-run
# total=5 kept=4 duplicates=1

python3 scripts/csv_dedupe.py examples/leads.csv --by domain --dry-run
# total=5 kept=3 duplicates=2
```

运行测试：`python3 -m unittest discover tests`。

## 参与贡献

欢迎提 issue 和 pull request，见 `CONTRIBUTING.md`。

## 许可证

MIT —— 见 `LICENSE`。
