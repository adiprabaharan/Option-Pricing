import numpy as np
import pytest

from pricer.options import Call, Put
from pricer.market import Market
from pricer.BinomialPricer import BinomialPricer
from pricer.black_scholes import BlackScholes
from pricer.monte_carlo import MonteCarloPricer

def test_monte_carlo():
    m = Market(spot=100, rate=0.05, vol=0.2)
    c = Call(strike=100, expiry=1)
    p = Put(strike=100, expiry=1)
    mc = MonteCarloPricer(m, c, 100000)
    bc = BlackScholes(m, c).pricer()
    mp = MonteCarloPricer(m, p , 100000)
    bp = BlackScholes(m, p).pricer()
    assert abs(mc.pricer() - bc) < 3 * mc.stderror()
    assert abs(mp.pricer() - bp) < 3 * mp.stderror()
