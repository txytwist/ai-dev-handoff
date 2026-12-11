#!/usr/bin/env python3
"""Integrity, fresh-project inheritance, and single-Agent rule consistency tests.
No model invocation, telemetry installation or external repository mutations.
"""
from pathlib import Path
import hashlib
import json
import re
import subprocess
import tempfile
from init_repo_skills import ROOT, inherit, initialize, NEXT_TASK_TEMPLATE


def integrity(root):
    bundle = root / '.agents' / 'skills'
    manifest = json.loads((bundle / 'manifest.json').read_text())
    assert set(manifest['skills']) == {'caveman', 'ponytail'}
    for name, skill in manifest['skills'].items():
        actual = {str(p.relative_to(bundle / name)) for p in (bundle / name).rglob('*') if p.is_file()}
        assert actual == set(skill['files']), (name, 'incomplete or extra files')
        for rel, expected in skill['files'].items():
            data = (bundle / name / rel).read_bytes()
            assert hashlib.sha256(data).hexdigest() == expected['installed_sha256'], (name, rel)
        text = (bundle / name / 'SKILL.md').read_text()
        assert f'name: {name}' in text and 'description:' in text
        assert skill['files']['SKILL.md']['upstream_sha256'] == skill['files']['SKILL.md']['installed_sha256']
    return bundle


def main():
    integrity(ROOT)
    required_terms = [
        '简体中文', '结论优先', 'Karpathy四原则', 'NEXT_TASK.md', '里程碑',
        'caveman', 'ponytail', '增量上下文读取', '失效重读', '禁止直接修改main',
        '交叉核验', '每次新会话必须主动读取', '只有用户明确禁用', '加载失败',
        '单 Agent、单模型',
    ]
    for guide in ['AGENTS.md', 'templates/AGENTS.md']:
        body = (ROOT / guide).read_text()
        for term in required_terms:
            assert term in body, (guide, term)
    active_docs = [
        'README.md', 'README.zh-CN.md', 'AGENTS.md', 'templates/AGENTS.md',
        'docs/cloud-skills.md', 'CONTRIBUTING.md', '.github/pull_request_template.md',
        'templates/TASK_TEMPLATE.md', 'templates/PROJECT_CONTEXT.md',
    ]
    for guide in active_docs:
        body = (ROOT / guide).read_text()
        assert '每次交付在 docs/handoff/' not in body, guide
        assert not re.search(r'chatgpt|codex', body, re.I), (guide, 'stale dual-tool reference')
        assert not re.search(r'双编排|Orchestrator|dual-model orchestration', body, re.I), (guide, 'stale dual-orchestrator reference')
    with tempfile.TemporaryDirectory(prefix='handoff-skills-') as folder:
        fresh = Path(folder)
        subprocess.run(['git', 'init', '-q', str(fresh)], check=True)
        (fresh / 'README.md').write_text('Existing initial README\n')
        initialize(fresh)
        assert (fresh / 'README.md').read_text() == 'Existing initial README\n'
        original = (fresh / 'AGENTS.md').read_bytes()
        assert original == (ROOT / 'templates' / 'AGENTS.md').read_bytes()
        for term in required_terms:
            assert term in original.decode(), term
        assert (fresh / 'PROJECT_CONTEXT.md').exists()
        assert (fresh / 'NEXT_TASK.md').read_text() == NEXT_TASK_TEMPLATE
        assert not (fresh / 'docs' / 'handoff').exists()
        for field in ['当前状态', 'PR或分支', '验证结果', '未测项', '下一步唯一任务', '阻塞']:
            assert NEXT_TASK_TEMPLATE.count('## ' + field + '\n') == 1
        assert len(NEXT_TASK_TEMPLATE.split('## 下一步唯一任务\n')[1].split('\n\n')[0].splitlines()) == 1
        try:
            initialize(fresh)
        except FileExistsError:
            pass
        else:
            raise AssertionError('must refuse reinitializing an existing project')
        integrity(fresh)
        try:
            inherit(fresh)
        except FileExistsError:
            pass
        else:
            raise AssertionError('must not overwrite existing skills')
        assert (fresh / 'AGENTS.md').read_bytes() == original
        skill = fresh / '.agents' / 'skills' / 'ponytail' / 'SKILL.md'
        skill.write_text('damaged fixture')
        try:
            integrity(fresh)
        except AssertionError:
            pass
        else:
            raise AssertionError('must reject damaged vendored content')
        skill.write_bytes((ROOT / '.agents' / 'skills' / 'ponytail' / 'SKILL.md').read_bytes())
        with tempfile.TemporaryDirectory(prefix='handoff-disabled-') as disabled_folder:
            disabled = Path(disabled_folder)
            subprocess.run(['git', 'init', '-q', str(disabled)], check=True)
            initialize(disabled, disable_skills=True)
            assert not (disabled / '.agents' / 'skills').exists()
            assert '--disable-skills' in (disabled / 'PROJECT_CONTEXT.md').read_text()
            assert (disabled / 'AGENTS.md').read_bytes() == original
            assert (disabled / 'NEXT_TASK.md').read_text() == NEXT_TASK_TEMPLATE
            assert not (disabled / 'docs' / 'handoff').exists()
        print('PASS: default new-project skills, full hashes, single-Agent rules, NEXT_TASK-only daily records, explicit opt-out record, no-overwrite, and corruption rejection.')


if __name__ == '__main__':
    main()
