
import sys,os,unittest; sys.path.insert(0,os.path.join(os.path.dirname(__file__),"..","src"))
from pacopilot.triage import triage
class T(unittest.TestCase):
 def test_urgent(self): self.assertEqual(triage("SYNTHETIC chest pain")["priority"],"P0")
 def test_billing(self): self.assertEqual(triage("SYNTHETIC insurance denial question")["category"],"billing_priorauth")
 def test_sched(self): self.assertEqual(triage("SYNTHETIC reschedule appointment")["category"],"scheduling")
 def test_general(self): self.assertEqual(triage("SYNTHETIC parking hours?")["category"],"general")
if __name__=="__main__": unittest.main()
