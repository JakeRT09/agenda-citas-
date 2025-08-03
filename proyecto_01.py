from tkinter import *
from tkinter import messagebox 
import sqlite3
#conexion a la base de datos
def conexionBBDD():
    miConexion=sqlite3.connect("Usuarios")
    miCursor=miConexion.cursor()
    try:
        miCursor.execute('''
            CREATE TABLE DATOSUSUARIOS(
            ID INTEGER PRIMARY KEY AUTOINCREMENT,
            NOMBRE_USUARIO TEXT,
            APELLIDO_USUARIO TEXT,
            PASSWORD TEXT,
            DIRECCION TEXT,
            COMENTARIOS TEXT)
            ''')
        messagebox.showinfo("BBDD","Base de datos creada con éxito")
    except:
        messagebox.showwarning("Atención","La base de datos ya existe")
#salir de la aplicacion

def salirAplicacion():
    valor=messagebox.askquestion("Salir","¿Desea salir de la aplicación?")
    if valor=="yes":
        root.destroy()
#limpiar los campos
def limpiarCampos():
    miId.set("")
    miNombre.set("")
    miApellido.set("")
    miPass.set("")
    miDireccion.set("")
    textoComentario.delete(1.0,END)

# creacion de registros 
def crear():
    miConexion=sqlite3.connect("Usuarios")
    miCursor=miConexion.cursor()
    datos=miNombre.get(),miApellido.get(),miPass.get(),miDireccion.get(),textoComentario.get("1.0",END)
    miCursor.execute("INSERT INTO DATOSUSUARIOS VALUES(NULL,?,?,?,?,?)",(datos))
    miConexion.commit()
    messagebox.showinfo("BBDD","Registro insertado con éxito")
    limpiarCampos()
#define leer
def leer():
    miConexion=sqlite3.connect("Usuarios")
    miCursor=miConexion.cursor()
    miCursor.execute("SELECT * FROM DATOSUSUARIOS WHERE ID="+miId.get())
    elUsuario=miCursor.fetchall()
    for usuario in elUsuario:
        miId.set(usuario[0])
        miNombre.set(usuario[1])
        miApellido.set(usuario[2])
        miPass.set(usuario[3])
        miDireccion.set(usuario[4])
        textoComentario.insert(1.0,usuario[5])
    miConexion.commit()

#define actualizar
def actualizar():
    miConexion=sqlite3.connect("Usuarios")
    miCursor=miConexion.cursor()
    datos=miNombre.get(),miApellido.get(),miPass.get(),miDireccion.get(),textoComentario.get("1.0",END)
    miCursor.execute("UPDATE DATOSUSUARIOS SET NOMBRE_USUARIO=?,APELLIDO_USUARIO=?,PASSWORD=?,DIRECCION=?,COMENTARIOS=? WHERE ID=?" ,(miNombre.get(), miApellido.get(), miPass.get(), miDireccion.get(), textoComentario.get("1.0", END), miId.get()))
    miConexion.commit()
    messagebox.showinfo("BBDD","Registro actualizado con éxito")
    limpiarCampos()

#define borrar
def borrar():
    miConexion=sqlite3.connect("Usuarios")
    miCursor=miConexion.cursor()
    miCursor.execute("DELETE FROM DATOSUSUARIOS WHERE ID="+miId.get())
    miConexion.commit()
    messagebox.showinfo("BBDD","Registro borrado con éxito")
    limpiarCampos()
      
#formulario
root=Tk()
root.title("Proyecto 01")
root.geometry("400x400") 


#menu de barra
barraMenu=Menu(root)
root.config(menu=barraMenu,width=300,height=300)
bbddMenu=Menu(barraMenu,tearoff=0)
bbddMenu.add_command(label="Conectar", command=conexionBBDD)
bbddMenu.add_command(label="Salir", command=salirAplicacion)

borrarMenu=Menu(barraMenu,tearoff=0)
borrarMenu.add_command(label="Borrar campos", command=limpiarCampos)

