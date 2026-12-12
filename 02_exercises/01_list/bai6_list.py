noisy_signal = [10, 12, 50, 14, 15, 13, 60, 16]
smoothed_signal = []
for i in range(2, len(noisy_signal)):
    i = (noisy_signal[i-2] + noisy_signal[i-1] + noisy_signal[i]) / 3
    smoothed_signal.append(round(i, 2))
print(f"Danh sach su dung trung bình trượt (moving average) để làm mượt tín hiệu la: {smoothed_signal}")