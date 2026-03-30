import numpy as np

# paramètres
S0 = 100
K = 105
T = 1
r = 0.03
sigma = 0.20

# simulations
n_simulations = 10000
Z = np.random.normal(0,1,n_simulations)

ST = S0 * np.exp((r - 0.5*sigma**2)*T + sigma*np.sqrt(T)*Z)

print(ST[:10])

# payoff option call
payoff = np.maximum(ST - K, 0)

# prix option
option_price = np.exp(-r*T) * np.mean(payoff)

print("Prix estimé du call :", option_price)
volatilities = [0.1, 0.2, 0.3, 0.4]

for sigma in volatilities:
    Z = np.random.normal(0,1,n_simulations)
    ST = S0 * np.exp((r - 0.5*sigma**2)*T + sigma*np.sqrt(T)*Z)
    payoff = np.maximum(ST - K, 0)
    price = np.exp(-r*T) * np.mean(payoff)

    print("Volatilité :", sigma, "Prix option :", price)
    import matplotlib.pyplot as plt

plt.hist(ST, bins=50)
plt.axvline(K)
plt.title("Distribution du prix final simulé")
plt.xlabel("Prix final")
plt.ylabel("Fréquence")
plt.show()
strikes = [90,100,105,110,120]

for K in strikes:
    Z = np.random.normal(0,1,n_simulations)
    ST = S0*np.exp((r-0.5*sigma**2)*T + sigma*np.sqrt(T)*Z)
    payoff = np.maximum(ST-K,0)
    price = np.exp(-r*T)*np.mean(payoff)

    print("Strike",K,"→ prix option",price)