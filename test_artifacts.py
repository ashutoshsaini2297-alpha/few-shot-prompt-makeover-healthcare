import csv,json,unittest
from pathlib import Path
class FewShotTests(unittest.TestCase):
 def test_dataset_and_examples_parse(self):
  with Path('evaluation_dataset.csv').open(newline='') as f: rows=list(csv.DictReader(f))
  examples=json.loads(Path('few_shot_examples.json').read_text())
  self.assertGreaterEqual(len(rows),8); self.assertGreaterEqual(len(examples),2)
  self.assertIn('critical_constraint',rows[0])
 def test_safety_method_mentions_critical_failures(self):
  s=Path('evaluation_method.md').read_text().lower(); self.assertTrue('critical' in s or 'dose' in s)
if __name__=='__main__': unittest.main()
