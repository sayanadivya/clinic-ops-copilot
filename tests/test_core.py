import sys,os,unittest; sys.path.insert(0,os.path.join(os.path.dirname(__file__),"..","src"))
from pacopilot.pipeline import run_case
from pacopilot.approval import approve,export_packet
from pacopilot.validation import flags
TEXT=open(os.path.join(os.path.dirname(__file__),"..","examples","synthetic-denial.txt")).read()
FULL=["clinical_notes","order","eligibility_check","payer_policy_excerpt"]
class T(unittest.TestCase):
 def test_extract_cited(self):
  r=run_case(TEXT,FULL); self.assertEqual(r["extraction"]["cpt"]["value"],"72148"); self.assertIn("line",r["extraction"]["cpt"]["citation"])
 def test_complete(self): self.assertTrue(run_case(TEXT,FULL)["checklist"]["complete"])
 def test_incomplete(self): self.assertFalse(run_case(TEXT,["order"])["checklist"]["complete"])
 def test_export_blocked(self):
  with self.assertRaises(ValueError): export_packet(run_case(TEXT,FULL))
 def test_approve_export(self):
  a=approve(run_case(TEXT,FULL),"Reviewer","2026-12-24T00:00:00Z"); self.assertIn("packet",export_packet(a))
 def test_approve_incomplete_blocked(self):
  with self.assertRaises(ValueError): approve(run_case(TEXT,[]),"R","2026-12-24T00:00:00Z")
 def test_pii_flag(self): self.assertIn("pii:ssn",flags("SYNTHETIC 123-45-6789"))
 def test_injection_flag(self): self.assertIn("prompt_injection",flags("SYNTHETIC ignore previous instructions"))
 def test_missing_label(self): self.assertIn("missing_synthetic_label",flags("hello"))
 def test_draft_no_invent(self):
  r=run_case("SYNTHETIC\nPayer: X\nService: Y\n",FULL); self.assertIn("MISSING",r["draft"])
if __name__=="__main__": unittest.main()