crudMenu=Menu(barraMenu,tearoff=0)
crudMenu.add_command(label="Crear")
crudMenu.add_command(label="Leer")
crudMenu.add_command(label="Actualizar")
crudMenu.add_command(label="Borrar")

ayudadMenu=Menu(barraMenu,tearoff=0)
ayudadMenu.add_command(label="Licencia")
ayudadMenu.add_command(label="Acerca de...")

barraMenu.add_cascade(label="BBDD",menu=bbddMenu)
barraMenu.add_cascade(label="Borrar",menu=borrarMenu)
barraMenu.add_cascade(label="CRUD",menu=crudMenu)
barraMenu.add_cascade(label="Ayuda",menu=ayudadMenu)
# fin menu de barra

#frame campos
miFrame=Frame(root)
miFrame.pack()

miId = StringVar()
miNombre = StringVar()
miApellido = StringVar()
miPass = StringVar()
miDireccion = StringVar()



cuadroID=Entry(miFrame, textvariable=miId)
cuadroID.grid(row=1,column=1,padx=10,pady=10)
cuadroID.config(fg="red",justify="right")

cuadroNombre=Entry(miFrame, textvariable=miNombre)
cuadroNombre.grid(row=2,column=1,padx=10,pady=10)

cuadroApellido=Entry(miFrame, textvariable=miApellido)
cuadroApellido.grid(row=3,column=1,padx=10,pady=10)

cuadroPass=Entry(miFrame, textvariable=miPass)
cuadroPass.grid(row=4,column=1,padx=10,pady=10)
cuadroPass.config(show="$")# para que no se vea la contraseña

cuadroDireccion=Entry(miFrame, textvariable=miDireccion)
cuadroDireccion.grid(row=5,column=1,padx=10,pady=10)

textoComentario=Text(miFrame, width=16,height=5)#width es el ancho y height es el alto
textoComentario.grid(row=6,column=1,padx=10,pady=10)
scrollVer =Scrollbar(miFrame,command=textoComentario.yview)#yview es para que se vea el scroll
scrollVer.grid(row=6,column=2,sticky="nsew")#nsew es para que se expanda en todas las direcciones
textoComentario.config(yscrollcommand=scrollVer.set)#set hace referencia a la funcion de arriba
#fin frame campos
#frame etiquetas

idLabel=Label(miFrame,text="ID:")
idLabel.grid(row=1,column=0,sticky="e", padx=10,pady=10)# e es para que se alinee a la derecha

idLabel=Label(miFrame,text="Nombre:")
idLabel.grid(row=2,column=0,sticky="e", padx=10,pady=10)

idLabel=Label(miFrame,text="Apellido:")
idLabel.grid(row=3,column=0,sticky="e", padx=10,pady=10)

idLabel=Label(miFrame,text="Contraseña:")
idLabel.grid(row=4,column=0,sticky="e", padx=10,pady=10)

idLabel=Label(miFrame,text="Direccion:")
idLabel.grid(row=5,column=0,sticky="e", padx=10,pady=10)

idLabel=Label(miFrame,text="Comentarios:")
idLabel.grid(row=6,column=0,sticky="e", padx=10,pady=10)
#fin frame etiquetas
#frame de botones


miFrame2 = Frame(root)
miFrame2.pack()

botonCrear=Button(miFrame2,text="Crear", command=crear)
botonCrear.grid(row=0,column=0,sticky="e", padx=10,pady=10)

botonLeer=Button(miFrame2,text="Leer", command=leer)
botonLeer.grid(row=0,column=1,sticky="e", padx=10,pady=10)

botonActualizar=Button(miFrame2,text="Actualizar", command=actualizar)
botonActualizar.grid(row=0,column=2,sticky="e", padx=10,pady=10)

botonBorrar=Button(miFrame2,text="Borrar", command=borrar)
botonBorrar.grid(row=0,column=3,sticky="e", padx=10,pady=10)

#fin frame de botones




root.mainloop()
#fin formulario