from openai import OpenAI
from app.core.config import settings

def get_openai_response(prompt: str) -> str:
    client = OpenAI(api_key=settings.OPENAI_API_KEY , base_url="https://api.perplexity.ai")
    response = client.chat.completions.create(model="sonar-pro", 
                                              messages=[
                                                  {"role": "system", "content": "Be precise and concise."},
                                                  {"role": "user", "content": prompt}
                                              ],)
    return response.choices[0].message.content