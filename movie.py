from imdb import IMDb

ia = IMDb()
name = input("Enter your Movie Name : ")
movies = ia.search_movie(name)
movie_id = movies[0].movieID
movie = ia.get_movie(movie_id)
print("Title : ", movie["title"])
print("Year : ", movie["year"])

