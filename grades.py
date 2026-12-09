def grade(score: float,pass_mark: float=50)->str:
    """Return a letter grade for a score out of 100."""
    if score>=85:
        return"A"
    if score>= 70:
        return"B"
    if score>=pass_mark:
        return "c"
    return"F"
def summarize(*scores:float)->dict:
    return{
        "count": len(scores),
        "average": sum(scores)/len(scores),
        "best":max(scores),
    }
print(grade(91), grade(49), grade(45, pass_mark=40))
print(summarize(72,88,45))