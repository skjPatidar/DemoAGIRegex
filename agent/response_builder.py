def build_response(topic, definition, image_path):
    return {
        "topic": topic,
        "description": definition,
        "image": image_path
    }
