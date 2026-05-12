import random

def generate_hypothesis():
    ideas = [
        "Stocks rebound after a 3% daily drop within 5 days",
        "High volume days predict positive next-day returns",
        "Stocks outperform after 3 consecutive down days"
    ]

    return {
        "hypothesis": random.choice(ideas),
        "time_window": "2y",
        "symbol": "AAPL"
    }