#class 생성자 ( 객체를 생성하면 자동으로 호출되는 함수 )
#_init_
class Human:
   def _init_(self):
      print("생성자 호출")

#객체 만들면 -> 생성자 호출 (areum, kim 인스턴스 변수)
areum = Human()
kim = Human()

#제일 먼저 호출? (-> 초기화)
#Human Class (name, age)
class Human:
  def _init_ (self, name, age):
    self.name = name
    self.age = age
areum = Human("아름", 25)
print(areum.name, areum.age)
areum.who() #객체.멤버변수이름

han = Human("한결", 42)
print(han.name, han.age)
