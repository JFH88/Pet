contestantGrades = []

for i in range(5):
    newGrades = input().split()
    newGrades = sum([int(j) for j in newGrades])
    contestantGrades.append(newGrades)

print(contestantGrades.index(max(contestantGrades))+1, max(contestantGrades))