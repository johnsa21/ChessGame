from enum import Enum
import numpy as np

class Color(Enum):
        WHITE = 'white'
        BLACK = 'black'

class PieceName(Enum):
        PAWN = 'pawn'
        ROOK = 'rook'
        KNIGHT = 'knight'
        BISHOP = 'bishop'
        QUEEN = 'queen'
        KING = 'king'

class ChessPiece:

        # Construct
        def __init__(self, color: Color, name: PieceName, position: tuple, finalPosition: tuple):
                self.color = color
                self.name = name
                self.position = position
                self.finalposition = finalPosition
        # Metodos
        @staticmethod
        def move(boardPosition):
                raise NotImplementedError("nao implementada essa movimentação para essa peça específica")

class Pawn(ChessPiece):
        @classmethod
        def move(cls, boardPosition, position, finalPosition):
                i, j = cls.position


class Rook(ChessPiece):
        pass
class Knight(ChessPiece):
        pass
class Bishop(ChessPiece):
        pass
class Queen(ChessPiece):
        pass
class King(ChessPiece):
        pass

class Board:
        @staticmethod
        def alternate_board():
                board = [['' for _ in range(8)] for _ in range(8)]
                board[0][0] = 1
                lastVal = 1
                for i in range(8):
                        for j in range(8):
                                board[i][j] = 1 - (i + j) % 2
                                if board[i][j] == 1:
                                        board[i][j] = "black"
                                else: board[i][j] = "white"
                print(np.asarray(board))
                return board

        def __init__(self, color: Color, chessPiece: PieceName):
                self.color = color
                self.chessPiece = chessPiece
                pass

class LegalMoves:
        def __init__(self, color: Color, name: PieceName):
                self.color = color
                self.name = name
                pass