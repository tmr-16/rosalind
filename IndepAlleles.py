k = int(input("K (0-7): ")) #generation num
n = int(input("N (0-2^k): ")) #num of AaBb individuals

#for all pairings - prob of AaBb is .25

gen_pop = 2**k #num of kids in generation
prob_values = [] #empty list for probability values

for x in range (0,n): #prob of 0 to n-1 AaBb individuals
    gen_values = [] #empty list of prob of 0 to k-1 AaBb individuals
    for kids in range(0,gen_pop):
        gen_values.append(.75) #append .75 by default
    #make x changes per list - 0 in 0, 1 in 1, 2 in 2
    for indices in range(0,x):
        gen_values[indices] = 0.25
    prob_values.append(gen_values)

import math

prob_products = [] #empty list for products of individual lists - WORKS
for lists in prob_values: #WORKS
    product_value = 1
    occ = lists.count(.25)
    total = len(lists)
    for value in lists:
        product_value = product_value*value
    product_comb = product_value * math.comb(total,occ)
    prob_products.append(product_comb)

print(prob_values)
print(prob_products)

probability_answer = 1 - sum(prob_products)
print("Probability of " + str(n) + " AaBb individuals in the " + str(k) + " generation is: ")
print(str(probability_answer))