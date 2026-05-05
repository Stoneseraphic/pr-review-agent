from openai import OpenAI
from config import OPENAI_API_KEY, MODEL, MAX_TOKENS, TEMPERATURE
from prompt import SYSTEM_PROMPT

client = OpenAI(api_key=OPENAI_API_KEY)


def review_code(diff_text: str):
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {
                "role": "user",
                "content": f"以下是 PR diff，请进行代码审查：\n\n{diff_text}"
            }
        ],
        max_tokens=MAX_TOKENS,
        temperature=TEMPERATURE
    )

    return response.choices[0].message.content
