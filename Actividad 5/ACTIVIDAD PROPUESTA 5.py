import tkinter as tk
from tkinter import ttk  
from tkinter import messagebox  

class FormularioRegistro:
    def __init__(self, root):
      
        self.root = root
        self.root.title("Formulario de Registro")
        self.root.geometry("440x580")

        icon = tk.PhotoImage(file="pudin.png")
        self.root.iconphoto(True, icon)
        
        self.nombre_var = tk.StringVar()
        self.apellido_var = tk.StringVar()
        self.edad_var = tk.StringVar()
        self.sexo_var = tk.StringVar(value="No especificado") 
        self.nacionalidad_var = tk.StringVar()
        
        self.hobbies_vars = {
            "Deportes": tk.BooleanVar(),
            "Lectura": tk.BooleanVar(),
            "Música": tk.BooleanVar(),
            "Viajar": tk.BooleanVar(),
            "Tecnología": tk.BooleanVar()
            }

        self.crear_widgets()

    def crear_widgets(self):

        titulo = tk.Label(self.root, text="~ ~ ~ Registro de Usuario ~ ~ ~", font=("Century Schoolbook", 16, "bold"))
        titulo.grid(row=0, column=0, columnspan=2, pady=15)

        # Datos Personales
        
        # Nombre
        tk.Label(self.root, text="Nombre:").grid(row=1, column=0, sticky="e", padx=10, pady=5)
        tk.Entry(self.root, textvariable=self.nombre_var).grid(row=1, column=1, sticky="w", padx=10, pady=5)

        # Apellido
        tk.Label(self.root, text="Apellido:").grid(row=2, column=0, sticky="e", padx=10, pady=5)
        tk.Entry(self.root, textvariable=self.apellido_var).grid(row=2, column=1, sticky="w", padx=10, pady=5)

        # Edad
        tk.Label(self.root, text="Edad:").grid(row=3, column=0, sticky="e", padx=10, pady=5)
        tk.Entry(self.root, textvariable=self.edad_var, width=10).grid(row=3, column=1, sticky="w", padx=10, pady=5)

        # Sexo
        tk.Label(self.root, text="Sexo:").grid(row=4, column=0, sticky="ne", padx=10, pady=5)
        frame_sexo = tk.Frame(self.root)
        frame_sexo.grid(row=4, column=1, sticky="w", padx=10)
        
        tk.Radiobutton(frame_sexo, text="Masculino", variable=self.sexo_var, value="Masculino").pack(anchor="w")
        tk.Radiobutton(frame_sexo, text="Femenino", variable=self.sexo_var, value="Femenino").pack(anchor="w")

        # Nacionalidad
        tk.Label(self.root, text="Nacionalidad:").grid(row=5, column=0, sticky="e", padx=10, pady=5)
        combo_paises = ttk.Combobox(self.root, textvariable=self.nacionalidad_var, state="readonly")
        combo_paises['values'] = ("Argentina", "Chile", "Colombia", "España", "México", "Perú", "Venezuela", "Republica Dominicana", "Otro")
        combo_paises.current(0) 
        combo_paises.grid(row=5, column=1, sticky="w", padx=10, pady=5)

        # Hobbies
        tk.Label(self.root, text="Intereses:").grid(row=6, column=0, sticky="ne", padx=10, pady=5)
        frame_hobbies = tk.Frame(self.root)
        frame_hobbies.grid(row=6, column=1, sticky="w", padx=10)

        for hobby, var in self.hobbies_vars.items():
            tk.Checkbutton(frame_hobbies, text=hobby, variable=var).pack(anchor="w")

        # Botón de Registro
        btn_registrar = tk.Button(self.root, text="REGISTRAR", bg="#4CAF50", fg="white", font=("Arial", 10, "bold"), command=self.registrar)
        btn_registrar.grid(row=7, column=0, columnspan=2, pady=20)

        # Label de Salida (Resultados)
        self.lbl_resultado = tk.Label(self.root, text="Los datos aparecerán aquí...", fg="blue", justify="left", bg="#f0f0f0", relief="sunken", width=50, height=8)
        self.lbl_resultado.grid(row=8, column=0, columnspan=2, padx=10, pady=10)

    def registrar(self):
  
        # Obtener datos simples
        nombre = self.nombre_var.get()
        apellido = self.apellido_var.get()
        edad = self.edad_var.get()
        sexo = self.sexo_var.get()
        nacionalidad = self.nacionalidad_var.get()

        # Obtener hobbies seleccionados
        hobbies_seleccionados = []
        for hobby, var in self.hobbies_vars.items():
            if var.get():
                hobbies_seleccionados.append(hobby)
        
        str_hobbies = ", ".join(hobbies_seleccionados) if hobbies_seleccionados else "Ninguno"

        # Validación simple 
        if not nombre or not apellido or not edad:
            messagebox.showwarning("Datos incompletos", "Por favor llene los campos de nombre, apellido y edad.")
            return

        #  Formatear el mensaje de salida
        resultado_texto = (
            f"~ ~ ~ Datos Registrados ~ ~ ~\n"
            f"Nombre: {nombre} {apellido}\n"
            f"Edad: {edad} años\n"
            f"Sexo: {sexo}\n"
            f"Nacionalidad: {nacionalidad}\n"
            f"Intereses: {str_hobbies}"
        )

        # Mostrar en consola
        print(resultado_texto)

        # Mostrar en la interfaz gráfica
        self.lbl_resultado.config(text=resultado_texto, fg="black")


if __name__ == "__main__":
    root = tk.Tk()
    app = FormularioRegistro(root)
    root.mainloop()