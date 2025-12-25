from agent.voice_to_text import voice_to_text
from agent.text_extractor import extract_topic
from agent.langchain_agent import get_definition
from agent.image_search import search_image
from agent.image_generate import generate_image
from agent.response_builder import build_response

def run_agent(use_voice=False):
    # 1. Input
    text = voice_to_text() if use_voice else input("Enter text: ")
    print("You said:", text)

    # 2. Extract topic
    topic = extract_topic(text)
    if not topic:
        return "No topic found."

    # 3. Search local image
    image = search_image(topic)

    # 4. Generate image if not found
    if not image:
        image = generate_image(topic)

    # 5. Get definition using LLM
    definition = get_definition(topic)

    # 6. Build response
    result = build_response(topic, definition, image)
    return result

if __name__ == "__main__":
    response = run_agent(use_voice=True)
    print(response)
