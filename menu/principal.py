from Clases.alumnos import Alumno
from Clases.profesores import Profesor 


def menu_principal():
    
    while True:
        print("****Menú****")
        print("1. Herencia simple")
        print("2. Herencia múltiple")
        print("3. Salir ")
        op=int(input("Ingresa la opcion deseada: "))
        match (op):
            case 1:
                alumno = Alumno()
                alumno.leerDatosPersona()
                alumno.leerDatosAlumno()
                alumno.mostrarDatosPersona()
                alumno.mostrarDatosAlumno()
                prof=Profesor()
                prof.leerDatosProfesor()
                prof.mostrarDatosProfesor()
                
            case 2: 
                pass 
            
            case 3:
                print("Hasta luego")
                break
                
            case _: 
                print("Dato invlido")