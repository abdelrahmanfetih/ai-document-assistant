import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))


from app.core.config import settings

print(settings.CHUNK_SIZE)
print(settings.CHUNK_OVERLAP)
print(settings.EMBEDDING_MODEL)