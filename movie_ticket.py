class MovieTicket:
    def __init__(self):
        self.movie=[]

    def add_movie_detail(self,title,price,ticket_available):
        movie={"title":title, "price":price, "tickets_available":ticket_available}
        self.movie.append(movie)
        print("movie added successfully")

    def book_ticket(self,title,tickets):
        for el in self.movie:
            if title==el["title"]:
                if el["tickets_available"]>=tickets:
                    el["tickets_available"]-=tickets
                    print("ticket booked successfully")
                else:
                    print("not enough tickets available")
            else:
                print("movie not available")
    
    def cancel_ticket(self,title,tickets):
        for el in self.movie:
            if title==el["title"]:
                    el["tickets_available"]+=tickets
                    print("tickets cancelled successfully")
            else:
                print("invalid input")

    
    def check_availability(self,title):
        result=0
        for el in self.movie:
            if title==el["title"]:
                result=el["tickets_available"]
        print(result)
           

movie=MovieTicket()
movie.add_movie_detail("leo",120,30)
movie.book_ticket("leo",30)
movie.cancel_ticket("leo",32)
movie.check_availability("leo")