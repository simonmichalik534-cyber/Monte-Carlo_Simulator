import numpy as np

rng = np.random.default_rng()

def generate_random_shock(): #Erzegut eine Zufälligen Wert Z
    Z = random.randint(0,1)
    return Z


def calculate_next_price(current_price, mu, sigma, dt, Z): #berechnet den nächsten Aktienkurs mithilfe von GBM-Formel
    value = current_price * np.exp()


def simulat_gbm_path(): #wiederholt die Berechnungen über einen festen Zeitraum
    pass