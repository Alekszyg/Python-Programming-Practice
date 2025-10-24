def inf_frac(n):
    if n==1:
        return 0
    return 1/n + inf_frac(n-1)
    
  

        
    
     
for x in range(1,21):
    print(inf_frac(x))
