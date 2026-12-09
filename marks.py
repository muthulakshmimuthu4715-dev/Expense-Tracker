marks=[72,88,45,91,60]
marks.append(79)
marks.sort(reverse=True)
top3=marks[:3]
average=sum(marks)
print("tpo 3:", top3)
print(f"Average: {average:.1f}")
for rank,mark in enumerate(marks,start=1):
    print(rank, mark)
    location=(12.97,77.59)
    lat,lon=location
    print(f"latitude{lat}, longitude{lon}")

