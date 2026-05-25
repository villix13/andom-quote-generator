import tkinter as tk
from tkinter import ttk, messagebox
from quote_manager import Quote, QuoteManager

class QuoteApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Генератор случайных цитат")
        self.root.geometry("800x600")

        # Инициализация менеджера с загрузкой предопределённых цитат
        self.manager = QuoteManager(predefined_quotes=[])
        self.manager._load_predefined()  # загружаем или создаём начальный список

        self._create_widgets()
        self._refresh_history_display()

    def _create_widgets(self):
        # --- Панель генерации ---
        gen_frame = ttk.LabelFrame(self.root, text="Случайная цитата")
        gen_frame.pack(padx=10, pady=5, fill="x")

        self.quote_label = tk.Text(gen_frame, height=4, wrap=tk.WORD, font=("Arial", 12))
        self.quote_label.pack(padx=10, pady=5, fill="x")
        self.quote_label.config(state=tk.DISABLED)

        btn_gen = ttk.Button(gen_frame, text="Сгенерировать цитату", command=self._generate_quote)
        btn_gen.pack(pady=5)

        # --- Форма добавления новой цитаты ---
        add_frame = ttk.LabelFrame(self.root, text="Добавить новую цитату")
        add_frame.pack(padx=10, pady=5, fill="x")

        ttk.Label(add_frame, text="Текст:").grid(row=0, column=0, sticky="w", padx=5, pady=2)
        self.text_entry = ttk.Entry(add_frame, width=60)
        self.text_entry.grid(row=0, column=1, padx=5, pady=2)

        ttk.Label(add_frame, text="Автор:").grid(row=1, column=0, sticky="w", padx=5, pady=2)
        self.author_entry = ttk.Entry(add_frame, width=30)
        self.author_entry.grid(row=1, column=1, sticky="w", padx=5, pady=2)

        ttk.Label(add_frame, text="Тема:").grid(row=2, column=0, sticky="w", padx=5, pady=2)
        self.topic_entry = ttk.Entry(add_frame, width=30)
        self.topic_entry.grid(row=2, column=1, sticky="w", padx=5, pady=2)

        btn_add = ttk.Button(add_frame, text="Добавить цитату", command=self._add_quote)
        btn_add.grid(row=3, column=0, columnspan=2, pady=5)

        # --- Фильтрация истории ---
        filter_frame = ttk.LabelFrame(self.root, text="Фильтр истории")
        filter_frame.pack(padx=10, pady=5, fill="x")

        ttk.Label(filter_frame, text="Фильтр по автору:").grid(row=0, column=0, padx=5, pady=2)
        self.author_filter = ttk.Entry(filter_frame, width=20)
        self.author_filter.grid(row=0, column=1, padx=5, pady=2)

        ttk.Label(filter_frame, text="Фильтр по теме:").grid(row=0, column=2, padx=5, pady=2)
        self.topic_filter = ttk.Entry(filter_frame, width=20)
        self.topic_filter.grid(row=0, column=3, padx=5, pady=2)

        btn_filter = ttk.Button(filter_frame, text="Применить фильтр", command=self._apply_filter)
        btn_filter.grid(row=0, column=4, padx=10, pady=2)

        btn_reset = ttk.Button(filter_frame, text="Сбросить фильтр", command=self._reset_filter)
        btn_reset.grid(row=0, column=5, padx=5, pady=2)

        # --- Список истории ---
        history_frame = ttk.LabelFrame(self.root, text="История сгенерированных цитат")
        history_frame.pack(padx=10, pady=5, fill="both", expand=True)

        columns = ("Текст", "Автор", "Тема")
        self.tree = ttk.Treeview(history_frame, columns=columns, show="headings", height=12)
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=250)
        self.tree.pack(side=tk.LEFT, fill="both", expand=True)

        scrollbar = ttk.Scrollbar(history_frame, orient=tk.VERTICAL, command=self.tree.yview)
        scrollbar.pack(side=tk.RIGHT, fill="y")
        self.tree.configure(yscrollcommand=scrollbar.set)

    def _generate_quote(self):
        quote = self.manager.get_random_quote()
        self.quote_label.config(state=tk.NORMAL)
        self.quote_label.delete(1.0, tk.END)
        self.quote_label.insert(tk.END, f"«{quote.text}»\n\n— {quote.author} (тема: {quote.topic})")
        self.quote_label.config(state=tk.DISABLED)
        self._refresh_history_display()

    def _add_quote(self):
        text = self.text_entry.get()
        author = self.author_entry.get()
        topic = self.topic_entry.get()
        if not text.strip() or not author.strip() or not topic.strip():
            messagebox.showerror("Ошибка", "Все поля должны быть заполнены!")
            return
        if self.manager.add_quote(text, author, topic):
            messagebox.showinfo("Успех", "Цитата добавлена в коллекцию!")
            self.text_entry.delete(0, tk.END)
            self.author_entry.delete(0, tk.END)
            self.topic_entry.delete(0, tk.END)
        else:
            messagebox.showerror("Ошибка", "Не удалось добавить цитату.")

    def _refresh_history_display(self):
        for row in self.tree.get_children():
            self.tree.delete(row)
        author_f = self.author_filter.get()
        topic_f = self.topic_filter.get()
        filtered = self.manager.get_filtered_history(author_f, topic_f)
        for quote in filtered:
            self.tree.insert("", tk.END, values=(quote.text, quote.author, quote.topic))

    def _apply_filter(self):
        self._refresh_history_display()

    def _reset_filter(self):
        self.author_filter.delete(0, tk.END)
        self.topic_filter.delete(0, tk.END)
        self._refresh_history_display()