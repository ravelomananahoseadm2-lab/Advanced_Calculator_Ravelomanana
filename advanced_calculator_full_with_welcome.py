"""
Advanced Calculator
Created by Ravelomanana Hoséa - Madagascar
"""

import tkinter as tk
from tkinter import filedialog, messagebox
import math, ast, operator

try:
    import winsound
except Exception:
    winsound = None

# --- Secure Evaluation ---
allowed_operators = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.USub: operator.neg,
}

def safe_eval(expr):
    try:
        tree = ast.parse(expr, mode="eval")
        return _eval_node(tree.body)
    except Exception:
        raise ValueError("Invalid Expression")

def _eval_node(node):
    if isinstance(node, ast.BinOp):
        if type(node.op) in allowed_operators:
            return allowed_operators[type(node.op)](_eval_node(node.left), _eval_node(node.right))
        raise ValueError("Disallowed operator")
    elif isinstance(node, ast.UnaryOp):
        if type(node.op) in allowed_operators:
            return allowed_operators[type(node.op)](_eval_node(node.operand))
        raise ValueError("Disallowed unary operator")
    elif isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
        return node.value
    raise ValueError("Unsupported syntax")

# --- Calculator logic ---
def ajouter(caractere):
    entree_var.set(entree_var.get() + str(caractere))
    feedback_visuel(caractere)

def effacer():
    entree_var.set("")
    feedback_visuel("C")

def effacer_dernier():
    entree_var.set(entree_var.get()[:-1])
    feedback_visuel("⌫")

def calculer(event=None):
    try:
        expression = entree_var.get().replace("÷", "/").replace("×", "*").replace("^", "**")
        resultat = safe_eval(expression)
        entree_var.set(format_resultat(resultat))
        ajouter_historique(f"{expression} = {resultat}")
    except ZeroDivisionError:
        entree_var.set("Error: ÷0")
    except ValueError:
        entree_var.set("Error")
    feedback_visuel("=")

def format_resultat(val):
    try:
        return f"{val:.6g}"
    except Exception:
        return str(val)

def racine():
    try:
        valeur = float(entree_var.get())
        if valeur < 0:
            raise ValueError
        resultat = math.sqrt(valeur)
        entree_var.set(format_resultat(resultat))
        ajouter_historique(f"√{valeur} = {resultat}")
    except ValueError:
        entree_var.set("Error")
    feedback_visuel("√")

def pourcentage():
    try:
        valeur = float(entree_var.get())
        resultat = valeur / 100
        entree_var.set(format_resultat(resultat))
        ajouter_historique(f"{valeur}% = {resultat}")
    except ValueError:
        entree_var.set("Error")
    feedback_visuel("%")

def trigonometrie(fonction):
    try:
        valeur = float(entree_var.get())
        if mode_trigo.get() == "degrees":
            valeur = math.radians(valeur)
        resultat = getattr(math, fonction)(valeur)
        entree_var.set(format_resultat(resultat))
        ajouter_historique(f"{fonction}({valeur}) = {resultat}")
    except Exception:
        entree_var.set("Error")
    feedback_visuel(fonction)

def trigonometrie_hyperbolique(fonction):
    try:
        valeur = float(entree_var.get())
        resultat = getattr(math, fonction)(valeur)
        entree_var.set(format_resultat(resultat))
        ajouter_historique(f"{fonction}({valeur}) = {resultat}")
    except Exception:
        entree_var.set("Error")
    feedback_visuel(fonction)

def logarithme(fonction):
    try:
        valeur = float(entree_var.get())
        if valeur <= 0:
            raise ValueError
        resultat = math.log10(valeur) if fonction == "log" else math.log(valeur)
        entree_var.set(format_resultat(resultat))
        ajouter_historique(f"{fonction}({valeur}) = {resultat}")
    except Exception:
        entree_var.set("Error")
    feedback_visuel(fonction)

def exponentielle():
    try:
        valeur = float(entree_var.get())
        resultat = math.exp(valeur)
        entree_var.set(format_resultat(resultat))
        ajouter_historique(f"exp({valeur}) = {resultat}")
    except Exception:
        entree_var.set("Error")
    feedback_visuel("exp")

def factorielle():
    try:
        valeur = int(float(entree_var.get()))
        if valeur < 0:
            raise ValueError
        resultat = math.factorial(valeur)
        entree_var.set(str(resultat))
        ajouter_historique(f"{valeur}! = {resultat}")
    except Exception:
        entree_var.set("Error")
    feedback_visuel("n!")

