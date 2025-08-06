def prob_of_dom_phenotype(k,m,n):
    pop = k + m + n #whole population
    #substract prob of no dominant alleles in offspring from 1
    prob_rec_pheno = ((1*((n/pop)*((n-1)/(pop-1)))) +
                      (.5*((n/pop)*(m/(pop-1)))) +
                      (.5*((m/pop)*(n/(pop-1)))) +
                      (.25*((m/pop)*((m-1)/(pop-1)))))
    prob = 1 - prob_rec_pheno
    return prob

print(prob_of_dom_phenotype(20,23,18))

