temps = [30, 31, 32, 48, 49, 50, 72, 71]
for i in range(1, len(temps)):
    if temps[i] - temps[i-1] > 10:
        print(f"Dot bien tu {temps[i-1]} len {temps[i]}")