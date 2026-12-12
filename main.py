import pandas as pd

print("================================")
print("       FX_HASAN_143 BOT")
print("       QUOTEX ANALYSIS M1")
print("================================")

# Load market candle data
df = pd.read_csv("candles.csv")

for col in ["open", "high", "low", "close"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

df = df.dropna(subset=["close"])

if len(df) < 30:
    print("WAIT: Need at least 30 candles")
    raise SystemExit

# EMA calculation
df["EMA9"] = df["close"].ewm(
    span=9, adjust=False
).mean()

df["EMA21"] = df["close"].ewm(
    span=21, adjust=False
).mean()

# RSI calculation
delta = df["close"].diff()
gain = delta.clip(lower=0)
loss = -delta.clip(upper=0)

avg_gain = gain.ewm(
    alpha=1/14, min_periods=14, adjust=False
).mean()

avg_loss = loss.ewm(
    alpha=1/14, min_periods=14, adjust=False
).mean()

rs = avg_gain / avg_loss
df["RSI"] = 100 - (100 / (1 + rs))

last = df.iloc[-1]

ema9 = last["EMA9"]
ema21 = last["EMA21"]
rsi = last["RSI"]

# Signal analysis
if pd.isna(rsi):
    signal = "WAIT"

elif ema9 > ema21 and 50 < rsi < 70:
    signal = "BUY"

elif ema9 < ema21 and 30 < rsi < 50:
    signal = "SELL"

else:
    signal = "WAIT"

print("PAIR: EUR/USD")
print("TIMEFRAME: M1")
print("SIGNAL:", signal)
print("EMA 9:", round(ema9, 5))
print("EMA 21:", round(ema21, 5))
print("RSI:", round(rsi, 2))

print("================================")
print("Analysis completed.")
