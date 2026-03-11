from PIL import Image
from pathlib import Path

class GIF:

    def __init__(self, imageDirPath: str, duration: int, outputPath: str):

        self.duration = duration
        self.outputPath = outputPath
        self.images = [Image.open(filename) for filename in Path(imageDirPath).iterdir()]
    
    def save(self):
        
        self.images[0].save(
            self.outputPath,
            save_all = True,
            append_images = self.images[1:],
            duration = self.duration,
            loop = 0,
            optimize = False
        )

        print(f"GIF saved to {self.outputPath}")
