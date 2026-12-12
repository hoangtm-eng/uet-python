powers = [120, 155, 210, 195, 240, 180, 260, 140]# a list given by a task
dem = 0#count times over 200
exceeded_value = []
for value in powers:
    if value > 200:
        exceeded_value.append(value)
        dem += 1
print(f"So lan cong suat vuot nguong 200 Watt la: {dem}")
print(f"Danh sach moi chi chua cac muc cong suat vuot nguong do la: {exceeded_value}")