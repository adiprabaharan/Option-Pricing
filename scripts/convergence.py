from pricer.options import Call
from pricer.market import Market
from pricer.BinomialPricer import BinomialPricer
from pricer.black_scholes import BlackScholes   # use your actual file name
import matplotlib.pyplot as plt
import numpy as np

m = Market(spot=100, rate=0.05, vol=0.2)
c = Call(strike=100, expiry=1)

n = []

for i in range(1,200):
    n.append(BinomialPricer(m, c, i).pricer())

plt.plot(range(1,200), n, label="binomial")
plt.axhline(BlackScholes(m, c).pricer(), color="red", linestyle="--", label="BlackScholes price")
plt.xlabel("time")
plt.ylabel("value")
plt.legend()
plt.savefig("convergence.png", dpi=150)
plt.show()