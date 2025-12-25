from diffusers import StableDiffusionPipeline
import torch

pipe = StableDiffusionPipeline.from_pretrained(
    "runwayml/stable-diffusion-v1-5",
    torch_dtype = torch.float16
).to("cpu")

def generate_image(topic):
    image = pipe(f"a realistic image of a {topic}").images[0]
    path = f"image_db/{topic}.png"
    image.save(path)
    return path