#!/usr/bin/env python3
"""使用本目录中的译稿生成独立的英文字母点标版，原稿和原 PDF 不变。

python latin_labels.py                  # 用 XeLaTeX 编译
python latin_labels.py --check          # 只检查字段及版本标记
python latin_labels.py --source 新目录  # 仅导出可编译的 TeX 源码
"""
from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / '.'
ENTRY = 'algebra.tex'
OUTPUT = ROOT / 'algebra_LatinLabels.pdf'
FOLDERS = ('frontmatter', 'lagrange', 'macros', 'part1', 'part2',)
EDITION = '英文字母点标版'


def replace_once(s: str, old: str, new: str) -> str:
    if s.count(old) != 1:
        raise ValueError(f'需要重新核对唯一的字段 {old[:60]!r}')
    return s.replace(old, new)


def patch(name: Path, text: str) -> str:
    # 本书图中已用英文字母。保留欧拉及拉格朗日的指数、系数和数列符号。
    return text


def prepare(out: Path, entry: str, folders: tuple[str, ...]) -> None:
    """只读取列出的 TeX 目录，拒绝链接和未识别的扉页。"""
    paths = [SOURCE / entry]
    for folder in folders:
        base = SOURCE / folder
        if base.resolve() != base or not base.is_dir():
            raise FileNotFoundError(base)
        paths.extend(sorted(f for f in base.rglob('*') if f.suffix in ('.tex', '.sty', '.cls')))
    changed = covers = titles = 0
    for source in paths:
        if source.resolve() != source or not source.is_file():
            raise ValueError(source)
        name = source.relative_to(SOURCE)
        original = source.read_text(encoding='utf-8-sig')
        text = patch(name, original)
        if name.as_posix() == entry:
            text = replace_once(text, r'{\normalsize \today\par}',
                                r'{\small\sffamily ' + EDITION + r'\quad\textperiodcentered\quad \today\par}')
            covers += 1
        text, count = re.subn(r'(pdftitle\s*=\s*\{[^{}]+)\}', r'\1 · ' + EDITION + '}', text)
        titles += count
        target = out / name
        target.parent.mkdir(parents=True, exist_ok=True)
        with target.open('x', encoding='utf-8', newline='\n') as f:
            f.write(text)
        changed += (text != original)
    if (covers, titles) != (1, 1):
        raise ValueError(f'扉页或标题计数异常 {covers}, {titles}')
    print(f'{entry}  核对 {len(paths)} 个文件，修改 {changed} 个。', flush=True)


def typeset(out: Path, entry: str, dest: Path) -> None:
    if dest.resolve() != dest or dest.is_symlink() or not dest.stem.endswith('_LatinLabels'):
        raise ValueError(dest)
    job = out / Path(entry).stem
    prev = None
    for step in range(1, 6):
        command = ['xelatex', '-no-shell-escape', '-interaction=nonstopmode',
                   '-file-line-error', '-halt-on-error', entry]
        run = subprocess.run(command, cwd=out, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        if run.returncode or not job.with_suffix('.pdf').is_file():
            raise RuntimeError(run.stdout[-2400:].decode('utf-8', 'replace'))
        aux = [p.read_bytes() for p in sorted(out.iterdir()) if p.suffix in ('.aux', '.toc', '.out')]
        print(f'{entry}  第 {step} 遍', flush=True)
        if aux and aux == prev:
            break
        prev = aux
    else:
        raise RuntimeError('交叉引用未稳定')
    log = job.with_suffix('.log').read_text(encoding='utf-8', errors='replace')
    errors = [s for s in log.splitlines() if re.search(
        r'Missing character:|undefined (?:references|citations)|multiply defined labels|'
        r'Rerun to get|Label\(s\) may have changed|LaTeX Error', s, re.I)]
    if errors:
        raise RuntimeError('\n'.join(errors[:8]))
    # 先完成全部校验。在目标目录内原子替换同名的补丁版。
    with tempfile.TemporaryDirectory(prefix='labels-', dir=dest.parent) as tmp:
        if Path(tmp).resolve().parent != dest.parent:
            raise ValueError(tmp)
        scratch = Path(tmp) / dest.name
        shutil.copyfile(job.with_suffix('.pdf'), scratch)
        scratch.replace(dest)
    print(dest)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--check', action='store_true')
    mode.add_argument('--source', type=Path, metavar='DIR')

    args = parser.parse_args()
    entry, dest, folders = ENTRY, OUTPUT, FOLDERS

    with tempfile.TemporaryDirectory(prefix='latin-labels-', dir=ROOT) as tmp:
        out = Path(tmp)
        if out.resolve().parent != ROOT:
            raise ValueError(out)
        prepare(out, entry, folders)
        if args.source:
            shutil.copytree(out, args.source)
        elif not args.check:
            typeset(out, entry, dest)


if __name__ == '__main__':
    main()
