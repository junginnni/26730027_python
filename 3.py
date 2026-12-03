# 정보 은닉이 없는 경우
class Student:
  def _init_(self):
    self.score = 80
s = Student()
s.score = -100 # 잘못된 점수 입력 가능
print(s.score)
# 정보 은닉을 적용한 경우
class Student:
  def _init_ (self):
    self._score = 80
#setter (설정)
def set_score(self, score):
  if 0 <= score <= 100:
    self._score = score
  else:
    print("잘못된 점수입니다.:)
  def get_score(self):
    return self._score

s = Studnet()
s.set_score(90)
print(s.get_score())

s.set_score(-100)
print(s.get_score())
