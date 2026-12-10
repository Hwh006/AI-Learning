import hashlib
import subprocess
import tempfile
import unittest
from pathlib import Path

from tools import wiki_citations as c, wiki_relations

ROOT = Path(__file__).resolve().parents[1]


class WikiCitationTest(unittest.TestCase):
    def setUp(self):
        outputs = ROOT / 'outputs'
        outputs.mkdir(exist_ok=True)
        self.tmp = tempfile.TemporaryDirectory(dir=outputs)
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.raw = self.root / '参考 文档（中文）.md'
        self.raw.write_text('# 参考文档\n\n第一条逐字证据，包含明确的判断条件。\n\n第二条是不同位置的反例证据。\n')
        self.page = self.root / 'source.md'

    def run_tool(self, tool, *args):
        return subprocess.run(['python3', str(ROOT / tool), *map(str, args)],
                              cwd=ROOT, text=True, capture_output=True)

    def source_page(self):
        digest = hashlib.sha256(self.raw.read_bytes()).hexdigest()
        self.page.write_text(f'''---
type: source
title: 参考文档
source_path: {self.raw}
sha256: {digest}
material_type: 课堂转写
reliability: 口语转写
ingested_at: 2026-11-09
status: ingested
tags: [证据]
---
# 参考文档
## 核心观点
记录两条不同位置的证据，不将口语视为已核实的事实。
## 关键概念
此处只核验原始素材的证据归档。
## 素材的可用边界
机器转写，未逐句听校，不支持独立事实确认。
## 证据摘录
- 「第一条逐字证据，包含明确的判断条件。」〔第 2 段「第一条逐字证据，包含…」〕
  可用于支持：第一条判断。
''')

    def test_physical_lines_and_wrapped_quotes(self):
        self.assertEqual(c.quote_lines(self.raw.read_text(), '第一条逐字证据，包含明确的判断条件。'), [3])
        self.assertEqual(c.quote_lines('标题\n\n连续证据\n包含下一行\n', '连续证据包含下一行'), [3])
        self.assertEqual(c.quote_lines('同一证据\n\n同一证据', '同一证据'), [1, 3])

    def test_document_spaces_parentheses_and_code_examples(self):
        link = c.format_reference(self.raw, 3, '参考文档')
        self.assertEqual(c.errors(link, self.page, self.root), [])
        self.assertEqual(c.references(link)[0]['line'], 3)
        self.assertEqual(c.references(f'`{link}`\n```md\n{link}\n```'), [])
        target = next(wiki_relations.links(link))[1]
        self.assertEqual(wiki_relations.resolve(target, 'markdown', 'source.md', {}, self.root),
                         (self.raw.name, '', 'local'))

    def test_bad_document_line_and_display_are_rejected(self):
        for link in [c.format_reference(self.raw, 0), c.format_reference(self.raw, 80),
                     c.format_reference(self.root / 'missing.md', 1),
                     c.format_reference(self.raw, 3).replace('第 3 行', '第 5 行')]:
            self.assertTrue(c.errors(link, self.page, self.root), link)

    def test_batch_default_output_is_idempotent_and_source_checks_quoted_line(self):
        self.source_page()
        before = self.raw.read_bytes()
        batch = 'tools/batch_locate_quotes.py'
        check = 'skills/wiki-source-page/scripts/verify_source_page.py'
        result = self.run_tool(batch, '--page', self.page, '--write')
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        written = self.page.read_text()
        self.assertNotIn('〔第', written)
        self.assertIn(c.format_reference(self.raw, 3, '参考文档'), written)
        self.assertEqual(self.run_tool(batch, '--page', self.page, '--write').returncode, 0)
        self.assertEqual(self.page.read_text(), written)
        self.assertEqual(self.raw.read_bytes(), before)
        valid = self.run_tool(check, '--page', self.page)
        self.assertEqual(valid.returncode, 0, valid.stdout + valid.stderr)
        self.page.write_text(written.replace('第 3 行', '第 5 行').replace('.md:3>', '.md:5>'))
        invalid = self.run_tool(check, '--page', self.page)
        self.assertEqual(invalid.returncode, 1, invalid.stdout + invalid.stderr)
        self.assertIn('起始行不包含本行摘录', invalid.stdout)


if __name__ == '__main__':
    unittest.main()
