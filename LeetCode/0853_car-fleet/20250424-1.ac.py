class Car:
    def __init__(self, pos: int, speed: int, target: int):
        self.pos = pos
        self.speed = speed
        self.t = (target - pos) / speed

    def __repr__(self) -> str:
        return f"Car({self.pos}, {self.speed}, {self.t})"


class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = []
        for i in range(len(position)):
            cars.append(Car(pos=position[i], speed=speed[i], target=target))

        cars = sorted(cars, key=lambda c: c.pos)
        count = 0

        while len(cars) > 1:
            car = cars.pop()

            if car.t < cars[-1].t:
                count += 1
            else:
                cars[-1] = car

        return count + bool(cars)


# 12
#  2 4 1 1 3
# 10 8 0 5 3
#  1 1 12 7 3

#  2 4 3 1  1
# 10 8 3 5  0
#  1 1 3 7 12

#  1 3 1 4  2
#  0 3 5 8 10
# 12 3 7 1  1