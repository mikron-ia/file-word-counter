import os

from domain.document import Document
from domain.errors import UnrecognizedType


class Walker:
    def __init__(self, path: str):
        self.path = path

    def walk(self) -> list:
        docs = []
        for root, _, files in os.walk(self.path):
            for filename in files:
                try:
                    doc = Document(os.path.join(root, filename))
                except UnrecognizedType:
                    continue
                docs.append(doc)

        return docs
