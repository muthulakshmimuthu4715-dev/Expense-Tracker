bill=float(input("bill amount: "))
people=int(input("number of people: "))
tip_pct=10
total=bill*(1+tip_pct/100)
share=total/people   
print(f"float with tip: {total:.2f}")
print(f" each person says: {share:.2f}")
email="xxx@example.com"
clean=email.strip().lower()
print(clean)
print("username:", clean.split("@")[0])
print("valid ending:", clean.endswith(".com"))

      

           
            
            
            