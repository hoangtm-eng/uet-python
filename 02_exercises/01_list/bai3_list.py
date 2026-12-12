measured_temps = [28.0, 30.5, 29.0, 31.2, 27.8]
real_temps = []
for temps in measured_temps:
    temps += 2.5
    real_temps.append(temps)
print(f"Nhiet do cao nhat sau khi da hieu chinh la: {max(real_temps)}")
print(f"Nhiet do thap nhat sau khi da hieu chinh la: {min(real_temps)}")