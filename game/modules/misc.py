"""物理引擎辅助模块：速度向量与向量加法"""

import math


class VelocityVector():
    """速度向量，用极坐标表示：magnitude(大小) + angle(方向角)"""
    def __init__(self, magnitude=0, angle=math.radians(0)):
        self.angle = angle
        self.magnitude = magnitude


def VectorAddition(vector1, vector2):
    """两个速度向量的合成"""
    x = math.sin(vector1.angle) * vector1.magnitude + math.sin(vector2.angle) * vector2.magnitude
    y = math.cos(vector1.angle) * vector1.magnitude + math.cos(vector2.angle) * vector2.magnitude
    angle = 0.5 * math.pi - math.atan2(y, x)
    magnitude = math.hypot(x, y)
    return VelocityVector(magnitude, angle)