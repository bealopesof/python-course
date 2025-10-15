capitals = {
    "France": "Paris", 
    "Germany": "Berlin", 
}

# travel_log = {
#     "France": ["Paris", "Lyon", "Marseille"],
#     "Germany": ["Berlin", "Munich", "Frankfurt"],
# } 


#print(travel_log["France"][1])

nested_list = ["A", "B", ["C", "D"]]

#print(nested_list[2][1])

travel_log = {
    "France": {
        "num_times_visited": 12,
        "cities_visited": ["Paris", "Lyon", "Marseille"]
    },
    "Germany": {
        "num_times_visited": 5,
        "cities_visited": ["Berlin", "Munich", "Frankfurt"]
    }
} 

print(travel_log["Germany"]["cities_visited"][2])