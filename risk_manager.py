from order_manager import get_positions

def calculate_average_price(direction):

    positions = get_positions()

    total_volume = 0
    weighted_price = 0

    for p in positions:
        if p.type == direction:
            total_volume += p.volume
            weighted_price += p.price_open * p.volume

    if total_volume == 0:
        return None, 0

    return weighted_price / total_volume, total_volume
