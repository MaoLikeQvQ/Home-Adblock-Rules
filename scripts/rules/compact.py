"""Remove domain rules covered by an existing suffix; never invent parents. MIT."""


def compact_domains(blocked, index=None):
    suffixes = {rule.split(',', 1)[1] for rule in blocked if rule.startswith('DOMAIN-SUFFIX,')}
    result, decisions = set(blocked), []
    for rule in sorted(blocked):
        kind, name, *_ = rule.split(',')
        if kind not in ('DOMAIN', 'DOMAIN-SUFFIX'):
            continue
        labels = name.split('.')
        # Choose the outermost existing suffix, which itself will be retained.
        stop = -1 if kind == 'DOMAIN' else 0
        parent = next(('.'.join(labels[i:]) for i in range(len(labels) - 1, stop, -1)
                       if '.'.join(labels[i:]) in suffixes), None)
        if parent is None:
            continue
        covering = 'DOMAIN-SUFFIX,' + parent
        result.remove(rule)
        decisions.append({
            'target': 'clash', 'rule': rule, 'decision': 'drop',
            'check_id': 'covered-domain', 'covered_by': covering,
            'reason': 'Matching scope is already covered by an existing suffix before global allow compilation',
            'origins': index.origins.get(('clash', 'block', rule), []) if index else [],
            'cover_origins': index.origins.get(('clash', 'block', covering), []) if index else [],
        })
    return result, decisions
