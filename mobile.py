class Mobile:
    def switchOn(self):
        print("Mobile switched on")
    def listenMusic(self):
        print("listen music")
    def switchOff(self):
        print("Mobile switched off")
a=Mobile()
a.brand="Iphone"
a.color="pink"
a.price=25000;
print("mobile brand is:",a.brand)
print( "mobile price is:",a.price)
print("mobile color is:",a.color)
a.switchOn()
a.switchOff()
a.listenMusic()


