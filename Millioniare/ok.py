questions = [
    ["Who is Ronaldo?", "Actor", "Singer", "Cricketer", "Football player", 4],
    ["What is the capital of France?", "Berlin", "Madrid", "Paris", "Rome", 3],
    ["Which planet is known as the Red Planet?", "Earth", "Mars", "Jupiter", "Saturn", 2],
    ["Who invented the light bulb?", "Newton", "Edison", "Einstein", "Tesla", 2],
    ["What is 2 + 2?", "3", "4", "5", "6", 2],
    ["Which gas do humans breathe in?", "Oxygen", "Carbon Dioxide", "Nitrogen", "Helium", 1],
    ["Who wrote 'Hamlet'?", "Shakespeare", "Tolstoy", "Homer", "Plato", 1],
    ["Which is the largest ocean?", "Atlantic", "Indian", "Arctic", "Pacific", 4],
    ["Which is the national animal of India?", "Tiger", "Lion", "Elephant", "Peacock", 1],
    ["What is the capital of Japan?", "Seoul", "Beijing", "Tokyo", "Bangkok", 3],
    ["Which sport is Virat Kohli famous for?", "Tennis", "Football", "Hockey", "Cricket", 4],
    ["What is H2O commonly known as?", "Salt", "Water", "Oxygen", "Acid", 2],
    ["How many continents are there?", "5", "6", "7", "8", 3],
    ["Who painted the Mona Lisa?", "Van Gogh", "Da Vinci", "Picasso", "Rembrandt", 2],
    ["What is the capital of USA?", "New York", "Washington D.C.", "Los Angeles", "Chicago", 2],
    ["Which is the fastest land animal?", "Cheetah", "Lion", "Horse", "Tiger", 1],
    ["Which organ pumps blood?", "Brain", "Heart", "Lungs", "Kidney", 2],
    ["What is the boiling point of water?", "50°C", "100°C", "150°C", "200°C", 2],
    ["Who discovered gravity?", "Einstein", "Newton", "Galileo", "Kepler", 2],
    ["Which festival is known as festival of lights?", "Diwali", "Holi", "Eid", "Christmas", 1],
    ["Which is the tallest mountain?", "Everest", "K2", "Kanchenjunga", "Lhotse", 1],
    ["What currency is used in Japan?", "Dollar", "Euro", "Yen", "Won", 3],
    ["Which is the smallest planet?", "Mercury", "Mars", "Venus", "Pluto", 1],
    ["What is 10 × 10?", "50", "100", "150", "200", 2],
    ["Which is the largest mammal?", "Elephant", "Blue Whale", "Shark", "Giraffe", 2],
    ["What is the national flower of India?", "Rose", "Lily", "Lotus", "Jasmine", 3],
    ["Who was the first man on the moon?", "Armstrong", "Buzz Aldrin", "Yuri Gagarin", "Glenn", 1],
    ["What is the capital of UK?", "London", "Manchester", "Liverpool", "Birmingham", 1],
    ["Which planet is closest to the Sun?", "Venus", "Mercury", "Mars", "Earth", 2],
    ["What is 50 ÷ 5?", "5", "10", "15", "20", 2],
    ["Which is the largest desert?", "Sahara", "Gobi", "Kalahari", "Thar", 1],
    ["What is the square root of 64?", "6", "7", "8", "9", 3],
    ["What is the chemical symbol of gold?", "Go", "Au", "Ag", "Gd", 2],
    ["Which country invented paper?", "India", "China", "Egypt", "Greece", 2],
    ["What is the capital of Australia?", "Sydney", "Melbourne", "Canberra", "Perth", 3],
    ["Which gas is used in balloons?", "Helium", "Oxygen", "Nitrogen", "Hydrogen", 1],
    ["Who is known as Father of Computers?", "Babbage", "Turing", "Jobs", "Gates", 1],
    ["Which planet has rings?", "Venus", "Mars", "Saturn", "Mercury", 3],
    ["How many players in a football team?", "9", "10", "11", "12", 3],
    ["Which animal is called King of Jungle?", "Lion", "Tiger", "Elephant", "Wolf", 1],
    ["What is the capital of Russia?", "Moscow", "Kiev", "St. Petersburg", "Warsaw", 1],
    ["Which is the largest country?", "China", "USA", "Russia", "Canada", 3],
    ["How many sides does a triangle have?", "2", "3", "4", "5", 2],
    ["What is 12 × 12?", "124", "144", "164", "122", 2],
    ["Which planet is called Earth’s twin?", "Venus", "Mars", "Jupiter", "Saturn", 1],
    ["Which is the hardest natural substance?", "Iron", "Diamond", "Gold", "Silver", 2],
    ["What is the capital of Italy?", "Rome", "Paris", "Berlin", "Venice", 1],
    ["Who wrote Ramayana?", "Valmiki", "Tulsidas", "Kalidas", "Vyasa", 1],
    ["Which sport is Sachin Tendulkar famous for?", "Hockey", "Cricket", "Tennis", "Football", 2],
    ["Which festival is known as festival of colors?", "Diwali", "Holi", "Christmas", "Eid", 2]
]

score = 0
count = 0
for question in questions:
    print("\n" + question[0])
    print(f" A. {question[1]}")
    print(f" B. {question[2]}")
    print(f" C. {question[3]}")
    print(f" D. {question[4]}")

    try:
        x = int(input("Enter your answer /(1=A, 2=B, 3=C, 4=D): "))

        if x == question[5]:
            print("✅ Correct Answer")
            score = score + 1
        else:
            print("❌ Wrong")
            correct_option = question[question[5]]
            print(f"The correct option was: {correct_option}")
    except:
        print("value error! please enter a valid value which is given")

    count = count + 1
    

    if (count %5 == 0):
        y = input("\n would you like to playing continue (yes/no) : ").lower()
        if y == "no":
            print("thanks for playing! exiting the game")
            break
print(f"\nQuiz finished! Your score is {score}/{len(questions)}")

