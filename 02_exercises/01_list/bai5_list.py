rpms = [1500, 3200, 2800, 4100, 3900, 4100, 2100]
diffs_from_max = []
min_diff = 0
for i in rpms:
    diff_from_max = max(rpms) - i
    if diff_from_max != 0:
        diffs_from_max.append(diff_from_max)
gia_tri_lon_thu_hai = max(rpms) - min(diffs_from_max)
print(f"Gia tri lon thu hai trong danh sach la: {gia_tri_lon_thu_hai:.0f}")