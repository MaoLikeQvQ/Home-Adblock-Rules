#!/usr/bin/env python3
"""Render a compact Actions summary without modifying candidate evidence. MIT."""
import argparse
from collections import Counter
import html
import json
import os
from pathlib import Path


STEPS = {
    'regression': '回归测试', 'baseline': '读取稳定基准', 'inputs': '规则构建',
    'validation': '变更分析', 'engines': '内核匹配', 'comparison': '上游对比', 'seal': '候选封存',
}
OUTCOMES = {'success': '通过', 'failure': '失败', 'skipped': '跳过', 'cancelled': '取消'}
CATEGORIES = {
    'broad': '新增模式、IP 或编译例外', 'scope': '域名匹配范围扩大',
    'allow-change': '放行范围变化', 'output-volume': '输出数量变化超阈值',
    'sources-changed': '来源集合变化', 'source-policy': '来源收录策略变化',
    'source-config': '来源配置变化', 'volume': '来源数量变化超阈值',
    'bootstrap-required': '初始基准审核', 'disabled-policy': '保护策略未启用',
    'impact': '保护范围潜在交集',
}


def text(value, limit=200):
    value = str(value).replace('\n', ' ').replace('\r', ' ')
    if len(value) > limit:
        value = value[:limit] + '…'
    return html.escape(value).replace('|', '&#124;')


def read_optional(directory, name):
    path = directory / name
    return json.loads(path.read_text()) if path.exists() else {}


def render_summary(candidate, steps):
    validation = read_optional(candidate, 'validation.json')
    engines = read_optional(candidate, 'engines.json')
    failed = [name for name, step in steps.items() if step.get('outcome') == 'failure']
    if failed or engines.get('status') == 'failed':
        status = '构建检查失败，候选发布被阻止'
    elif engines.get('status') == 'passed' and validation.get('status') == 'review-required':
        status = '内核验证通过，规则变更待审核'
    elif engines.get('status') == 'passed' and validation.get('status') == 'passed':
        status = '内核与变更检查通过'
    else:
        status = '验证未完成'
    lines = ['# 候选构建结果', '', '**' + status + '**', '']
    if failed:
        lines += ['失败步骤：' + '、'.join(STEPS.get(name, text(name)) for name in failed) + '。', '']
    if engines.get('reason'):
        # engine_process appends a runtime log; the first line identifies the
        # failure, while the complete log remains in the candidate artifact.
        reason = str(engines['reason']).splitlines()[0]
        lines += ['内核结果：' + text(reason, 1200), '']
    if steps:
        lines += ['| 检查 | 结果 |', '| --- | --- |']
        for name, label in STEPS.items():
            outcome = steps.get(name, {}).get('outcome')
            lines.append('| ' + label + ' | ' + OUTCOMES.get(outcome, '未运行') + ' |')
        lines.append('')
    lines += ['变更分析：' + text(validation.get('status', '未生成')) + '。',
              '内核验证：' + text(engines.get('status', '未生成')) + '。',
              '真实 App 验收：未完成；内核匹配通过不代表实际广告和业务验收通过。', '']
    if validation:
        findings = validation['findings']
        counts = Counter()
        for finding in findings:
            category = next((label for prefix, label in CATEGORIES.items()
                             if finding['id'] == prefix or finding['id'].startswith(prefix + '-')), '其他审核项')
            counts[category] += 1
        lines += [f'待审核 **{len(findings)} 项**；审核项数量不等于已确认故障数量。', '']
        if counts:
            lines += ['| 审核类别 | 数量 |', '| --- | ---: |']
            lines += [f'| {category} | {count} |' for category, count in sorted(counts.items())]
            lines += ['', '<details><summary>前 5 项审核示例</summary>', '']
            for finding in findings[:5]:
                lines.append('- ' + text(finding['id']) + '：' + text(finding.get('rule') or finding['reason']))
            lines += ['', '</details>', '']
    lines += ['完整证据见本次运行的 **candidate** 附件：`VALIDATION.md`、`validation.json`、'
              '`engines.json`、`decisions.json` 和 `rules.jsonl.gz`。', '',
              '候选发布结果见 **publish** 作业；稳定版由独立验收流程晋升。', '']
    return '\n'.join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--candidate', type=Path, required=True)
    args = parser.parse_args()
    print(render_summary(args.candidate, json.loads(os.environ.get('WORKFLOW_STEPS', '{}'))))


if __name__ == '__main__':
    main()
