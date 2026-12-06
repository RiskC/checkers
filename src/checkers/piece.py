class Piece:
    def __init__(self, letter, position, status):
        self.letter =  letter
        self.position = position
        self.status = status




    def __repr__(self) -> str:
        return f'Piece: {self.letter}, {self.position}, {self.status}'

    def move(self):
        pass

    def jump(self):
        pass



class King(Piece):
    def __init(self, letter, position, status):
        self.letter = None
        self.position = None
        self.status = King



    def move(self):
        pass

    def jump(self):
        pass
