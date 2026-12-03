def who(self):
  print("이름: {} 나이: {} ".format(self.name, self.age))

def setlnfo(self, na, ag):
  self.name = na
  self.age = ag

han = Human("불명", "미상")
han.who()
han.setlnfo("한결", 42)
han.who()

#14주차 슬라이드 16번
class Counter:
  def _init_(self):
    self.counter = 0
def increment(self):
  self.counter += 1

a = Counter() # 0
a.increment() # 1
a.increment() # 2
a.increment() # 3
print(a.counter)
