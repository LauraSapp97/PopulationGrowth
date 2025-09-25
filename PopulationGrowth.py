"""
Program: PopulationGrowth.py
Author: Laura McGinn
Last Update: 9/25/2025

The purpose of this program is to calculate the population of organisms that multiply at an exponential rate.
"""

#declare variables
init_num = 0
growth_rate = 0.0
hours_to_rate = 0
hours_to_grow = 0
counter = 0

#ask user for input
init_num = int(input("Enter the initial number of organisms: "))
growth_rate = float(input("Enter the rate of growth (a real number > 1): "))
hours_to_rate = int(input("Enter the number of hours to achieve the rate of growth: "))
hours_to_grow = int(input("Enter the total hours of growth: "))

#run a loop to calculate the exponential growth of organisms
for counter in range(hours_to_grow):
    if (counter % hours_to_rate) == 0:
        init_num = init_num * growth_rate
    counter += 1

#display final total of organisms
print("The total population is", f"{init_num:.0f}")