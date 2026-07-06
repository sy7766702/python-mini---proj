#QUIZ APPLICATION SYSTEM

Question =  [
    {
        "q" : "what is capital city of india?",
        "options" : {
        "A" : "delhi",
        "B" : "Hyderabad",
        "C" : "Kerala",
        "D" : "tamil nadu"
   },
   "answer" : "A"

},
{
       "q" : "How many states in india?",
       "options" : {
        "A" : 26,
        "B" : 25,
        "C" : 28,
        "D" : 30
    },
    "answer" : "C"
},
{
       "q" : "who is prime minister of india?",
       "options" : {
        "A" : "X garu",
        "B" : "narendra modi garu",
        "C" : "y - garu",
        "D" : "none"
    },
    "answer" : "B"
},
{
      "q" : "Who is known as the Father of the Nation in India?",
      "options" : {
        "A" : "mahatma gandhi",
        "B" : "nehru",
        "C" : "shastri",
        "D" : "bhagat singh"
    },
    "answer": "A"
},
{
        "q" : "What is the national animal of India?",
        "options" : {
        "A" : "tigar",
        "B" : "lion",
        "C" : "deer",
        "D" : "bengal tigar"
    },
    "answer" : "D"
},
{
       "q" : "Which is the largest ocean in the world?",
       "options" : {
        "A" : "pacific ocean",
        "B" : "indian ocean",
        "C" : "arctic ocean",
        "D" : "atantartican ocean"
    },
    "answer" : "A"
},
{
    "q" : "Which river is known as the Ganga of South India?",
    "options" : {
        "A" : "Yamuna",
        "B" : "ganga",
        "C" : "saraswati",
        "D" : "sindhu"
    },
    "answer" : "B"
},
{
    "q" : "How many continents are there in the world?",
    "options" : {
        "A" : 5,
        "B" : 6,
        "C" : 7,
        "D" : 4
    },
    "answer" : "C"
},
{
    "q" : "Which is the largest democracy in the world?",
    "options" : {
        "A" : "japan",
        "B" : "india",
        "C" : "china",
        "D" : "amarica"
    },
    "answer" : "B"
},
{
    "q" : "Which country has the largest population (current)?",
    "options" : {
        "A" : "china",
        "B" : "africa",
        "C" : "india",
        "D" : "ausralia"
    },
    "answer" : "C"
        
}
]


score = 0

for i in Question:
    print("\n" + i["q"])


    for key , value in i["options"].items():
        print(f"{key}.{value}")
        




    user_answer = input("Enter your option").upper()
    

    if user_answer == i["answer"]:
        print("Correct Answer!!")
        score += 1

    else:
        print("Wrong Answer!! ")
        # score -= 1
        
print("your score:",score)

print("<========= Quiz is finished ========>")

print(f"Your score: {score}/ {len(Question)}")

#SCORE PERCENTAGE CALCULATION

percentage = score / len(Question) * 100
print(percentage)

if percentage >= 9:
    print("Excelent 👌👌")

elif percentage >= 8:
    print("Aasome 🙌🙌")

elif percentage >=7:
    print("Good 😊😊")

else:
    print("Try again 😒😒")















    

    






