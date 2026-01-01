import os
import random
import ctypes
import tkinter as tk
from PIL import Image, ImageTk

simulador_lib = ctypes.CDLL('./lib/**')
simulador_lib.add_server.argtypes = [ctypes.c_char_p, ctypes.c_int, ctypes.c_int]
simulador_lib.add_server.restype = None
simulador_lib.add_host.argtypes = [ctypes.c_char_p, ctypes.c_int, ctypes.c_int]
simulador_lib.add_host.restype = None
simulador_lib.list_servers.argtypes = [ctypes.c_char_p]
simulador_lib.list_servers.restype = None
simulador_lib.list_hosts.argtypes = [ctypes.c_char_p]
simulador_lib.list_hosts.restype = None

app = tk.Tk()
app.title("Simulador de Redes")
app.geometry("1000x600")

label = tk.Label(app, text="Simulador de Redes Python/C", font=("Helvetica", 20))
label.pack(pady=20)

def add_server():
    nodes = []

    def click():
        entry = tk.Entry(app)
        entry.pack(pady=5)
        nodes.append(entry)

    def create_server(ip):
        server_frame = tk.Frame(app)

        x = random.randint(0, app.winfo_width() - 150)
        y = random.randint(0, app.winfo_height() - 150)

        server_frame.place(x=x, y=y)

        server_image = Image.open("templates/server.png")
        server_image = server_image.resize((150, 100), Image.LANCZOS)
        server_photo = ImageTk.PhotoImage(server_image)

        image_label = tk.Label(server_frame, image=server_photo)
        image_label.image = server_photo
        image_label.pack(pady=10)

        ip_label = tk.Label(server_frame, text=ip.decode('utf-8'), font=("Helvetica", 12))
        ip_label.pack()
        simulador_lib.add_server(ip, x, y)
    def processar_entries():
        for campo in nodes:
            ip = campo.get().encode('utf-8')
            if ip:
                create_server(ip)
                campo.destroy()
                nodes.remove(campo)

    botao = tk.Button(app, text="Criar server", command=click, width=20, height=2)
    botao.place(x=30, y=70)

    botao2 = tk.Button(app, text="Adicionar IP", command=processar_entries,)
    botao2.place(x=70, y=130)
def add_host():
    nodes = []

    def click():
        entry = tk.Entry(app)
        entry.pack(pady=5)
        nodes.append(entry)

    def create_server(ip):
        server_frame = tk.Frame(app)

        x = random.randint(0, app.winfo_width() - 150)
        y = random.randint(0, app.winfo_height() - 150)

        server_frame.place(x=x, y=y)

        server_image = Image.open("templates/host.png")
        server_image = server_image.resize((150, 100), Image.LANCZOS)
        server_photo = ImageTk.PhotoImage(server_image)

        image_label = tk.Label(server_frame, image=server_photo)
        image_label.image = server_photo
        image_label.pack(pady=10)

        ip_label = tk.Label(server_frame, text=ip.decode('utf-8'), font=("Helvetica", 12))
        ip_label.pack()
        simulador_lib.add_host(ip, x, y)
    def processar_entries():
        for campo in nodes:
            ip = campo.get().encode('utf-8')
            if ip:
                create_server(ip)
                campo.destroy()
                nodes.remove(campo)

    botao = tk.Button(app, text="Criar host", command=click, width=20, height=2)
    botao.place(x=30, y=200)

    botao2 = tk.Button(app, text="Adicionar IP", command=processar_entries,)
    botao2.place(x=70, y=260)

def list_servers():
    def listar():
        a = "SERVER"
        simulador_lib.list_servers(a.encode('utf-8'))
        with open("tempf.txt", "r") as arquivo:
            data = arquivo.read()
        label = tk.Label(app, text=data)
        label.pack(pady=10)
        os.remove("tempf.txt")

        def remove():
            label.pack_forget()

        app.after(15000, remove)
    botao = tk.Button(app, text="Listar servidores", command=listar, width=20, height=2)
    botao.place(x=30, y=310)

def list_hosts():
    def listar():
        a = "HOST"
        simulador_lib.list_hosts(a.encode('utf-8'))
        with open("tempf.txt", "r") as arquivo:
            data = arquivo.read()
        label = tk.Label(app, text=data)
        label.pack(pady=10)
        os.remove("tempf.txt")

        def remove():
            label.pack_forget()

        app.after(15000, remove)
    botao = tk.Button(app, text="Listar hosts", command=listar, width=20, height=2)
    botao.place(x=30, y=380)

list_servers()
list_hosts()
add_server()
add_host()
################################
app.mainloop()
