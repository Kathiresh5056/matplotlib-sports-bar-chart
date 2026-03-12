import matplotlib.pyplot as plt

players = ["Virat", "Rohit", "Dhoni", "Gill", "Hardik"]

runs = [85, 76, 65, 90, 70]

plt.bar(players, runs)

plt.xlabel("Cricket Players")
plt.ylabel("Runs Scored")

plt.title("Runs Scored by Players in Match")

plt.show()