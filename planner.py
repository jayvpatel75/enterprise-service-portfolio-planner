"""Offline portfolio decision support. All bundled inputs are fictional."""
import argparse
import csv
import html
import json
from decimal import Decimal, InvalidOperation
from pathlib import Path

GATES = ('security', 'privacy', 'procurement', 'service_owner')

def number(row, key, integer=False):
    try:
        value = Decimal(str(row[key]))
    except (KeyError, InvalidOperation):
        raise ValueError(f'Invalid {key}') from None
    if not value.is_finite() or value < 0 or (integer and value != value.to_integral_value()):
        raise ValueError(f'Invalid {key}')
    return value

def analyze_service(row):
    counts = {k: number(row, k, True) for k in ('eligible', 'assigned', 'active_30d', 'survey_responses')}
    if not counts['active_30d'] <= counts['assigned'] <= counts['eligible']:
        raise ValueError('Require active_30d <= assigned <= eligible')
    if counts['survey_responses'] > counts['eligible']:
        raise ValueError('Survey responses exceed population')
    price = number(row, 'monthly_unit_cost')
    support = number(row, 'annual_support_cost')
    satisfaction = number(row, 'satisfaction')
    if satisfaction > 5 or (counts['survey_responses'] == 0 and satisfaction != 0):
        raise ValueError('Satisfaction must be 0..5, and 0 without responses')
    assigned, active, eligible = (counts[k] for k in ('assigned', 'active_30d', 'eligible'))
    return {
        'id': row['id'], 'name': row['name'],
        'adoption_pct': round(float(active / eligible * 100), 2) if eligible else None,
        'utilization_pct': round(float(active / assigned * 100), 2) if assigned else None,
        'annual_modeled_cost': float((assigned * price * 12 + support).quantize(Decimal('.01'))),
        'inactive_assigned': int(assigned - active),
        'annual_inactive_license_exposure': float(((assigned - active) * price * 12).quantize(Decimal('.01'))),
        'satisfaction': float(satisfaction) if counts['survey_responses'] else None,
        'survey_responses': int(counts['survey_responses']),
    }

def prioritize(item):
    reach, impact, confidence, effort = (number(item, k) for k in ('reach', 'impact', 'confidence', 'effort'))
    if confidence > 1 or effort <= 0 or impact > 3:
        raise ValueError('Require confidence 0..1, impact 0..3, effort > 0')
    if item['service_id'] == '' or not item['id']:
        raise ValueError('Missing identifier')
    if any(item[g] not in ('approved', 'pending', 'rejected') for g in GATES):
        raise ValueError('Unknown approval state')
    score = round(float(reach * impact * confidence / effort), 2)
    blockers = [g for g in GATES if item[g] != 'approved']
    return {**item, 'rice_score': score, 'decision': 'review_required' if blockers else 'eligible_for_planning', 'blockers': blockers}

def build(services, backlog):
    results = [analyze_service(row) for row in services]
    ids = [r['id'] for r in results]
    if len(ids) != len(set(ids)) or any(not x for x in ids):
        raise ValueError('Duplicate or blank service ID')
    ranked = [prioritize(row) for row in backlog]
    if len({r['id'] for r in ranked}) != len(ranked):
        raise ValueError('Duplicate backlog ID')
    if any(r['service_id'] not in ids for r in ranked):
        raise ValueError('Unknown service reference')
    ranked.sort(key=lambda r: (-r['rice_score'], r['id']))
    return {'disclaimer': 'SYNTHETIC DEMO. Modeled exposure is not realizable savings. No live tenant connection.', 'services': results, 'backlog': ranked}

def render(report):
    esc = lambda v: html.escape(str(v))
    service_rows = ''.join('<tr>' + ''.join(f'<td>{esc(v)}</td>' for v in (s['name'], s['adoption_pct'] if s['adoption_pct'] is not None else 'N/A', s['utilization_pct'] if s['utilization_pct'] is not None else 'N/A', f"${s['annual_modeled_cost']:,.2f}", f"${s['annual_inactive_license_exposure']:,.2f}", s['survey_responses'])) + '</tr>' for s in report['services'])
    backlog_rows = ''.join('<tr>' + ''.join(f'<td>{esc(v)}</td>' for v in (b['title'], b['rice_score'], b['decision'], ', '.join(b['blockers']) or 'None')) + '</tr>' for b in report['backlog'])
    return '''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Enterprise service portfolio</title>
<style>body{font:16px/1.55 system-ui,sans-serif;background:#f2f5fa;color:#172640;max-width:1200px;margin:40px auto;padding:0 24px}h1{font-size:36px}h2{margin-top:36px}aside{border-left:5px solid #bd7100;padding:16px;background:#fff5dd}table{border-collapse:collapse;width:100%;background:white}th,td{text-align:left;padding:14px;border-bottom:1px solid #d8e0eb}th{background:#172640;color:white}.scroll{overflow-x:auto}caption{text-align:left;padding:12px 0}footer{margin:32px 0}</style>
<header><p>PLATFORM SERVICES / DECISION SUPPORT</p><h1>Enterprise Service Portfolio Planner</h1></header><aside>''' + esc(report['disclaimer']) + '''</aside><main><h2>Adoption and cost model</h2><p>Adoption = active / eligible. Utilization = active / assigned. Annual cost includes assigned licenses and support. Zero denominators display N/A.</p><div class="scroll"><table><caption>Fictional 30-day service snapshot; costs in illustrative USD</caption><thead><tr><th scope="col">Service</th><th scope="col">Adoption %</th><th scope="col">Utilization %</th><th scope="col">Annual cost</th><th scope="col">Inactive exposure</th><th scope="col">Survey n</th></tr></thead><tbody>''' + service_rows + '''</tbody></table></div><h2>Prioritization with governance gates</h2><p>RICE = reach × impact × confidence / effort. A high score never overrides a pending or rejected review. Eligibility is a planning input, not deployment authorization.</p><div class="scroll"><table><caption>Illustrative backlog, ordered by RICE score</caption><thead><tr><th scope="col">Initiative</th><th scope="col">Score</th><th scope="col">Planning state</th><th scope="col">Unresolved gates</th></tr></thead><tbody>''' + backlog_rows + '</tbody></table></div></main><footer>Independent AI-assisted portfolio prototype. No university affiliation, real users, vendor quotes, or production outcomes.</footer></html>'

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--data-dir', type=Path, default=Path(__file__).parent / 'data')
    parser.add_argument('--out-dir', type=Path, default=Path(__file__).parent / 'output')
    args = parser.parse_args()
    try:
        with (args.data_dir / 'services.csv').open(encoding='utf-8', newline='') as stream:
            services = list(csv.DictReader(stream))
        backlog = json.loads((args.data_dir / 'backlog.json').read_text(encoding='utf-8'))
        report = build(services, backlog)
    except (ValueError, KeyError, OSError) as exc:
        parser.error(str(exc))
    args.out_dir.mkdir(parents=True, exist_ok=True)
    (args.out_dir / 'report.json').write_text(json.dumps(report, indent=2), encoding='utf-8')
    (args.out_dir / 'index.html').write_text(render(report), encoding='utf-8')
    print(f"Generated {args.out_dir / 'index.html'}")

if __name__ == '__main__':
    main()
