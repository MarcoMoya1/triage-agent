from dotenv import load_dotenv
import anthropic

load_dotenv()
client = anthropic.Anthropic()

def categorize(text):
    prompt = f"""TODO: ask for the category of this ticket.
Ticket: {text}"""

    response = client.messages.create(
        model="claude-haiku-5-5",
        max_tokens=1000,
        messages=[{"role": "user", "content": prompt}],
    )

    answer = ""
    for block in response.content:
        if block.type == "text":
            answer += block.text

    answer = answer.strip().lower()
    # TODO: if answer isn't one of your four
    # categories, return "other"
    return answer

print(categorize("I can't get online and I present in 10 minutes"))