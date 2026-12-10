"""Validate an Agent-authored semantic outline, without inferring topics."""
from copy import deepcopy
import hashlib
from pathlib import Path

PAGE_TYPES = {'source', 'concept', 'comparison', 'solution', 'entity', 'synthesis', 'note'}
KINDS = {'section', 'topic', 'entity', 'comparison', 'practice', 'context'}
ELEMENTS = {'definition', 'mechanism', 'characteristic', 'scope', 'boundary', 'condition',
            'process', 'example', 'comparison', 'tradeoff', 'conclusion', 'uncertainty'}


def page_type_context(root):
    path = Path(root) / 'index.md'
    text = path.read_text(encoding='utf-8')
    start = text.index('## 页面放在哪里')
    end = text.find('\n## ', start + 1)
    excerpt = text[start:end if end >= 0 else len(text)].strip()
    return {'path': 'index.md', 'line_start': text.count('\n', 0, start) + 1,
            'sha256': hashlib.sha256(excerpt.encode()).hexdigest(),
            'definitions_markdown': excerpt,
            'instruction': '先按这些页型职责识别主题、分论点与比较；有可复用行动判断时才评估note，写页前再读对应Skill。'}


def schema():
    return {
        'author_goal': '作者整篇要回答的问题',
        'reviewed_unit_ids': ['全文所有已回读单元ID'],
        'topics': [{
            'id': '稳定主题ID', 'parent_id': None, 'title': '章节/主题/比较名称',
            'kind': 'section|topic|entity|comparison|practice|context',
            'basis': 'explicit|inferred', 'structure_reason': '作者路标或内容归纳依据',
            'summary': '该主题的完整论点及其在全文中的作用',
            'unit_ids': ['该主题涉及的单元ID'], 'quotes': ['逐字结构路标或主题依据，至少8字'],
            'elements': [{'id': '要素ID', 'kind': 'definition|mechanism|characteristic|scope|boundary|condition|process|example|comparison|tradeoff|conclusion|uncertainty',
                          'content': '完整分论点，保留会改变理解或判断的细节', 'quotes': ['逐字证据，至少8字']}],
            'wiki_candidates': [{'page_type': 'concept|comparison|entity|solution|synthesis|source|note',
                                 'question': '这个主题能独立回答什么问题', 'reason': '为何适合此页型'}],
            'note_assessment': {'eligible': False, 'reason': '是否存在有条件、动作与边界的可迁移指导'},
        }],
        'relations': [{'from': '主题ID', 'to': '主题ID', 'relation': '并列、依赖、演进、举例或取舍等真实关系'}],
        'uncertainties': ['术语、缺失画面、ASR或归纳结构的疑点'],
    }


def context_view(outline, unit_ids):
    """Inject the whole structure, with relevant details but no repeated quotes."""
    if outline is None:
        return None
    topics = []
    for node in outline['topics']:
        view = {key: node[key] for key in ('id', 'parent_id', 'title', 'kind', 'basis', 'summary')}
        if set(unit_ids).intersection(node['unit_ids']):
            view.update(wiki_candidates=node['wiki_candidates'], note_assessment=node['note_assessment'],
                        elements=[{'id': e['id'], 'kind': e['kind'], 'content': e['content'],
                                   'lines': [f"{q['locator']['line_start']}-{q['locator']['line_end']}" for q in e['evidence']]}
                                  for e in node['elements']])
        topics.append(view)
    return {key: outline[key] for key in ('author_goal', 'source_path', 'source_sha256')} | {
        'topics': topics, 'relations': outline.get('relations', []),
        'uncertainties': outline.get('uncertainties', [])}


