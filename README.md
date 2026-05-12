# 📊 Strategy Hypothesis Tester — Multi-Agent Research System

A multi-agent Python framework that generates, tests, and critiques trading hypotheses using historical market data.

> ⚠️ This project is for research and educational purposes only. It does NOT produce financial advice.

---

## 🧠 Overview

This system simulates an AI research pipeline:

1. **Proposer Agent** → Generates trading hypotheses  
2. **Tester Agent** → Backtests hypotheses using historical data  
3. **Critic Agent** → Evaluates methodology and statistical validity  
4. **Orchestrator** → Runs iterative research cycles  

---

## ⚙️ Tech Stack

- Python
- pandas
- yfinance
- Multi-agent orchestration (custom)
- GitHub for version control

---

## 🔁 Workflow


Hypothesis → Data Fetch → Backtest → Evaluation → Critique → Repeat


Each run produces structured logs for analysis.

---

## 📊 Example Output

```json
{
  "proposal": {
    "hypothesis": "Stocks rebound after 3% drop",
    "symbol": "AAPL"
  },
  "result": {
    "trades": 94,
    "avg_return": 0.012,
    "win_rate": 0.54
  },
  "critique": "Methodology looks reasonable"
}
📁 Project Structure

agents/
engine/
data/
logs/
main.py

⚠️ Limitations
Not a trading system
No predictive guarantees
Simple statistical backtesting only
Results are research artifacts, not signals
🚀 Future Improvements
LLM-powered hypothesis generation (OpenAI / Anthropic)
Dynamic strategy parser
Advanced metrics (Sharpe ratio, drawdown)
Vector memory for hypothesis tracking
📌 How to Run
pip install -r requirements.txt
python main.py
👤 Author

Independent AI & Quant Research Project (Lucas PEdro Manuel)