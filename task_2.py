# Создаю иерархию разных видов фильмов: драм и комедий, которые наследуются от суперкласса Movies.
class Movies:
    def __init__(self):
        self.movies = []
    def add_movie(self,movie):
        self.movies.append(movie)

class Comedy(Movies):
    def add_movie(self,movie):
        super().add_movie(movie)
        print(f"Комедии: {self.movies}")

class Drama (Movies):
    def add_movie(self, movie):
        super().add_movie(movie)
        print(f"Драмы: {self.movies}")

if __name__ == '__main__':
    movies_comedy = Comedy()
    movies_comedy.add_movie('Большой куш')
    movies_drama = Drama()
    movies_drama.add_movie('Оружейный барон')