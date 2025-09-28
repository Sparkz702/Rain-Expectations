import scipy.stats as stats

# Expected number of rainy days (λ)
lam = 10  

# 1. Probability of 12 or more rainy days
p_ge_12 = 1 - stats.poisson.cdf(11, lam)

# 2. Probability of observing between 12 and 18 rainy days (inclusive)
p_12_to_18 = stats.poisson.cdf(18, lam) - stats.poisson.cdf(11, lam)

print("P(X >= 12) =", p_ge_12)
print("P(12 <= X <= 18) =", p_12_to_18)
