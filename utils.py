from config import *
import math

def simulate_year(adults_m, adults_f, keep_ratio, surface, cash):
    # ---------------------
    # Œufs pondus
    # ---------------------
    total_eggs = adults_f * EGGS_PER_FEMALE
    eggs_kept = int(total_eggs * keep_ratio)
    eggs_sold = total_eggs - eggs_kept

    # ---------------------
    # Calcul population future
    # ---------------------
    current_adults = adults_m + adults_f
    max_adults_allowed = surface // SURFACE_PER_ADULT
    available_places = max_adults_allowed - current_adults

    # Nouveaux adultes à ajouter cette année
    new_adults = min(eggs_kept, available_places)
    
    # ---------------------
    # Vente d'adultes si trop de monde
    # ---------------------
    excess_adults = max(0, (current_adults + eggs_kept) - max_adults_allowed)
    adults_to_sell = 0
    if excess_adults > 0:
        adults_to_sell = excess_adults
        sell_males = min(adults_m, adults_to_sell)
        adults_m -= sell_males
        adults_to_sell -= sell_males
        sell_females = min(adults_f, adults_to_sell)
        adults_f -= sell_females
        adults_to_sell -= sell_females
        cash += (sell_males + sell_females) * ADULT_SELL_PRICE

    # ---------------------
    # Ajout des nouveaux adultes issus des œufs gardés
    # ---------------------
    males_added = new_adults // 2
    females_added = new_adults - males_added
    adults_m += males_added
    adults_f += females_added

    # ---------------------
    # Nourriture et revenus œufs
    # ---------------------
    feed_cost = (adults_m + adults_f) * PRICE_ADULT_FEED
    revenue_eggs = eggs_sold * PRICE_EGG
    profit = revenue_eggs - feed_cost
    cash += profit

    # ---------------------
    # Achat de terrain si nécessaire
    # ---------------------
    needed_surface = (adults_m + adults_f) * SURFACE_PER_ADULT
    surface_to_buy = 0
    if needed_surface > surface:
        diff = needed_surface - surface
        blocks_needed = math.ceil(diff / BLOCK_SURFACE)
        surface_to_buy = blocks_needed * BLOCK_SURFACE
        cost = surface_to_buy * PRICE_TERRAIN
        if cash >= cost:
            cash -= cost
            surface += surface_to_buy
        else:
            surface_to_buy = 0  # pas assez de cash

    if DEBUG:
        print(f"DEBUG → M:{adults_m} F:{adults_f} Sold:{eggs_sold} Kept:{eggs_kept} "
              f"New:{new_adults} Surface:{surface} Bought:{surface_to_buy} Cash:{cash} AdultsSold:{adults_to_sell}")

    return adults_m, adults_f, eggs_sold, eggs_kept, profit, surface, surface_to_buy, cash, adults_to_sell
