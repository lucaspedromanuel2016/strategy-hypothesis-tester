def test_hypothesis(df):
    df = df.copy()

    # ensure correct column name safety
    df["return"] = df["close"].pct_change()

    print("Min return:", df["return"].min())
    print("Max return:", df["return"].max())

    signals = df[df["return"] < -0.01]

    print("Signals found:", len(signals))

    results = []

    for idx in signals.index:
        try:
            future_return = df.loc[idx:].iloc[1:6]["close"].pct_change().sum()
            results.append(future_return)
        except:
            continue

    # 🔥 IMPORTANT: ALWAYS RETURN SOMETHING
    return {
        "trades": len(results),
        "avg_return": sum(results) / len(results) if results else 0,
        "win_rate": len([r for r in results if r > 0]) / len(results) if results else 0
    }