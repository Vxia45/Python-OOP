class FileHandler:
    def read(self):
        pass

class TextFile(FileHandler):
    def read(self):
        return "Reading text file"
class CSVFile(FileHandler):
    def read(self):
        return "Reading CSV file"

for file in [TextFile(), CSVFile()]:
    print(file.read())

    