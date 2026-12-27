import random


class Student:
    def __init__(self, name, money=100, gladness=50, progress=0):
        self.name = name
        self.money = money
        self.gladness = gladness
        self.progress = progress
        self.alive = True

    def to_study(self):
        print("Time to study")
        self.progress += 0.15
        self.gladness -= 4

    def to_sleep(self):
        print("I will sleep")
        self.gladness += 3

    def to_chill(self):
        print("Rest time")
        spent = random.randint(15, 45)
        self.money -= spent
        self.gladness += 6
        self.progress -= 0.08
        print(f"Spent {spent} on chill")

    def to_work(self):
        print("Time to work")
        earned = random.randint(40, 90)
        self.money += earned
        self.gladness -= 5
        self.progress -= 0.05
        print(f"Earned {earned}")

    def is_alive(self):
        if self.progress < -0.5:
            print("Cast out...")
            self.alive = False
        elif self.gladness <= 0:
            print("Depression...")
            self.alive = False
        elif self.money < -100:
            print("Broke / too much debt...")
            self.alive = False
        elif self.progress > 5:
            print("Passed externally...")
            self.alive = False

    def end_of_day(self):
        print(f"Money = {self.money}")
        print(f"Gladness = {self.gladness}")
        print(f"Progress = {round(self.progress, 2)}")

    def choose_action(self):
        # При нехватке денег студент идёт работать
        if self.money < 25:
            self.to_work()
        # При проблемах с успеваемостью — подтягивает учёбу
        elif self.progress < 0.2:
            self.to_study()
        # При низкой радости и наличии денег — отдыхает, иначе спит
        elif self.gladness < 20:
            if self.money >= 30:
                self.to_chill()
            else:
                self.to_sleep()
        else:
            cube = random.randint(1, 4)
            if cube == 1:
                self.to_study()
            elif cube == 2:
                self.to_sleep()
            elif cube == 3:
                self.to_chill()
            else:
                self.to_work()

    def live(self, day):
        title = f"Day {day} of {self.name} life"
        print(f"{title:=^50}")
        self.choose_action()
        self.end_of_day()
        self.is_alive()


if __name__ == "__main__":
    nick = Student(name="Nick")

    for day in range(1, 366):
        if not nick.alive:
            break
        nick.live(day)
