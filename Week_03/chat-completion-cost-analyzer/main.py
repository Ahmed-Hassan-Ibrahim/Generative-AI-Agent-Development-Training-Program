import os
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables from .env=======================================
load_dotenv()

# Configuration==============================================================
API_KEY = os.getenv("OPENAI_API_KEY")
MODEL = "gpt-6-luna"

# Model pricing per 1 million tokens (USD)===================================
INPUT_PRICE = 0.10
OUTPUT_PRICE = 0.50

# Initialize OpenAI client===================================================
client = OpenAI(api_key=API_KEY)

#Calculate API cost based on token usage=====================================
def calculate_cost(input_tokens, output_tokens):

    input_cost = (input_tokens / 1_000_000) * INPUT_PRICE
    output_cost = (output_tokens / 1_000_000) * OUTPUT_PRICE

    total_cost = input_cost + output_cost

    return input_cost, output_cost, total_cost

# Main function==============================================================
def main():

    if not API_KEY:
        print("Error: OPENAI_API_KEY is not configured.")
        return

    # Get user input
    prompt = input("\nEnter your prompt: ")

    if not prompt.strip():
        print("Please enter a valid prompt.")
        return

    try:
        # Call Chat Completion API
        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {
                    "role": "system",
                    "content": "You are a helpful AI assistant."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            max_completion_tokens=500
        )

        # Display AI response
        answer = response.choices[0].message.content

        print("\n========== AI RESPONSE ==========")
        print(answer)

        # Extract token usage
        input_tokens = response.usage.prompt_tokens
        output_tokens = response.usage.completion_tokens
        total_tokens = response.usage.total_tokens

        # Calculate cost
        input_cost, output_cost, total_cost = calculate_cost(
            input_tokens, output_tokens
        )

        # Display token and cost analysis
        print("\n========== TOKEN ANALYSIS ==========")
        print(f"Input Tokens:       {input_tokens}")
        print(f"Output Tokens:      {output_tokens}")
        print(f"Total Tokens:       {total_tokens}")

        print("\n========== COST ANALYSIS ==========")
        print(f"Input Cost:         ${input_cost:.8f}")
        print(f"Output Cost:        ${output_cost:.8f}")
        print(f"Total API Cost:     ${total_cost:.8f}")

        print("\nModel:", response.model)

    except Exception as error:
        print(f"\nAPI Error: {error}")


if __name__ == "__main__":
    main()
