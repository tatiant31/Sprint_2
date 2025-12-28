# Cоздаю класс, который подсчитывает результаты состязаний — **Results.
# И двух его наследников — Football и Hockey. 
# Подклассы наследуют все атрибуты, а ещё у них есть свои методы.
class Results:
   def __init__(self, victories, draws, losses):
      self.victories = victories
      self.draws = draws
      self.losses = losses
    
class Football(Results):
   # метод выводит количество побед
   def number_of_wins(self):
      return f"Футбольных побед: {self.victories}"
   # метод выводит количество ничьих
   def number_of_draws(self):
      return f"Футбольных ничьих:  {self.draws}"
   # метод выводит количество поражений 
   def number_of_losses(self):
      return f"Футбольных поражений: {self.losses}"
   # метод выводит количество очков по формуле:
   #  3*количество побед + количество ничьих.
   def total_points(self):
      all_vic = 3*self.victories+self.draws
      return f"Общее количество очков: {all_vic}"
    
class Hockey(Results):
   # метод выводит количество побед
   def number_of_wins(self):
      return f"Хоккейных побед: {self.victories}"
   # метод выводит количество ничьих 
   def number_of_draws(self):
      return f"Хоккейных ничьих:  {self.draws}"
   # метод выводит количество поражений  
   def number_of_losses(self):
      return f"Хоккейных поражений: {self.losses}"
   # метод выводит количество очков по формуле:
   #  2*количество побед + количество ничьих. 
   def total_points(self):
      all_vic = 2 * self.victories + self.draws
      return print(f"Общее количество очков: {all_vic}")
#Вызываю все методы для объектов football_team и hockey_team.
#Используя цикл for. 
# Названия методов при этом не повторяются согласно заданию
# для обоих объектов.
if __name__ == '__main__':
   football_team = Football(2,2,2)
   hockey_team = Hockey(2,2,2)
   # ввожу вспомогательную переменную для цикла for
   teams = [(football_team, "Футбольная команда"), (hockey_team, "\nХоккейная команда")]
   for team, name in teams:
      print(f"{name}:")
      print(team.number_of_wins())
      print(team.number_of_draws())
      print(team.number_of_losses())
      print(team.total_points())