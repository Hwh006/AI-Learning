"""Clickable local evidence citations; line numbers include blank lines."""
import re
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r'(?<!!)\[(?!\[)([^\]\n]+)\]\((<[^>\n]+>|(?:[^()\n]|\([^()\n]*\))+)\)')


def references(text):
    # Examples in code are not evidence links.
    visible = re.sub(r'(?ms)^(`{3,}|~{3,}).*?^\1[^\n]*', lambda m: ' ' * len(m[0]), text)
    visible = re.sub(r'`+[^`\n]*`+', lambda m: ' ' * len(m[0]), visible)
    result = []
    for m in LINK.finditer(visible):
        target = unquote(m[2].strip().strip('<>'))
        line = re.fullmatch(r'(.+):(\d+)', target)
        if line and '://' not in target:
            result.append(dict(label=m[1], path=line[1], line=int(line[2]),
                               start=m.start(), end=m.end()))
    return result


def strip(text):
    for ref in reversed(references(text)):
        text = text[:ref['start']] + text[ref['end']:]
    return text


def target_path(ref, page, root=ROOT):
    path = Path(ref['path'])
    page = Path(page)
    if not page.is_absolute():
        page = Path(root) / page
    return (path if path.is_absolute() else page.parent / path).resolve()


def errors(text, page, root=ROOT):
    result = []
    for ref in references(text):
        path = target_path(ref, page, root)
        name = ref['label']
        stated = re.search(r'第\s*(\d+)\s*行', name)
        if not stated or int(stated[1]) != ref['line'] or not name[:stated.start()].strip(' ，,：:《》'):
            result.append('引用需显示文档名和与链接一致的行号：' + name)
        if not path.is_relative_to(Path(root).resolve()) or not path.is_file():
            result.append('引用文档不存在或超出项目：' + ref['path'])
            continue
        lines = path.read_text(encoding='utf-8').splitlines()
        if not 1 <= ref['line'] <= len(lines):
            result.append('引用行号越界：%s:%d（共%d行）' % (ref['path'], ref['line'], len(lines)))
    return result


def quote_lines(text, quote):
    """Return the physical start lines of exact quotes, ignoring whitespace only."""
    chars = list(re.finditer(r'\S', text))
    normalized = ''.join(m[0] for m in chars)
    needle = re.sub(r'\s+', '', quote)
    hits, start = [], 0
    if not needle:
        return hits
    while (at := normalized.find(needle, start)) >= 0:
        line = text.count('\n', 0, chars[at].start()) + 1
        if line not in hits:
            hits.append(line)
        start = at + 1
    return hits


def format_reference(raw_path, line, title=None):
    path = Path(raw_path).resolve()
    title = (title or path.stem).replace('[', '（').replace(']', '）')
    return '[%s，第 %d 行](<%s:%d>)' % (title, line, path, line)
