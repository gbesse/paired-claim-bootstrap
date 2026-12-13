import unittest
from paired_claim_bootstrap import run

class DecemberRegression(unittest.TestCase):
    def test_block_dominance_visible_in_pooled_mean(self):
        rows=[{"id":str(i),"a":0,"b":1,"block":"large"} for i in range(4)]
        rows.append({"id":"singleton","a":0,"b":0,"block":"small"})
        r=run({"pairs":rows,"replicates":100})
        self.assertEqual(r["block_size_summary"],{"smallest":1,"largest":4,"largest_share":0.8})
        self.assertEqual(r["paired_mean_b_minus_a"],0.8)
