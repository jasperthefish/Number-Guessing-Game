import random

# num_list = []
# for i in range(1,10):
#     num_list.append(i)
# print(num_list)

j_num = random.randint(1, 10)
h_num = int(input("The random integer will be between 1 and 10. Make your guess!: "))

while h_num < 0 or h_num > 11:
    h_num = int(input("Please state an integer between 1 and 100: "))
while h_num > 0 and h_num < j_num:
    h_num = int(input(f"The integer is greater than {h_num}. Guess a new integer: "))
while h_num > j_num and h_num < 11:
    h_num = int(input(f"The integer is less than {h_num}. Guess a new integer: "))
if h_num == j_num:
    print("You have guessed the integer correctly!")