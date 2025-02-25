from __future__ import annotations
import math

class Point:
    cpt = -1
    
    def __init__(self, x:float=0, y:float=0 , nom:str=None) -> Point:
        Point.cpt += 1
        if nom == None:
            self.__nom = 'P' + str(Point.cpt)
        else:
            self.__nom = nom
        if x==0 and y==0 and nom==None:
            self.__nom = 'O'
        self.__x = x
        self.__y = y

    @property
    def x(self) -> float:
        return self.__x

    @property
    def y(self) -> float:
        return self.__y
    
    @classmethod
    def distance(cls, p1:Point, p2:Point=None) -> float:
        if not p2:
            x = y = 0
        else:
            x, y = p2.x, p2.y
            
        return math.sqrt((p1.__x-x)**2+(p1.__y-y)**2)
    
    def translater(self, dx:float, dy:float=0) -> None:
        self.__x += dx
        self.__y += dy

    def __str__(self) -> str:
        return self.__nom + '(' + str(self.__x) + ',' + str(self.__y) +')'
