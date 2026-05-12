def critique(result):
    if result is None:
        return "Invalid result: backtester returned None"

    if not isinstance(result, dict):
        return "Invalid result type"

    critique = []

    if "error" in result:
        return "No valid signals — hypothesis may be too strict."

    if "trades" in result and result["trades"] < 10:
        critique.append("Low sample size → weak statistical validity")

    if "win_rate" in result and result["win_rate"] > 0.6:
        critique.append("Possible overfitting or selection bias")

    return " | ".join(critique) if critique else "Methodology looks reasonable"