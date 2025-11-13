"""
Ventana de inicio de sesión del sistema
"""
import tkinter as tk
from tkinter import ttk, messagebox
from database import validate_user_credentials
from main_app import Application


class LoginWindow(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Sistema Oxxitos - Login")
        self.geometry("400x320")
        
        # Configurar estilos
        self.style = ttk.Style()
        self.style.configure("TLabel", font=("Segoe UI", 12))
        self.style.configure("Title.TLabel", font=("Segoe UI", 14, "bold"))
        self.style.configure("TEntry", font=("Segoe UI", 12), padding=8)
        self.style.configure("TButton", font=("Segoe UI", 12), padding=(15, 12))
        
        self._create_login_form()
        
        # Centrar ventana
        self._center_window()
        
        # No permitir redimensionar la ventana (después de centrar)
        self.resizable(False, False)
        self.wm_resizable(False, False)
        
        # Prevenir redimensionamiento mediante eventos
        self.bind("<Configure>", self._on_configure)
        
        # Centrar focus en email
        self.email_entry.focus()
        
        # Manejar cierre de ventana
        self.protocol("WM_DELETE_WINDOW", self._on_cancel)
    
    def _center_window(self):
        self.update_idletasks()
        width = self.winfo_width()
        height = self.winfo_height()
        x = (self.winfo_screenwidth() // 2) - (width // 2)
        y = (self.winfo_screenheight() // 2) - (height // 2)
        self.geometry(f"{width}x{height}+{x}+{y}")
    
    def _on_configure(self, event):
        # Forzar tamaño fijo si se intenta cambiar
        if event.widget == self:
            if self.winfo_width() != 400 or self.winfo_height() != 320:
                self.geometry("400x320")
                self._center_window()
    
    def _create_login_form(self):
        container = ttk.Frame(self, padding=20)
        container.pack(fill=tk.BOTH, expand=True)
        
        # Título
        title = ttk.Label(container, text="Inicio de Sesión", style="Title.TLabel")
        title.pack(pady=(0, 20))
        
        # Campo Email
        email_frame = ttk.Frame(container)
        email_frame.pack(fill=tk.X, pady=10)
        ttk.Label(email_frame, text="Email:").pack(anchor="w")
        self.email_var = tk.StringVar()
        self.email_entry = ttk.Entry(email_frame, textvariable=self.email_var, width=30)
        self.email_entry.pack(fill=tk.X, pady=(5, 0))
        self.email_entry.bind("<Return>", lambda e: self.password_entry.focus())
        
        # Campo Password
        password_frame = ttk.Frame(container)
        password_frame.pack(fill=tk.X, pady=10)
        ttk.Label(password_frame, text="Contraseña:").pack(anchor="w")
        self.password_var = tk.StringVar()
        self.password_entry = ttk.Entry(password_frame, textvariable=self.password_var, 
                                       width=30, show="*")
        self.password_entry.pack(fill=tk.X, pady=(5, 0))
        self.password_entry.bind("<Return>", lambda e: self._on_login())
        
        # Botones
        buttons_frame = ttk.Frame(container)
        buttons_frame.pack(fill=tk.X, pady=(20, 0))
        
        cancel_btn = tk.Button(buttons_frame, text="Cancelar", command=self._on_cancel, 
                              font=("Segoe UI", 12), height=4, width=15, 
                              padx=15, pady=10)
        cancel_btn.pack(side=tk.RIGHT, padx=(10, 0))
        
        login_btn = tk.Button(buttons_frame, text="Ingresar", command=self._on_login,
                             font=("Segoe UI", 12), height=4, width=15,
                             padx=15, pady=10)
        login_btn.pack(side=tk.RIGHT)
    
    def _on_login(self):
        usuario = self.email_var.get().strip()
        password = self.password_var.get().strip()
        
        if not usuario or not password:
            messagebox.showwarning("Datos incompletos", "Por favor ingresa usuario y contraseña.")
            return
        
        # Validar credenciales contra la base de datos
        user_data = validate_user_credentials(usuario, password)
        if user_data:
            self.destroy()
            # Abrir aplicación principal pasando los datos del usuario
            app = Application(user_data=user_data)
            app.mainloop()
        else:
            messagebox.showerror("Error de autenticación", 
                               "Usuario o contraseña incorrectos.")
            self.password_var.set("")
            self.password_entry.focus()
    
    def _on_cancel(self):
        self.destroy()

