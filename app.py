print("Welcome to JSPM University Chatbot!")

print("Ask me about your college.")
print("Type exit to stop.")

while True:

    question = input("\nYou: ").lower()

    if question == "hello":
        print("Bot: Hello! Welcome to our college.")

    elif question == "timing":
        print("Bot: College timing is 8:15 AM to 5 PM.")

    elif question == "library":
        print("Bot: Our college has a library for students.")

    elif question == "courses":
        print("Bot: We offer various engineering courses.")

    elif question == "admission":
        print("Bot: Please contact the admission department.")

    elif question == "fees":
        print("Bot: Please contact the college office for fee details.")

    elif question == "placement":
        print("Bot: Our college provides placement support.")

    elif question == "hostel":
        print("Bot: Please contact the hostel department for details.")

    elif question == "exam schedule":
        print("Bot: Please check the official exam timetable.")

    elif question == "attendance":
        print("Bot: Please maintain the required attendance.")

    elif question == "scholarship":
        print("Bot: Please contact the scholarship department.")

    elif question == "exit":
        print("Bot: Thank you! Goodbye.")
        break

    else:
        print("Bot: Sorry, I don't know the answer.")