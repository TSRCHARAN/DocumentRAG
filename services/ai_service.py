import os

# ---- CONFIG ----
PROVIDER = os.getenv("LLM_PROVIDER", "gemini")  # "openai" or "gemini"

# ---- OPENAI SETUP ----
if PROVIDER == "openai":
    from openai import OpenAI
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# ---- GEMINI SETUP ----
elif PROVIDER == "gemini":
    from google import genai
    client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))


# ---- CHAT RESPONSE ----
def get_ai_response(messages):
    if PROVIDER == "openai":
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=messages,
            timeout=10
        )
        return response.choices[0].message.content

    elif PROVIDER == "gemini":
        prompt = "\n".join([m["content"] for m in messages])

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )

        return response.text


# ---- EMBEDDINGS ----
def get_embedding(text):
    if PROVIDER == "openai":
        response = client.embeddings.create(
            model="text-embedding-3-small",
            input=text
        )
        return response.data[0].embedding

    elif PROVIDER == "gemini":
        response = client.models.embed_content(
            model="gemini-embedding-001",
            contents=text
        )
        return response.embeddings[0].values


# ---- HYDE ----
def hyde_generate(query):
    prompt = f"Write a detailed answer for: {query}"
    return get_ai_response([{"role": "user", "content": prompt}])