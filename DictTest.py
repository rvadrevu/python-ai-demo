# Dictionary - nested

financials = {
    "Q1": {"revenue": 50, "expense": 20},
    "Q2": {"revenue": 100, "expense": 40},
    "Q3": {"revenue": 80, "expense": 30},
    "Q3": {"revenue": -80, "expense": 30}
}

for quarter, data in financials.items():
    if data["revenue"]<0:
        continue
    print("Quarter :",quarter)
    print("Data :",data)
    margin = (data["revenue"]-data["expense"])/data["revenue"]*100
    print(f"{quarter}, Margin: {margin:.2f}",)

# Tuples are immutable, cannot change value

purple = (128, 0, 128)

print(purple[0])