import tkinter as tk 
import serial 

port= 'COM4'
baudrate=9600
ser = serial.Serial(port, baudrate)

def encender_led():
    ser.write(b'b')
    print("LED Encendido")

def apagar_led():
    ser.write(b'a')
    print("LED Apagado")
    
ventana=tk.Tk()
ventana.title("Control de Led")

boton_encender=tk.Button(ventana, text="Encender Led", command=encender_led)
boton_encender.pack(pady=10)

boton_apagar=tk.Button(ventana, text="Apagar led", command=apagar_led)
boton_apagar.pack(pady=10)

ventana.mainloop()

ser.close()
