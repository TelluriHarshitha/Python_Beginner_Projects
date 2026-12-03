import random

guess=random.randint(1,100)
while True:
  n=int(input("Guess Number Between 1 to 100"))
  if guess==n:
    print("Congratulations!You guessed the number.")
    break
  else:
    if n<guess:
      print("Too Low")
    else:
      print("Too high")
