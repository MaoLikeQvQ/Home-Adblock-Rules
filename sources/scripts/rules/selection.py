"""Explicit source admission; reviewed sources never publish unlisted blocks. MIT."""
import datetime
import json

from .parsers import classical_rule, parse_adguard


def load_selections(path, sources):
    if not path.exists():
        if any(source.get('block_policy', 'all') == 'reviewed' for source in sources):
            raise ValueError('reviewed sources require config/reviewed-rules.json')
        return {}
    config = json.loads(path.read_text())
    if set(config) != {'schema_version', 'rules'} or config['schema_version'] != 1 or not isinstance(config['rules'], list):
        raise ValueError('invalid reviewed rule configuration')
    by_id = {source['id']: source for source in sources}
    result = {}
    for item in config['rules']:
        if set(item) != {'source_id', 'rule', 'app', 'reason', 'evidence', 'reviewed_on'}:
            raise ValueError('invalid reviewed rule fields')
        if not all(isinstance(value, str) and value.strip() for value in item.values()):
            raise ValueError('reviewed rule requires nonempty evidence and metadata')
        source = by_id.get(item['source_id'])
        if not source or source.get('block_policy') != 'reviewed':
            raise ValueError('reviewed rule refers to a source without reviewed admission')
        datetime.date.fromisoformat(item['reviewed_on'])
        if source['format'] == 'classical':
            normalized = {classical_rule(item['rule'])}
        else:
            normalized, allowed = parse_adguard(item['rule'])
            if allowed:
                raise ValueError('reviewed rule cannot be an allow exception')
        if normalized != {item['rule']}:
            raise ValueError('reviewed rule must be one normalized native block')
        entries = result.setdefault(source['id'], {})
        if item['rule'] in entries:
            raise ValueError('duplicate reviewed rule')
        entries[item['rule']] = item
    return result


def select_blocks(source, blocked, selections):
    policy = source.get('block_policy', 'all')
    if policy == 'all':
        return set(blocked), []
    if policy != 'reviewed':
        raise ValueError('unknown source block_policy: ' + str(policy))
    records = selections.get(source['id'], {})
    missing = set(records) - blocked
    if missing:
        raise ValueError(source['id'] + ': reviewed rules disappeared from pinned upstream: ' + repr(sorted(missing)))
    return set(records), [records[rule] for rule in sorted(records)]
