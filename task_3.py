#Три класса для спортивных соревнований — разные способы начислять спортсменам очки:
# 1️⃣ PointsForPlace — количество очков равно месту, которое занял спортсмен.
# 2️⃣ PointsForMeters — количество очков высчитывается с учётом расстояния, на которое спортсмен метнул диск. 
# 3️⃣ TotalPoints — умеет работать и с местом спортсмена, и с расстоянием.
class PointsForPlace:
   @staticmethod
   def get_points_for_place(place):
      points = 0  # Изначально количество очков равно нулю
      if place > 100:
         print('Баллы начисляются только первым 100 участникам')
         return points
      if place < 1:
         print('Спортсмен не может занять нулевое или отрицательное место')
      points=101-place
      return points

class PointsForMeters:
   @staticmethod
   def get_points_for_meters(meters):
      points = 0  # Изначально количество очков равно нулю
      if meters < 0:
         print('Количество метров не может быть отрицательным')
         return points
      points = 0.5*meters
      return points

class TotalPoints(PointsForPlace, PointsForMeters):
   def get_total_points(self,meters,place):
      place_points = PointsForPlace.get_points_for_place(place)
      meters_points = PointsForMeters.get_points_for_meters(meters)
      total = place_points + meters_points
      return total

if __name__ == '__main__':
   points_for_place = PointsForPlace()
   print("===  PointsForPlace количество очков равно месту, которое занял спортсмен ===")
   print(points_for_place.get_points_for_place(10))
   points_for_meters = PointsForMeters()
   print("\n=== PointsForMeters количество очков высчитывается с учётом расстояния, на которое спортсмен метнул диск ===")
   print(points_for_meters.get_points_for_meters(10))
   total_points = TotalPoints()
   print("\n=== TotalPoints -умеет работать и с местом спортсмена, и с расстоянием ===")
   print(total_points.get_points_for_place(10))
   print(total_points.get_points_for_meters(10))
   print(total_points.get_total_points(100, 10))