def expected_offspring(a,b,c,d,e,f):
    a_dom_kids = 2*1*a
    b_dom_kids = 2*1*b
    c_dom_kids = 2*1*c
    d_dom_kids = 2*.75*d
    e_dom_kids = 2*.5*e
    f_dom_kids = 2*0*f
    dom_kids = a_dom_kids + b_dom_kids + c_dom_kids + d_dom_kids + e_dom_kids + f_dom_kids
    return dom_kids

print(expected_offspring(18615,16163,19331,18886,18578,19851))