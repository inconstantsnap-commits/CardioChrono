import unittest
from discovery.search import normalize,tasks,DEADLINE
class DiscoveryTests(unittest.TestCase):
 def test_pmc(self):
  r=list(normalize('europe_pmc',{'resultList':{'result':[{'doi':'10.1/a','title':'HF','source':'MED','id':'1'}]}}));self.assertEqual(r[0][0],'10.1/a')
 def test_tasks(self): self.assertEqual(len(list(tasks())),30)
 def test_deadline(self): self.assertEqual(DEADLINE.isoformat(),'2026-12-01T05:59:00+00:00')
if __name__=='__main__': unittest.main()
