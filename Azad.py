##import random
##a = [random.randint(0, 100) for i in range(10)]
##print(a)

##ededler = [int(x) for x in input().split()]
##print(ededler)

#1
##Tuple = (4, 6, 3, 9, 12, 24, 24, 76, 63)
##for i in range(len(Tuple)):
##    if Tuple[i] == 24:
##        print(i, end =' ')
#2
##Tuple = (4, 6, 3, 9, 12, 24, 24, 76, 63)
##for i in Tuple:
##    if i % 3 == 0:
##        print(i, end = ' ')

##ededler = [int(x) for x in input().split()]
##max = float("-inf")
##t = []
##for i in range(1,len(ededler)):
##    if max < ededler[i]:
##        max = ededler[i]
##        t += [max]
##print(t[-2])

##ededler = [int(x) for x in input().split()]
##t = []
##for i in range(len(ededler)-1, -1, -1):
##    t += [ededler[i]]
##print(t)

#3
##ededler = [int(x) for x in input().split()]
##t = []
##for i in ededler:
##    t += [i + 5]
##print(t)

#4
##ededler = [int(x) for x in input().split()]
##t = []
##for i in ededler:
##    if i % 2 !=0:
##        t += [i]
##print(t)

#5
##import random
##a = [random.randint(0, 11) for i in range(10)]
##max = float("-inf")
##min = float("+inf")
##imax = 0
##imin = 0
##f = 1
##for i in range(len(a)):
##    f = f * a[i]
##    if max < a[i]:
##        max = a[i]
##        imax = i
##    if min > a[i]:
##        min = a[i]
##        imin = i
##    
##print(a, sum(a), f, sum(a)/len(a), max, imax, min, imin)

#6
##import random
##a = [random.randint(0, 101) for i in range(10)]
##s = 0
##count1=0
##t = 0
##count2=0
##for i in a:
##    if i < 50:
##        s+=i
##        count1+=1
##    else:
##        t+=i
##        count2+=1
##print("(0, 50)-", s/count1, "[50, 100]-", t/count2)

#7
##a =[]
##for i in range(1, 16):
##    a+= [i**2]
##print("Ilk 5 element=", a[:5],"Son 5 element=", a[10:])

#9
##List1 = [int(x) for x in input().split()]
##List2 = [int(x) for x in input().split()]
##for n in range(len(List1)):
##        for k in range(len(List2)):
##            if List1[n] == List2[k]:
##                print("var")
##                break
##print("yoxdur")

            

