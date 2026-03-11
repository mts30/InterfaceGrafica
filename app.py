import customtkinter as ctk

# Aparência da aplicação
ctk.set_appearance_mode('dark')

# Janela Principal
app = ctk.CTk()
app.title('Sistema de Login')
app.geometry('350x350')

# Campos
campo_user = ctk.CTkLabel(app, text='Usuário:')
campo_user.pack(pady=10)

entry_user = ctk.CTkEntry(app, placeholder_text='Insira o usuário')
entry_user.pack(pady=10)

campo_senha = ctk.CTkLabel(app, text='Senha:')
campo_senha.pack(pady=10)

entry_senha = ctk.CTkEntry(app, placeholder_text='Insira a senha')
entry_senha.pack(pady=10)

botao = ctk.CTkButton(app, text='Entrar')
botao.pack(pady=10)

app.mainloop()