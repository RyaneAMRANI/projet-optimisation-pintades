from utils import simulate_year
from config import YEARS, INITIAL_MALES, INITIAL_FEMALES, INITIAL_SURFACE, INITIAL_CASH

def simulate_strategy(egg_keep_ratio):
    adults_m = INITIAL_MALES
    adults_f = INITIAL_FEMALES
    surface = INITIAL_SURFACE
    cash = INITIAL_CASH

    history = []
    total_profit = 0.0

    for year in range(1, YEARS + 1):
        adults_m, adults_f, eggs_sold, eggs_kept, profit_year, surface, surface_bought, cash, adults_sold = simulate_year(
            adults_m, adults_f, egg_keep_ratio, surface, cash
        )
        total_profit += profit_year
        history.append([
            year,
            adults_m,
            adults_f,
            eggs_sold,
            eggs_kept,
            profit_year,
            surface,
            surface_bought,
            cash,
            adults_sold
        ])

    return total_profit, history

def optimize_strategy():
    best_profit = float('-inf')
    best_ratio = 0
    best_history = None

    for i in range(0, 11):
        ratio = i / 10
        profit, hist = simulate_strategy(ratio)
        if profit > best_profit:
            best_profit = profit
            best_ratio = ratio
            best_history = hist

    return best_ratio, best_profit, best_history

































