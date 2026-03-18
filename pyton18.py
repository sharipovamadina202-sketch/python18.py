for x in range(1,11):
    print()
    for y in range(1,11):
        if  x+y<=6 or y-x>4 or x-y>=5 or x+y>15 :
          print("")
          print("*", end ="  ")
        else:
            print(" ", end ="  ")


