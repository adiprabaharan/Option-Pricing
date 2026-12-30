import numpy as np
from scipy.stats import norm

from pricer.options import Call, Put

class MonteCarloPricer():
    def __init__(self, m, c, M, antithetic):
        #m is market
        #c is call
        self.paths = M
        self.option = c
        self.s0 = m.spot
        self.k = c.strike
        self.r = m.rate
        self.vol = m.vol
        self.t = c.expiry
        self.antithetic = antithetic

    def pricer(self):
        if self.antithetic:
            self.p_positive = np.random.default_rng(42).standard_normal(0.5*self.paths)
            self.p_negative = -1 * self.p_positive
            self.p_positive_payoffs= self.option.payoff(self.s0 * np.exp((self.r - self.vol**2 * 0.5) * self.t  + self.vol * np.sqrt(self.t) * self.p_positive))
            self.p_negative_payoffs= self.option.payoff(self.s0 * np.exp((self.r - self.vol**2 * 0.5) * self.t  + self.vol * np.sqrt(self.t) * self.p_negative))
            self.averages = 0.5*(self.p_positive_payoffs + self.p_negative_payoffs)
            return np.exp(-1 * self.r * self.t) * self.averages
            
        else:
            self.p = self.option.payoff(self.s0 * np.exp((self.r - self.vol**2 * 0.5) * self.t  + self.vol * np.sqrt(self.t) * np.random.default_rng(42).standard_normal(self.paths)))
            self.price = np.exp(-1 * self.r * self.t) * np.mean(self.p)
            return self.price 

    def stderror(self):
        if self.antithetic:
            return np.exp(-1 * self.r * self.t) * self.averages.std(ddof=1) / np.sqrt(0.5 * self.paths)
        else:
            return np.exp(-1 * self.r * self.t) * self.p.std(ddof=1) / np.sqrt(self.paths)
        