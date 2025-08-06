months = 100
rab_lifespan = 20

rabs_born = []
one_m = []
b_pairs = []
dead_rabs = []

bpairs = 1
month = 1

while month <= months: #order MATTERS -- age up rabs first
    if month == 1: #1 bp
        baby_rabs = bpairs*1 #adults have 1 pair
        rabs_born.append(baby_rabs) #add to list
        b_pairs.append(bpairs) #add bp data for month to list
        one_m.append(0) #no teen rabbits
        dead_rabs.append(0) #no dead rabbits
        month += 1 #end month
    if month == 2: #1 bp
        teen_rabs = rabs_born[-1]  #age up rabs born last month
        one_m.append(teen_rabs)  #add teen rabs to list
        baby_rabs = bpairs*1  #adults reproduce
        rabs_born.append(baby_rabs)  #add babies to list
        b_pairs.append(bpairs)  #add bp data for month to list
        dead_rabs.append(0) #no dead rabbits
        month += 1  # end month
    if month > 2 and month < rab_lifespan: #first month with new breeding pairs
        bpairs += one_m[-1]  #age up teen rabbits
        b_pairs.append(bpairs) #add bp data for month
        teen_rabs = rabs_born[-1]  #age up rabs born last month
        one_m.append(teen_rabs)  #add teen rabs to list
        baby_rabs = bpairs * 1  #adults reproduce
        rabs_born.append(baby_rabs)  #add babies to list
        dead_rabs.append(0)  #no dead rabbits
        month += 1  # end month
    if month == rab_lifespan:
        bpairs += one_m[-1] #age up teen rabbits
        b_pairs.append(bpairs)  # add bp data for month
        teen_rabs = rabs_born[-1]  #age up rabs born last month
        one_m.append(teen_rabs)  #add new teen rabs to list
        #rabbits reproduce
        baby_rabs = bpairs*1
        rabs_born.append(baby_rabs) #add babies
        dead_rabs.append(1) #original breeding pairs dies
        month += 1 #end month
    if month > rab_lifespan:
        bpairs -= dead_rabs[-1] #removes rabbits that died after reproducing last month
        bpairs += one_m[-1] #teen rabs add to breeding pairs
        b_pairs.append(bpairs) #add bp data AFTER subtracting dead and aging up teens
        teen_rabs = rabs_born[-1]  # age up rabs born last month
        one_m.append(teen_rabs)  # add new teen rabs to list
        #rabbits reproduce
        baby_rabs = bpairs*1 #adults reproduce
        rabs_born.append(baby_rabs) #adds babies
        death_index = rab_lifespan+1
        rabbits_die = rabs_born[-death_index]
        dead_rabs.append(rabbits_die)
        month += 1 #end month

print("Breeding pairs for month " + str(months) + " is: " + str(b_pairs[-1]))
print()
print("Breeding pairs: ", end='')
print(b_pairs)
print("Rabbits born: ", end='')
print(rabs_born)
print("Teen rabbits: ", end='')
print(one_m)
print("Rabbits dead: ", end ='')
print(dead_rabs)