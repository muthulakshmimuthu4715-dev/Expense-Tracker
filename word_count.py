text="the quick brown fox jumbs over the lazy dog the end"
counts={}
for word in text.split():
    counts[word]=counts.get(word,0)+1
    top=sorted(counts.items(),key=lambda pair: pair[1],reverse=True)[:3]
    print(top)
    students={
        "asha": {"marks": [82,91,77]},
        "ravi": {"marks": [65,70,58]},
    }
    averages={name: sum(d["marks"])/ len(d["marks"]) for name,d in students.items()}
print(averages)
python_batch={"asha", "ravi", "meena"}
ai_batch={"ravi","john"}
print("In boyh batches:",python_batch & ai_batch)

                                                            