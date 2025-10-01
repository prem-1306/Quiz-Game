questions = [
    ["What is the capital of Andhra Pradesh?", "Amaravati", "Hyderabad", "Vijayawada", "Visakhapatnam", 1],
    ["What is the capital of Arunachal Pradesh?", "Kohima", "Itanagar", "Gangtok", "Shillong", 2],
    ["What is the capital of Assam?", "Dispur", "Guwahati", "Agartala", "Imphal", 1],
    ["What is the capital of Bihar?", "Patna", "Gaya", "Ranchi", "Muzaffarpur", 1],
    ["What is the capital of Chhattisgarh?", "Bilaspur", "Raipur", "Korba", "Durg", 2],
    ["What is the capital of Goa?", "Panaji", "Vasco da Gama", "Margao", "Mapusa", 1],
    ["What is the capital of Gujarat?", "Ahmedabad", "Surat", "Gandhinagar", "Rajkot", 3],
    ["What is the capital of Haryana?", "Faridabad", "Gurugram", "Chandigarh", "Panipat", 3],
    ["What is the capital of Himachal Pradesh?", "Shimla", "Mandi", "Dharamshala", "Kullu", 1],
    ["What is the capital of Jharkhand?", "Jamshedpur", "Ranchi", "Dhanbad", "Bokaro", 2],
    ["What is the capital of Karnataka?", "Mysuru", "Bengaluru", "Mangalore", "Hubli", 2],
    ["What is the capital of Kerala?", "Kochi", "Thiruvananthapuram", "Kozhikode", "Alappuzha", 2],
    ["What is the capital of Madhya Pradesh?", "Bhopal", "Indore", "Jabalpur", "Ujjain", 1],
    ["What is the capital of Maharashtra?", "Mumbai", "Nagpur", "Pune", "Nashik", 1],
    ["What is the capital of Manipur?", "Imphal", "Aizawl", "Agartala", "Kohima", 1],
    ["What is the capital of Meghalaya?", "Shillong", "Imphal", "Kohima", "Gangtok", 1],
    ["What is the capital of Mizoram?", "Aizawl", "Agartala", "Imphal", "Shillong", 1],
    ["What is the capital of Nagaland?", "Kohima", "Dimapur", "Itanagar", "Shillong", 1],
    ["What is the capital of Odisha?", "Bhubaneswar", "Cuttack", "Puri", "Rourkela", 1],
    ["What is the capital of Punjab?", "Amritsar", "Chandigarh", "Ludhiana", "Patiala", 2],
    ["What is the capital of Rajasthan?", "Udaipur", "Jaipur", "Jodhpur", "Kota", 2],
    ["What is the capital of Sikkim?", "Gangtok", "Darjeeling", "Shillong", "Aizawl", 1],
    ["What is the capital of Tamil Nadu?", "Coimbatore", "Madurai", "Chennai", "Salem", 3],
    ["What is the capital of Telangana?", "Warangal", "Nizamabad", "Hyderabad", "Karimnagar", 3],
    ["What is the capital of Tripura?", "Agartala", "Aizawl", "Imphal", "Dispur", 1],
    ["What is the capital of Uttar Pradesh?", "Kanpur", "Varanasi", "Lucknow", "Agra", 3],
    ["What is the capital of Uttarakhand?", "Dehradun", "Haridwar", "Nainital", "Rishikesh", 1],
    ["What is the capital of West Bengal?", "Siliguri", "Darjeeling", "Kolkata", "Howrah", 3],
]
# Prize list
prizes = [
    100, 200, 300, 500, 1000,
    2000, 3000, 5000, 10000, 20000,
    40000, 80000, 160000, 320000, 640000,
    1250000, 2500000, 5000000, 10000000, 20000000,
    30000000, 50000000, 100000000, 200000000, 300000000,
    500000000, 750000000, 1000000000
]

for index,question in enumerate(questions):
    print(question[0])
    print(f" a .{question[1]}")
    print(f" b .{question[2]}")
    print(f" c .{question[3]}")
    print(f" d .{question[4]}")

    a=int(input("Enter the correct option (1 for a ,2 for b,3 for c,d for 4) -->  "))
    if question[5]==a:
        print(f"✅ Correct Answer! You won ₹{prizes[index]}")
    else:
        print(f"❌Incorrect Answer , correct answer is option {question[5]}:{question[question[5]]}")    
        print("better Luck Next Time!")
        break