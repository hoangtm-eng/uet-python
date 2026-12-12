raw_data = [35, 42, -999, 85, 90, -999, 41]#a list given by a task
clean_data = []#make an empty list
for data in raw_data:
    if data != -999:
        clean_data.append(data)#add data (different from -999) to the clean_data list
nhiet_do_trung_binh = sum(clean_data) / len(clean_data)#average temperature of the clean_data list
print(f"Nhiet do trung binh la: {nhiet_do_trung_binh}")#print average temperature