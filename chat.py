import pandas as Star
df=Star.read_csv("health_data.csv")
print("HealthBot: Hello there, I am a simple chat bot.You can ask me anything concerning health or say 'quit' if you want to close the chat")

while True:
    user_text=input("\nYou:").lower()
    if(user_text=="quit"):
        print("Goodbye for now, Stay safe")
        break

    found_answer=False

    # Extract one row at a time
    for index, row in df.iterrows():
        keywords_list=str(row["Keywords"]).split(",")

        for word in keywords_list:
            clean_word=word.strip().lower()

            if clean_word==user_text:
                print("HealthBot:",row["Response"])
                found_answer=True
                break

        if found_answer:
            break

    if not found_answer:
        print("HealthBot: Your question has no clear answer at the momment.Try asking about fever or diet")

