def grade(avg):
    if avg >= 85:
        return "A"
    elif avg >= 70:
        return "B"
    elif avg >= 50:
        return "C"
    else:
        return "Fail"

for avg in [85, 84.9, 70, 50, 49.5]:
    print(avg, grade(avg))

avg, fees_paid = 90, False
eligible = grade(avg) != "Fail" and fees_paid
print("Average", avg, "fees paid", fees_paid, "->", "eligible" if eligible else "not eligible")
