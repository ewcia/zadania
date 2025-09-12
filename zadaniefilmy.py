import random

class Biblioteka:
    def __init__(self):
        self.lista = []
    
    def store(self, newvideo):
        self.lista.append(newvideo)
        
    def get_movies(self):
        filmlista = []
        for video in self.lista:
            if not isinstance(video, Series):
                filmlista.append(video)
        return filmlista

    def get_series(self):
        seriallista = []
        for video in self.lista:
            if isinstance(video, Series):
                seriallista.append(video)
        seriallista.sort()
        return seriallista
    
    def search(self, title):
        for video in self.lista:
            if title == video.title:
                return video
            
    def generate_views(self):
        random_video = random.choice(self.lista)
        print(random_video)
        liczba = random.randint(1, 100)
        random_video.play(liczba)
        return random_video
    
    def generate_many_views(self):
        for i in range(10):
            self.generate_views()
        return self.lista
    
    def top_titles(self, ile=3):
        sortedlist = sorted(self.lista, key=lambda film: film.views)
        return sortedlist[:ile]





class Film:
    def __init__(self, title, year, genre, views):
        self.title = title
        self.year = year
        self.genre = genre
        self.views = views

    def __lt__(self, other):
        return self.title.lower() < other.title.lower()
   

    def play(self, step=1):
         self.views += step


    def __str__(self):
        return f"{self.title}({self.year})"
    
    def __repr__(self):
        return self.__str__()
    

class Series(Film):
    def __init__(self, epnumber, senumber, *args, **kwargs): 
        super().__init__(*args, **kwargs)
        self.epnumber = epnumber
        self.senumber = senumber
    
    def __str__(self):
        return f"{self.title} S{self.senumber:02}E{self.epnumber:02}"

    

#serial = Series(titlle="The Simpsons", year="2025", genre="comedy", views=90, epnumber=5, senumber=1)
#print(serial)
#film = Film(titlle="Pulp Fiction", year=1994, genre="comedy", views=90)
#print(film)
moja_biblioteka = Biblioteka()
moja_biblioteka.store(Series(title="The Simpsons", year="2025", genre="comedy", views=90, epnumber=5, senumber=1))
moja_biblioteka.store(Series(title="The Simpsonsfff", year="204425", genre="come33dy", views=950, epnumber=5, senumber=5))
moja_biblioteka.store(Series(title="a", year="204425", genre="come33dy", views=950, epnumber=5, senumber=5))
moja_biblioteka.store(Film(title="Pulp Fiction", year=1994, genre="comedy", views=90))
print(moja_biblioteka.search("The Simpsonsfff"))
print(moja_biblioteka.get_series())
print(moja_biblioteka.get_movies())
print(moja_biblioteka.generate_views().views)
print(moja_biblioteka.top_titles())




    
