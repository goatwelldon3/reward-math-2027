"""Run independent numerical reference cases for the browser worksheets."""
from decimal import Decimal as D
import unittest

def expected_cost(volume, rtp, rebate, allowance=0):
    return max(0, volume-allowance) * (1-rtp) * (1-rebate)

def locked_offer(deposits):
    limits = (D('1'),D('0.5'),D('1'))
    if len(deposits) != len(limits) or any(v < 30 or v > 700 for v in deposits):
        raise ValueError("Each tier needs a separate eligible deposit between $30 and $700")
    matches = [a*b for a,b in zip(deposits,limits)]
    return sum(matches), (sum(deposits)+sum(matches))*40

def fee(amount, rate, discount):
    return amount * rate * (1-discount)

def credit(amount, verified, cost):
    extra=amount*D('0.05') if verified else D('0')
    return amount+extra,extra-cost

def shares(volume, edge, player_rate):
    base=volume*edge
    return base*D('0.10'),base*player_rate

class NumericalChecks(unittest.TestCase):
    def test_slot(self):
        self.assertEqual(expected_cost(1000, D('.96'), D('.5')),20)
    def test_allowance(self):
        self.assertEqual(expected_cost(1000, D('.999'), 0, 400),D('.60'))
        self.assertEqual(expected_cost(100, D('.999'), 0, 400),0)
    def test_three_matches(self):
        self.assertEqual(locked_offer([700]*3), (1750,154000))
        self.assertEqual(locked_offer([100]*3), (250,22000))
    def test_unqualified(self):
        for amounts in ([10,50,150], [50,50,701], [100]):
            with self.assertRaises(ValueError):
                locked_offer(amounts)
    def test_ten_percent_off_one_percent(self):
        self.assertEqual(fee(500,D('.01'),D('.10')),D('4.50'))
    def test_credit(self):
        self.assertEqual(credit(50,True,3),(D('52.50'),D('-.5')))
        self.assertEqual(credit(50,False,3),(50,-3))
    def test_commission_is_separate(self):
        self.assertEqual(shares(500,D('.02'),D('.15')),(1,D('1.5')))
        self.assertEqual(shares(500,D('.02'),0),(1,0))

if __name__ == '__main__':
    unittest.main()
