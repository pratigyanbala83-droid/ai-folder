
# Interactive Sentiment Analysis Chatbot

print("=" * 45)
print("       SENTIMENT ANALYSIS CHATBOT")
print("=" * 45)

print("\nHello! I am your Sentiment Analysis Bot.")
print("I can analyse your messages and identify their sentiment.")

history = []
positive = 0
negative = 0
neutral = 0

# Sentiment keywords
positive_words = [
    "happy", "good", "great", "excellent", "love",
    "wonderful", "amazing", "excited", "awesome",
    "beautiful", "fantastic", "enjoy"
]

negative_words = [
    "sad", "bad", "hate", "angry", "terrible",
    "awful", "boring", "disappointed", "worried",
    "upset", "horrible", "unhappy"
]

while True:

    print("\n" + "-" * 35)
    print("1. Analyse Sentiment")
    print("2. View Statistics")
    print("3. View Conversation History")
    print("4. Reset Data")
    print("5. Exit and Generate Final Report")

    choice = input("\nEnter your choice: ").strip()

    if choice == "1":

        message = input("\nEnter your message: ").strip()
        words = message.lower().split()

        pos_count = 0
        neg_count = 0

        for word in words:
            word = word.strip(".,!?;:")

            if word in positive_words:
                pos_count += 1

            elif word in negative_words:
                neg_count += 1

        if pos_count > neg_count:
            sentiment = "Positive"
            positive += 1

        elif neg_count > pos_count:
            sentiment = "Negative"
            negative += 1

        else:
            sentiment = "Neutral"
            neutral += 1

        history.append((message, sentiment))

        print("\nChatbot: Your sentiment is", sentiment)

    elif choice == "2":

        total = positive + negative + neutral

        print("\n===== SENTIMENT STATISTICS =====")
        print("Positive messages:", positive)
        print("Negative messages:", negative)
        print("Neutral messages:", neutral)
        print("Total messages:", total)

        if total > 0:
            print("Positive percentage:", round(positive / total * 100, 2), "%")
            print("Negative percentage:", round(negative / total * 100, 2), "%")
            print("Neutral percentage:", round(neutral / total * 100, 2), "%")

    elif choice == "3":

        print("\n===== CONVERSATION HISTORY =====")

        if len(history) == 0:
            print("No conversations recorded yet.")

        else:
            for i, item in enumerate(history, start=1):
                print(i, ".", item[0], "->", item[1])

    elif choice == "4":

        positive = 0
        negative = 0
        neutral = 0
        history.clear()

        print("\nAll sentiment data has been reset!")

    elif choice == "5":

        total = positive + negative + neutral

        print("\n" + "=" * 45)
        print("          FINAL SENTIMENT REPORT")
        print("=" * 45)

        print("Total messages analysed:", total)
        print("Positive:", positive)
        print("Negative:", negative)
        print("Neutral:", neutral)

        if total > 0:
            print("Overall positive:", round(positive / total * 100, 2), "%")
            print("Overall negative:", round(negative / total * 100, 2), "%")
            print("Overall neutral:", round(neutral / total * 100, 2), "%")

            if positive > negative and positive > neutral:
                print("\nOverall Result: Mostly Positive!")

            elif negative > positive and negative > neutral:
                print("\nOverall Result: Mostly Negative!")

            else:
                print("\nOverall Result: Mixed Sentiments!")

        print("\nThank you for using the chatbot!")
        print("=" * 45)
        break

    else:
        print("\nInvalid choice! Please try again.")