def validate(payload, content, units, locator):
    """Resolve every quote to the original full-text span and physical lines."""
    def text(value, name):
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f'outline {name} must be nonempty text')

    if not isinstance(payload, dict):
        raise ValueError('outline must be an object')
    text(payload.get('author_goal'), 'author_goal')
    known = {u['unit_id']: u for u in units}
    reviewed = payload.get('reviewed_unit_ids')
    if (not isinstance(reviewed, list) or any(not isinstance(i, str) for i in reviewed)
            or set(reviewed) != set(known) or len(reviewed) != len(known)):
        raise ValueError('outline must review every source unit exactly once')
    topics = payload.get('topics')
    if not isinstance(topics, list) or not topics:
        raise ValueError('outline needs topics, including context-only topics when appropriate')
    result, seen = deepcopy(payload), set()
    for node in result['topics']:
        if not isinstance(node, dict):
            raise ValueError('outline topic must be an object')
        ident = node.get('id')
        text(ident, 'topic id')
        if ident in seen or node.get('parent_id') is not None and (
                not isinstance(node['parent_id'], str) or node['parent_id'] not in seen):
            raise ValueError('outline topic IDs must be unique and parents must precede children')
        seen.add(ident)
        for field in ('title', 'summary', 'structure_reason'):
            text(node.get(field), field)
        if node.get('kind') not in KINDS or node.get('basis') not in {'explicit', 'inferred'}:
            raise ValueError(f'outline {ident}: invalid kind or structure basis')
        ids = node.get('unit_ids')
        if (not isinstance(ids, list) or not ids or any(not isinstance(i, str) for i in ids)
                or not set(ids).issubset(known)):
            raise ValueError(f'outline {ident}: unknown or empty unit_ids')

        def evidence(obj):
            quotes = obj.pop('quotes', None)
            if not isinstance(quotes, list) or not quotes:
                raise ValueError(f'outline {ident}: exact quotes are required')
            found = []
            for quote in quotes:
                if not isinstance(quote, str) or len(quote.strip()) < 8:
                    raise ValueError(f'outline {ident}: quote needs at least 8 characters')
                at = content.find(quote)
                if at < 0 or content.find(quote, at + 1) >= 0:
                    raise ValueError(f'outline {ident}: quote is missing or ambiguous in raw')
                end = at + len(quote)
                spans = sorted((known[i]['locator']['char_start'], known[i]['locator']['char_end']) for i in ids)
                cursor = at
                for first, last in spans:
                    if first <= cursor < last:
                        cursor = min(last, end)
                if cursor != end:
                    raise ValueError(f'outline {ident}: quote is outside declared source units')
                found.append({'quote': quote, 'locator': locator(content, at, end)})
            obj['evidence'] = found

        evidence(node)
        elements = node.get('elements')
        if not isinstance(elements, list):
            raise ValueError(f'outline {ident}: elements must be an array')
        element_ids = set()
        for item in elements:
            if not isinstance(item, dict):
                raise ValueError(f'outline {ident}: element must be an object')
            text(item.get('id'), 'element id')
            text(item.get('content'), 'element content')
            if item['id'] in element_ids or item.get('kind') not in ELEMENTS:
                raise ValueError(f'outline {ident}: duplicate element ID or invalid kind')
            element_ids.add(item['id'])
            evidence(item)
        note = node.get('note_assessment', {})
        if not isinstance(note, dict) or not isinstance(note.get('eligible'), bool):
            raise ValueError(f'outline {ident}: note eligibility needs an explicit boolean')
        text(note.get('reason'), 'note assessment reason')
        candidates = node.get('wiki_candidates')
        if not isinstance(candidates, list):
            raise ValueError(f'outline {ident}: wiki_candidates must be an array')
        for candidate in candidates:
            if not isinstance(candidate, dict) or candidate.get('page_type') not in PAGE_TYPES:
                raise ValueError(f'outline {ident}: invalid Wiki candidate')
            text(candidate.get('question'), 'candidate question')
            text(candidate.get('reason'), 'candidate reason')
            if candidate['page_type'] == 'note' and not note['eligible']:
                raise ValueError(f'outline {ident}: note candidate contradicts negative note assessment')
    relations = result.get('relations', [])
    if not isinstance(relations, list):
        raise ValueError('outline relations must be an array')
    for relation in relations:
        if not isinstance(relation, dict) or relation.get('from') not in seen or relation.get('to') not in seen:
            raise ValueError('outline relation references an unknown topic')
        text(relation.get('relation'), 'relation')
    if not isinstance(result.get('uncertainties', []), list):
        raise ValueError('outline uncertainties must be an array')
    return result


def coverage_errors(plan, outline):
    errors, seen = [], set()
    topics = {n['id']: n for n in outline['topics']}
    pages = {p['target_path']: p for p in plan.get('pages', [])}
    decisions = plan.get('topic_decisions')
    if not isinstance(decisions, list):
        return ['page plan needs topic_decisions for every outline topic']
    for row in decisions:
        if not isinstance(row, dict):
            errors.append('invalid topic decision')
            continue
        ident, decision = row.get('topic_id'), row.get('decision')
        if not isinstance(ident, str) or ident not in topics or ident in seen:
            errors.append(f'unknown or duplicate outline topic decision: {ident}')
            continue
        seen.add(ident)
        if decision not in {'covered', 'skip', 'review'} or not isinstance(row.get('reason'), str) or not row['reason'].strip():
            errors.append(f'topic {ident}: explicit disposition and reason are required')
        expected = {e['id'] for e in topics[ident]['elements']}
        ids = row.get('element_ids')
        if (not isinstance(ids, list) or any(not isinstance(i, str) for i in ids)
                or set(ids) != expected or len(ids) != len(expected)):
            errors.append(f'topic {ident}: decision must account for every outlined element')
        paths = row.get('target_paths')
        if not isinstance(paths, list) or any(not isinstance(p, str) or p not in pages for p in paths):
            errors.append(f'topic {ident}: unknown target page')
            continue
        if decision == 'covered':
            active = [pages[p] for p in paths if pages[p]['action'] in {'create', 'merge'}]
            types = {c['page_type'] for c in topics[ident]['wiki_candidates']}
            if not active or types and not any(p['page_type'] in types for p in active):
                errors.append(f'topic {ident}: covered needs a matching active Wiki page, not only a generic summary')
        elif decision == 'skip' and paths:
            errors.append(f'topic {ident}: skipped topic must not claim written pages')
    errors.extend(f'undecided outline topic: {ident}' for ident in sorted(set(topics) - seen))
    return errors