# --- Feedback + sound toggle ---
def feedback_visuel(texte):
    if son_active.get() and winsound:
        try:
            winsound.Beep(1000, 40)
        except Exception:
            pass
    bouton = boutons_mapping.get(texte)
    if bouton:
        original = bouton.cget("bg")
        bouton.config(bg="yellow")
        fenetre.after(120, lambda: bouton.config(bg=original))

# --- History ---
def ajouter_historique(texte):
    historique.config(state="normal")
    historique.insert(tk.END, texte + "\n")
    historique.see(tk.END)
    historique.config(state="disabled")

def exporter_historique():
    contenu = historique.get("1.0", tk.END).strip()
    if not contenu:
        messagebox.showwarning("Warning", "History is empty, nothing to export.")
        return
    fichier = filedialog.asksaveasfilename(defaultextension=".txt",
                                          filetypes=[("Text File", "*.txt"), ("All Files", "*.*")])
    if fichier:
        with open(fichier, "w", encoding="utf-8") as f:
            f.write(contenu)
        messagebox.showinfo("Success", f"History exported to:\n{fichier}")

# --- GUI setup ---
fenetre = tk.Tk()
fenetre.title("Advanced Calculator - Created by Ravelomanana Hoséa (Madagascar)")
fenetre.iconbitmap("mon_logo.ico")
fenetre.geometry("600x820")
fenetre.resizable(True, True)

# Welcome message
messagebox.showinfo("Welcome", "Welcome to the Advanced Calculator!\n\nCreated by Ravelomanana Hoséa - Madagascar")

# Sound toggle
son_active = tk.BooleanVar(value=True)
tk.Checkbutton(fenetre, text="Sound ON/OFF", variable=son_active).pack()

# Menu About
def show_about():
    messagebox.showinfo("About", "Advanced Calculator\nCreated by Ravelomanana Hoséa - Madagascar\nVersion 1.0")

menu_bar = tk.Menu(fenetre)
help_menu = tk.Menu(menu_bar, tearoff=0)
help_menu.add_command(label="About", command=show_about)
menu_bar.add_cascade(label="Help", menu=help_menu)
fenetre.config(menu=menu_bar)

# Entry display
entree_var = tk.StringVar()
entree = tk.Entry(fenetre, textvariable=entree_var, font=("Arial", 22), bd=10, relief="sunken", justify="right")
entree.pack(fill="x", padx=10, pady=10)

# Keyboard bindings
fenetre.bind("<Return>", calculer)
fenetre.bind("<KP_Enter>", calculer)
fenetre.bind("<BackSpace>", lambda e: effacer_dernier())
fenetre.bind("<Escape>", lambda e: effacer())
for key in "0123456789.+-*/^":
    fenetre.bind(key, lambda e, t=key: ajouter(t))

pave_numerique = {
    "<KP_0>": "0", "<KP_1>": "1", "<KP_2>": "2", "<KP_3>": "3",
    "<KP_4>": "4", "<KP_5>": "5", "<KP_6>": "6", "<KP_7>": "7",
    "<KP_8>": "8", "<KP_9>": "9", "<KP_Decimal>": ".",
    "<KP_Add>": "+", "<KP_Subtract>": "-", "<KP_Multiply>": "*",
    "<KP_Divide>": "/",
}
for k, v in pave_numerique.items():
    fenetre.bind(k, lambda e, t=v: ajouter(t))

cadre = tk.Frame(fenetre)
cadre.pack(pady=5)
boutons_mapping = {}
buttons_def = [
    ("7", 1, 0), ("8", 1, 1), ("9", 1, 2), ("÷", 1, 3),
    ("4", 2, 0), ("5", 2, 1), ("6", 2, 2), ("×", 2, 3),
    ("1", 3, 0), ("2", 3, 1), ("3", 3, 2), ("-", 3, 3),
    ("0", 4, 0), (".", 4, 1), ("^", 4, 2), ("+", 4, 3),
]
for (txt, r, c) in buttons_def:
    btn = tk.Button(cadre, text=txt, width=6, height=2, font=("Arial", 16), command=lambda t=txt: ajouter(t))
    btn.grid(row=r, column=c, padx=4, pady=4)
    boutons_mapping[txt] = btn

