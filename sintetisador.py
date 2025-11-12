import pyttsx3
import random
engine= pyttsx3.init()
#Velocidad
engine.setProperty("rate", 145)
#Volumen
engine.setProperty("volume",0.8)

#tipo de voz
voices= engine.getProperty("voices")
y= random.randint(1,10)
x=int(input("escoge un numero entre 1 y 10"))
if x==y:
    engine.say("Felicidades respuesta correcta")
    engine.runAndWait()
    engine.stop()
else:
    engine.say("Respuesta incorrecta")
    engine.runAndWait()
    engine.stop()