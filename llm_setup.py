from crewai import LLM
import os



def get_llm():
    return LLM(model="gemini-flash-latest",
        api_key="AIzaSyCMMdrO8_dPzveIF3cylyqtjd3bgXatLQ8",
        temperature=0.7,
        max_tokens=1000)