btn_racine = tk.Button(cadre, text="√", width=6, height=2, font=("Arial", 16), command=racine)
btn_racine.grid(row=5, column=0, padx=4, pady=4)
boutons_mapping["√"] = btn_racine

btn_pourcent = tk.Button(cadre, text="%", width=6, height=2, font=("Arial", 16), command=pourcentage)
btn_pourcent.grid(row=5, column=1, padx=4, pady=4)
boutons_mapping["%"] = btn_pourcent

btn_clear = tk.Button(cadre, text="C", width=6, height=2, font=("Arial", 16), command=effacer)
btn_clear.grid(row=5, column=2, padx=4, pady=4)
boutons_mapping["C"] = btn_clear

btn_back = tk.Button(cadre, text="⌫", width=6, height=2, font=("Arial", 16), command=effacer_dernier)
btn_back.grid(row=5, column=3, padx=4, pady=4)
boutons_mapping["⌫"] = btn_back

btn_equal = tk.Button(cadre, text="=", width=28, height=2, font=("Arial", 16), command=calculer)
btn_equal.grid(row=6, column=0, columnspan=4, padx=4, pady=8, sticky="nsew")
boutons_mapping["="] = btn_equal

# Scientific buttons
cadre_sci = tk.Frame(fenetre)
cadre_sci.pack(pady=6)
sci_buttons = [("sin", "sin"), ("cos", "cos"), ("tan", "tan"), ("log", "log"), ("ln", "ln"), ("exp", "exp"), ("n!", "fact")]
for i, (label, func) in enumerate(sci_buttons):
    if func == "exp":
        cmd = exponentielle
    elif func == "fact":
        cmd = factorielle
    elif func in ("log", "ln"):
        cmd = lambda f=func: logarithme(f)
    else:
        cmd = lambda f=func: trigonometrie(f)
    btn = tk.Button(cadre_sci, text=label, width=6, height=2, font=("Arial", 12), command=cmd)
    btn.grid(row=0, column=i, padx=3, pady=3)
    boutons_mapping[label] = btn

cadre_hyp = tk.Frame(fenetre)
cadre_hyp.pack(pady=4)
for i, func in enumerate(("sinh", "cosh", "tanh")):
    btn = tk.Button(cadre_hyp, text=func, width=8, height=2, font=("Arial", 12),
                    command=lambda f=func: trigonometrie_hyperbolique(f))
    btn.grid(row=0, column=i, padx=4, pady=3)
    boutons_mapping[func] = btn

cadre_mode_trigo = tk.Frame(fenetre)
cadre_mode_trigo.pack(pady=4)
mode_trigo = tk.StringVar(value="radians")
tk.Label(cadre_mode_trigo, text="Trig mode:", font=("Arial", 10)).pack(side="left")
tk.Radiobutton(cadre_mode_trigo, text="Radians", variable=mode_trigo, value="radians").pack(side="left")
tk.Radiobutton(cadre_mode_trigo, text="Degrees", variable=mode_trigo, value="degrees").pack(side="left")

cadre_mode_calc = tk.Frame(fenetre)
cadre_mode_calc.pack(pady=4)
mode_calc = tk.StringVar(value="simple")

def basculer_mode():
    if mode_calc.get() == "simple":
        cadre_sci.pack_forget()
        cadre_hyp.pack_forget()
        cadre_mode_trigo.pack_forget()
    else:
        cadre_sci.pack(pady=6)
        cadre_hyp.pack(pady=4)
        cadre_mode_trigo.pack(pady=4)

tk.Label(cadre_mode_calc, text="Mode:", font=("Arial", 10)).pack(side="left")
tk.Radiobutton(cadre_mode_calc, text="Simple", variable=mode_calc, value="simple", command=basculer_mode).pack(side="left")
tk.Radiobutton(cadre_mode_calc, text="Scientific", variable=mode_calc, value="scientific", command=basculer_mode).pack(side="left")

tk.Label(fenetre, text="Calculation history:", font=("Arial", 12)).pack(pady=(8, 0))
historique = tk.Text(fenetre, height=8, font=("Arial", 11), state="disabled")
historique.pack(fill="both", padx=10, pady=6)

tk.Button(fenetre, text="Export history", font=("Arial", 12), bg="lightblue", command=exporter_historique).pack(pady=6)
tk.Label(fenetre, text="Created by Ravelomanana Hoséa - Madagascar", font=("Arial", 10), fg="gray").pack(side="bottom", pady=6)

basculer_mode()
entree.focus_set()
fenetre.mainloop()
