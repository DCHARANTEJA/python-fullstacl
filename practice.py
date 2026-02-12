""" def test():
    try:
        return 10
    finally:
        return 20#here finally will override 10 and 20 is output
print(test()) """
""" text="namanaman"
left=0
right=len(text)-1
isPalindrome=True
while(left<right):
    if text[left] != text[right]:
        isPalindrome=False
        break
    left+=1
    right-=1
print(isPalindrome) """




