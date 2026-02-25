def ONSquareTime(n):
    iterations = 0
    for i in range(0,n):
        for j in range(0,n):
            print("*", end =" ")
            iterations += 1
        print("")
    print("\n When n is ",n, "iterations = ", iterations,"\n")

ONSquareTime(5)