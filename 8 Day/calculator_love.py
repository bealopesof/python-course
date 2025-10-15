def calculate_love_score(name1, name2):
    combined_names = name1 + name2
    lower_names = combined_names.lower() 
    
    t = lower_names.count("t")
    r = lower_names.count("r")
    u = lower_names.count("u")
    e = lower_names.count("e")
    
    total_true = t + r + u + e 
    
    l = lower_names.count("l")
    o = lower_names.count("o")
    v = lower_names.count("v")
    e = lower_names.count("e")
    
    total_love = l + o + v + e 
    
    total_all_love = int(str(total_true) + str(total_love))
    
    print(total_all_love)
    

calculate_love_score(name1="Angela", name2="Bea")
    