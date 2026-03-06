def pyrmoug(simv):
    for i in range(12):
        print(simv, end= "")
    print()
    for i in range(3):
        print(simv, " " * 8, simv)
    for i in range(12):
        print(simv, end= "")

simv = input()
pyrmoug(simv)