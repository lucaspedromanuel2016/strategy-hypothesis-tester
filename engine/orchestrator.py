from engine.data_loader import get_stock_data
from engine.backtester import test_hypothesis
from agents.proposer import generate_hypothesis
from agents.critic import critique

def run_cycle():
    proposal = generate_hypothesis()

    df = get_stock_data(proposal["symbol"], proposal["time_window"])
    result = test_hypothesis(df)

    review = critique(result)

    return {
        "proposal": proposal,
        "result": result,
        "critique": review
    }