#class 1
class India():
    def capital(self):
        print("the capital of india is new delhi")
    def language(self):
        print("hindi is the most spoken language in india")
    def type(self):
        print("india is a developing country")
#class 2
class Netherlands():
    def capital(self):
        print("the capital of Netherlands is Amsterdam")
    def language(self):
        print("Dutch is the most spoken language in netherlands")
    def type(self):
        print("Netherlands is a developed country")


#object creatoin
objindia=India()
objNetherlands=Netherlands()

#common interface
for country in (objindia,objNetherlands):
    country.capital()
    country.language()
    country.type()