#부모 클래스
class Animal:
  def _init_(self, name):
    self.name = name
  def eat(self):
    print(f"{self.name}가 밥을 먹습니다.")
  def sleep(self):
    print(f"{self.name}가 잠을 잡니다.")
  #자식 클래스
  class Dog(Animal):
    def bark(self):
      print(f"{self.name}가 멍멍 짖습니다.")
  #객체 생성
  dog = Dog("바둑이")
  cat = Cat("나비")
  #부모 클래스에서 상속받은 메서드
  dog.eat()
  dog.sleep()
  #자식 클래스만의 메서드
  dog.bark()
  #부모 클래스에서 상속받은 메서드
  cat.eat()
  #자식 클래스만의 메서드
  cat.meow()
