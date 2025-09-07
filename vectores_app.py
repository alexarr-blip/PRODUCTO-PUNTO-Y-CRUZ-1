import PySimpleGUI as sg

# --- Funciones matemáticas ---
def producto_punto(A, B):
    return sum([A[i]*B[i] for i in range(len(A))])

def producto_cruz(A, B):
    if len(A) == 3 and len(B) == 3:
        return [
            A[1]*B[2] - A[2]*B[1],
            A[2]*B[0] - A[0]*B[2],
            A[0]*B[1] - A[1]*B[0]
        ]
    else:
        return "Solo definido en 3D"

# --- Tema visual ---
sg.theme("DarkBlue14")

# --- Diseño de la ventana ---
layout = [
    [sg.Text("📐 Calculadora de Producto Punto y Producto Cruz", font=("Helvetica", 16), justification="center", expand_x=True)],
    [sg.HorizontalSeparator()],
    
    [sg.Text("Dimensión (2o3):", size=(18,1)), sg.Input(key="dim", size=(5,1))],
    
    [sg.Text("Vector A (ej: 1,2,3):", size=(18,1)), sg.Input(key="vectorA", size=(20,1))],
    [sg.Text("Vector B (ej: 4,5,6):", size=(18,1)), sg.Input(key="vectorB", size=(20,1))],
    
    [sg.Button("Calcular", size=(10,1)), sg.Button("Salir", size=(10,1))],
    [sg.HorizontalSeparator()],
    
    [sg.Text("Resultado Producto Punto:", size=(25,1)), sg.Text("", key="res_punto", size=(20,1), text_color="yellow")],
    [sg.Text("Resultado Producto Cruz:", size=(25,1)), sg.Text("", key="res_cruz", size=(30,1), text_color="yellow")]
]

# --- Crear ventana ---
window = sg.Window("Producto Punto y Producto Cruz", layout, finalize=True)

# --- Bucle de eventos ---
while True:
    event, values = window.read()
    if event == sg.WINDOW_CLOSED or event == "Salir":
        break
    
    if event == "Calcular":
        try:
            dim = int(values["dim"])
            A = [float(x) for x in values["vectorA"].split(",")]
            B = [float(x) for x in values["vectorB"].split(",")]
            
            if len(A) != dim or len(B) != dim:
                sg.popup_error("❌ Los vectores deben tener la misma dimensión indicada")
                continue
            
            # Calcular resultados
            punto = producto_punto(A, B)
            cruz = producto_cruz(A, B)
            
            # Mostrar en la ventana
            window["res_punto"].update(str(punto))
            window["res_cruz"].update(str(cruz))
        
        except:
            sg.popup_error("❌ Error en la entrada. Verifica los números y la dimensión.")

window.close()
input("Presiona Enter para salir...")

