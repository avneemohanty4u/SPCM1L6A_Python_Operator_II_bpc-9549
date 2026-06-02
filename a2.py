# 1) Store values in `a`, `b`, and `c`.
a=8
b=3
c=5
# 2) Check if `a` is not equal to `b` using `!=` and print the result (True/False).
if a!=b:
    print("false")
else:
    print("true")
# 3) Check if `b` is not equal to `c` using `!=` and print the result (True/False).
if b!=c:
    print("false")
else:
    print("true")
# 4) Store two strings in `a` and `b`.
a="hello world"
b="i am a girl"
# 5) If `a` is not equal to `b`, print a message saying they are different.
if a!=b:
    print("they are different")
else:
    print("they are the same")
# 6) Store new numeric values in `a` and `b`.
a=1
b=7
# 7) Check this condition: (a equals 1) is not the same as (b equals 5).
#    - If exactly one of these comparisons is True, the condition becomes True.
#    - If the condition is True, print "Hello".
if not (a==1) == (b==5):
    print("hello")
# 8) Take an integer input from the user and store it in `a`.
a=int(input("number:"))
# 9) Check if `a` is not divisible by 2 (remainder is not 0).
#    - If true, print that `a` is not an even number (it is odd).
if a%2!=0:
    print("not even")
else:
    print('even')