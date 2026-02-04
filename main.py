class File:
    def __init__(self, name: str):
        self.name = name


class TextFile(File):
    def __init__(self, name: str, content: str):
        super().__init__(name)
        self.content = content

    def word_count(self):
        return len(self.content.split())


class ImageFile(File):
    def __init__(self, name: str, resolution: tuple):
        super().__init__(name)
        self.resolution = resolution

    def info(self):
        return f"{self.name} → {self.resolution[0]}x{self.resolution[1]}"


txt = TextFile("doc.txt", "Python OOP inheritance")
img = ImageFile("img.png", (1920, 1080))

print(txt.word_count())
print(img.info())
