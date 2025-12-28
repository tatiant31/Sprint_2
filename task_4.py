#Класс EmployeeSalary 
# рассчитывает почасовую заработную плату сотрудников за неделю.
class EmployeeSalary:
# Переменная класса — почасовой уровень оплаты
   hourly_payment = 400
   # инициалтзирую атрибуты через конструктор
   def __init__(self, name, hours=None, rest_days=2, email=None):
      #атрибуты объекта
      self.name = name
      self.hours = hours
      self.rest_days = rest_days
      self.email = email

   #метод класса рассчитывает часы, исходя из количества выходных
   @classmethod
   def get_hours(cls, name, hours=None, rest_days=2, email=None):
      # Если hours не указан, вычисляем
      if hours is None:
         hours = (7 - rest_days) * 8
      return cls(name, hours, rest_days, email)

   #метод класса генерирует email
   @classmethod
   def get_email(cls, name, hours=None, rest_days=2, email=None):
   # Если email не указан, генерируем
      if email is None:
         email = f"{name}@email.com"
      return cls(name, hours, rest_days, email)

    #метод класса меняет значение переменной
   @classmethod
   def set_hourly_payment(cls,payment):
      cls.hourly_payment = payment # Ничего не возвращает (как и требовалось)

   # метод расчёта заработной платы
   def salary(self):
      return self.hours * self.hourly_payment

if __name__ == '__main__':
    # Создаем сотрудника сначала через get_hours, потом подставить email:
    temp = EmployeeSalary.get_hours(name="Иван", rest_days=2)
    emp1 = EmployeeSalary.get_email(name=temp.name, hours=temp.hours, rest_days=temp.rest_days)

    print(emp1.hours, emp1.email) 
    print(emp1.salary())           