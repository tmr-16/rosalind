rabbit_breeding_pairs = [] #empty of breeding pairs
rabbits_born_list = [] #empty list of rabbits born each mon

def rabbit_repro(n, k): #n - months
    breeding_pairs = 1 #begin w/ 1 breeding pair
    for months in range(n):
        if months>1:
            two_month_rabbits = rabbits_born_list[-2]
            breeding_pairs += two_month_rabbits #adds 2 mon old rabbits to breeding pairs
            rabbits_born = breeding_pairs*k #each pair produces k pairs
            rabbits_born_list.append(rabbits_born) #keeps track of rabbits born each month
            rabbit_breeding_pairs.append(breeding_pairs) #keeps track of breeding pairs each month
        else:
            breeding_pairs += 0
            rabbits_born_list.append(k)
            rabbit_breeding_pairs.append(1)
    return breeding_pairs

n = int(input("Months (n >= 40): "))
k = int(input("Litter size(k >= 5): "))

print(rabbit_repro(n, k))
print("Breeding pairs: ", end = "")
print(rabbit_breeding_pairs)
print("Rabbits born: ", end = "")
print(rabbits_born_list)

