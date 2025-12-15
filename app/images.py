from dotenv import load_dotenv
from imagekitio import ImageKit
import os

load_dotenv()

private_key = os.getenv("IMAGEKIT_PRIVATE_KEY")
public_key = os.getenv("IMAGEKIT_PUBLIC_KEY")
url_endpoint = os.getenv("IMAGEKIT_URL")

if not all([private_key, public_key, url_endpoint]):
    raise RuntimeError("IMAGEKIT_PRIVATE_KEY, IMAGEKIT_PUBLIC_KEY, and IMAGEKIT_URL must be set")

imagekit = ImageKit(
    private_key=private_key,
    # public_key=public_key,
    # url_endpoint=url_endpoint,
)
