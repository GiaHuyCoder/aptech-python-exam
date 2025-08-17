import random

students = ["Huy","An","Trang","Linh","Tùng"]

scores = {student : random.randint(50,100) for student in students}

print("Danh sách điểm: ")
for s,sc in scores.items():
    print( f"{s}:{sc}")
    
print("Danh sách những học sinh > 75 điểm")
for s,sc in scores.items():
    if sc > 75:
        print(f"{s}:{sc}")
        
sorted_scores = dict(sorted(scores.items(),key=lambda x : x[1],reverse=True))

print("Danh sách theo thang điểm giảm dần: ")
for s,sc in sorted_scores.items():
    print(f"{s}:{sc}")

