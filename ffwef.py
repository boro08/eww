import tkinter as tk
from tkinter import ttk, messagebox

# --- Глобальные переменные ---
cart_items = []
catalog_tree = None
cart_tree = None
search_entry = None
total_label = None
status_bar = None
root = None
is_logged_in = False

# --- Функции интерфейса ---

def create_catalog_tab(parent):
    """Создаёт виджеты для вкладки каталога"""
    frame = ttk.Frame(parent, padding=10)
    frame.pack(fill=tk.BOTH, expand=True)

    # Заглушка: таблица с играми
    tree = ttk.Treeview(frame, columns=("Название", "Цена"), show="headings")
    tree.heading("Название", text="Название")
    tree.heading("Цена", text="Цена")
    tree.pack(fill=tk.BOTH, expand=True)

    # Пример данных с добавленными играми
    games = [
        ("Cyberpunk 2077", "2999 ₽"),
        ("Ведьмак 3", "1499 ₽"),
        ("Horizon Zero Dawn", "1999 ₽"),
        ("Doom Eternal", "1799 ₽"),
        ("The Last of Us Part II", "3499 ₽"),
        ("Red Dead Redemption 2", "2999 ₽"),
        ("Ghost of Tsushima", "2499 ₽"),
    ]

    for game in games:
        tree.insert("", tk.END, values=game)

    # Кнопка добавления в корзину
    add_button = ttk.Button(frame, text="Добавить в корзину", command=lambda: add_to_cart(tree))
    add_button.pack(pady=10)

    return tree

def add_to_cart(tree):
    """Добавляет выбранный товар в корзину"""
    selected_item = tree.selection()
    if not selected_item:
        messagebox.showwarning("Предупреждение", "Пожалуйста, выберите игру из каталога.")
        return

    item = tree.item(selected_item)
    game_name, game_price = item['values']

    # Добавляем в корзину
    cart_items.append((game_name, game_price))
    update_cart()

def create_cart_tab(parent):
    """Создаёт виджеты для вкладки корзины"""
    frame = ttk.Frame(parent, padding=10)
    frame.pack(fill=tk.BOTH, expand=True)

    global cart_tree, total_label

    cart_tree = ttk.Treeview(frame, columns=("Название", "Цена"), show="headings")
    cart_tree.heading("Название", text="Название")
    cart_tree.heading("Цена", text="Цена")
    cart_tree.pack(fill=tk.BOTH, expand=True)

    total_label = ttk.Label(frame, text="Итого: 0 ₽", font=("Arial", 12))
    total_label.pack(pady=10)

    # Кнопка удаления из корзины
    remove_button = ttk.Button(frame, text="Удалить выбранное", command=remove_from_cart)
    remove_button.pack(pady=5)

    return cart_tree

def update_cart():
    """Обновляет корзину и сумму"""
    global cart_tree, total_label, cart_items
    cart_tree.delete(*cart_tree.get_children())

    total = 0
    for game_name, game_price in cart_items:
        cart_tree.insert("", tk.END, values=(game_name, game_price))
        total += int(game_price.split()[0])  # Предполагается, что цена всегда в формате "xxx ₽"

    total_label.config(text=f"Итого: {total} ₽")

def remove_from_cart():
    """Удаляет выбранный товар из корзины"""
    selected_item = cart_tree.selection()
    if not selected_item:
        messagebox.showwarning("Предупреждение", "Пожалуйста, выберите игру из корзины.")
        return

    # Удаление выбранного элемента из корзины
    item = cart_tree.item(selected_item)
    game_name = item['values'][0]

    cart_items.remove(next(item for item in cart_items if item[0] == game_name))
    update_cart()

def create_search_tab(parent):
    """Создаёт виджеты для вкладки поиска"""
    frame = ttk.Frame(parent, padding=10)
    frame.pack(fill=tk.BOTH, expand=True)

    global search_entry

    entry = ttk.Entry(frame, width=50)
    entry.pack(pady=5)
    search_entry = entry

    btn_search = ttk.Button(frame, text="Искать", command=lambda: status_bar.config(text=f"Поиск: {entry.get()}"))
    btn_search.pack(pady=5)

def create_menu(root):
    """Создаёт меню приложения"""
    menubar = tk.Menu(root)

    filemenu = tk.Menu(menubar, tearoff=0)
    filemenu.add_command(label="Выход", command=root.quit)
    menubar.add_cascade(label="Файл", menu=filemenu)

    helpmenu = tk.Menu(menubar, tearoff=0)
    helpmenu.add_command(label="О программе")
    menubar.add_cascade(label="Помощь", menu=helpmenu)

    root.config(menu=menubar)

# --- Функции логики ---

def login():
    username = login_entry_username.get().strip()
    password = login_entry_password.get().strip()

    valid_accounts = {"admin": "password"}
    global is_logged_in

    if username in valid_accounts and valid_accounts[username] == password:
        is_logged_in = True
        messagebox.showinfo("Успешно", "Авторизация прошла успешно!")
        create_main_interface()
    else:
        messagebox.showerror("Ошибка", "Неверный логин или пароль.")

def create_main_interface():
    """Создает главное окно после входа"""
    global catalog_tree, cart_tree, status_bar

    # Удаляем вкладку авторизации
    for tab in notebook.tabs():
        notebook.forget(tab)

    # Вкладка каталога
    catalog_frame = ttk.Frame(notebook)
    notebook.add(catalog_frame, text="Каталог игр")
    catalog_tree = create_catalog_tab(catalog_frame)

    # Вкладка корзины
    cart_frame = ttk.Frame(notebook)
    notebook.add(cart_frame, text="Корзина")
    cart_tree = create_cart_tab(cart_frame)

    # Вкладка поиска
    search_frame = ttk.Frame(notebook)
    notebook.add(search_frame, text="Поиск")
    create_search_tab(search_frame)

    status_bar.config(text="Готов к работе")

def create_login_tab(parent):
    frame = ttk.Frame(parent, padding=10)
    parent.add(frame, text="Вход в аккаунт")

    label_username = ttk.Label(frame, text="Логин:")
    label_username.grid(row=0, column=0, sticky=tk.E, padx=5, pady=5)

    global login_entry_username
    login_entry_username = ttk.Entry(frame, width=30)
    login_entry_username.grid(row=0, column=1, sticky=tk.W, padx=5, pady=5)

    label_password = ttk.Label(frame, text="Пароль:")
    label_password.grid(row=1, column=0, sticky=tk.E, padx=5, pady=5)

    global login_entry_password
    login_entry_password = ttk.Entry(frame, show="*", width=30)
    login_entry_password.grid(row=1, column=1, sticky=tk.W, padx=5, pady=5)

    button_login = ttk.Button(frame, text="Войти", command=login)
    button_login.grid(row=2, columnspan=2, pady=10)

# --- Главная функция ---
def main():
    global root, notebook, status_bar

    root = tk.Tk()
    root.title("Магазин видеоигр - Шаблон")
    root.geometry("800x600")

    create_menu(root)

    notebook = ttk.Notebook(root)
    notebook.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

    create_login_tab(notebook)

    status_bar = ttk.Label(root, text="Готов к работе", relief=tk.SUNKEN, anchor=tk.W)
    status_bar.pack(side=tk.BOTTOM, fill=tk.X)

    root.mainloop()

# --- Запуск программы ---
if __name__ == "__main__":
    main()