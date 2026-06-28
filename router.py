from tools import get_weather
from main import agent_loop


def router(user_input):

    text = user_input.lower()

    # Weather Agent
    if "weather" in text or "temperature" in text or "rain" in text:

        if "in" in text:
            city = user_input.split("in")[-1].strip(" ?.")
            return get_weather(city)

        return "Please mention the city name."

    # Everything else goes to OpenRouter
    else:
        try:
            return agent_loop(user_input)

        except Exception:
            return (
                "Sorry! OpenRouter is currently busy.\n"
                "Please try again in a few moments."
            )