import copy
import unittest
from planner import analyze_service, build, prioritize, render

class PlannerTests(unittest.TestCase):
    def setUp(self):
        self.service = dict(id='s1', name='Service', eligible='100', assigned='80', active_30d='60', monthly_unit_cost='10', annual_support_cost='400', survey_responses='10', satisfaction='4')
        self.item = dict(id='b1', service_id='s1', title='Onboard', reach=100, impact=2, confidence=0.8, effort=4, security='approved', privacy='approved', procurement='approved', service_owner='approved')

    def test_known_business_case(self):
        result = analyze_service(self.service)
        self.assertEqual((result['adoption_pct'], result['utilization_pct']), (60, 75))
        self.assertEqual(result['annual_modeled_cost'], 10000)
        self.assertEqual(result['annual_inactive_license_exposure'], 2400)

    def test_zero_populations(self):
        self.service.update(eligible='0', assigned='0', active_30d='0', survey_responses='0', satisfaction='0')
        result = analyze_service(self.service)
        self.assertIsNone(result['adoption_pct'])
        self.assertIsNone(result['utilization_pct'])
        self.assertIsNone(result['satisfaction'])

    def test_impossible_usage(self):
        self.service['active_30d'] = '81'
        with self.assertRaises(ValueError): analyze_service(self.service)

    def test_nonfinite_negative_fractional(self):
        for key, value in [('monthly_unit_cost','NaN'), ('eligible','Infinity'), ('assigned','-1'), ('active_30d','1.5'), ('satisfaction','6')]:
            with self.subTest(key=key):
                row = {**self.service, key:value}
                with self.assertRaises(ValueError): analyze_service(row)

    def test_gate_overrides_high_score(self):
        self.item.update(reach=10000, privacy='pending')
        result = prioritize(self.item)
        self.assertEqual(result['decision'], 'review_required')
        self.assertIn('privacy', result['blockers'])

    def test_rejected_gate(self):
        self.item['security']='rejected'
        self.assertEqual(prioritize(self.item)['decision'], 'review_required')

    def test_rice_and_invalid_inputs(self):
        self.assertEqual(prioritize(self.item)['rice_score'], 40)
        for key, value in [('effort',0), ('confidence',1.1), ('impact',4), ('privacy','unknown')]:
            with self.subTest(key=key):
                with self.assertRaises(ValueError): prioritize({**self.item, key:value})

    def test_references_duplicates_and_ties(self):
        with self.assertRaises(ValueError): build([self.service, self.service], [])
        with self.assertRaises(ValueError): build([self.service], [self.item, self.item])
        with self.assertRaises(ValueError): build([], [self.item])
        second = {**self.item, 'id':'a1'}
        self.assertEqual(build([self.service], [self.item, second])['backlog'][0]['id'],'a1')

    def test_untrusted_html_escaped(self):
        self.service['name']='<script>alert(1)</script>'
        result=render(build([self.service],[self.item]))
        self.assertNotIn('<script>',result)
        self.assertIn('&lt;script&gt;',result)

if __name__ == '__main__': unittest.main()
