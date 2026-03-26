
my_string=input("Write your string ")

upper=my_string.upper()
lens=len(my_string)
words = len(my_string.split())
isFirstCharUp=my_string[0].isupper()

print(f"Count characters =  {lens}")
print(f"Count of words {words}")
print(f"String in upper: {upper}")
print(f"Is start from big Char: {isFirstCharUp}")