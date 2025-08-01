students = {}
notes = {}
while True:
    try:
        print("-"*8 + "REGISTRO DE NOTAS" + "-"*8)
        cantidad = int(input("Ingrese cuantos estudiantes desea ingresar; "))
        for x in range(cantidad):
            print(f"Estudiante #{x + 1}")
            name = input("Ingrese nombre: ")
    except ValueError:
        print("Tipo de dato no admitido. ")
    except TypeError:
        print("Ingrese un dígito válido")
    except Exception as e:
        print("Ha ocurrido un error.")
    finally:
        print("Estudiante ingresado!")
        cantidad_notes = int(input("Ingrese cantidad de notas: "))
        try:
            for y in range(cantidad_notes):
                print(f"Nota #{y + 1}")
                note = int(input("Ingrese nota: "))
                promedio = note/cantidad_notes
        except ValueError:
            print("Ingrese un numero válido. ")
        except TypeError:
            print("Ingrese un tipo de valor válido")
        except Exception as e:
            print("Ha ocurrido un error inesperado.")
        finally:
            print("La(s) nota(s) han sido agregadas!")
    print("-" *8 + "Lista de estudiantes y sus promedios: " + "-"*8)
    for name, lista in students.items():
        print(f"Nombre: {name}")
        print(f"Notas: {notes}")
        print(f"Promedio de notas: {note}")

