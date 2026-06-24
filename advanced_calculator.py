

import tkinter as tk
from tkinter import ttk
import math
import statistics
from datetime import date


BG        = "#0d0d1a"   # Deep dark background
PANEL     = "#12122a"   # Slightly lighter panel
DISPLAY   = "#07071a"   # Display area background

# Neon accent colors
NEON_PINK   = "#ff2d78"
NEON_CYAN   = "#00f5ff"
NEON_GREEN  = "#39ff14"
NEON_PURPLE = "#bf00ff"
NEON_YELLOW = "#fff200"
NEON_ORANGE = "#ff6a00"


TAB_COLORS = {
    "Standard":    NEON_CYAN,
    "Scientific":  NEON_PURPLE,
    "Statistics":  NEON_GREEN,
    "Currency":    NEON_YELLOW,
    "Temperature": NEON_ORANGE,
    "Percentage":  NEON_PINK,
}

TEXT    = "#ffffff"
MUTED   = "#888899"
DARK_BTN = "#1a1a35"


def neon_btn(parent, text, cmd, color, r, c, cs=1, rs=1, fs=13, ipy=10):
    """
    Creates a neon-styled button.
    color  : neon foreground/border color for this tab
    cs/rs  : columnspan / rowspan
    ipy    : internal vertical padding
    """
    b = tk.Button(
        parent, text=text, command=cmd,
        bg=DARK_BTN, fg=color,
        font=("Consolas", fs, "bold"),
        relief="flat", bd=0, cursor="hand2",
        activebackground=color, activeforeground=BG,
        highlightthickness=1, highlightbackground=color,
    )
    b.grid(row=r, column=c, columnspan=cs, rowspan=rs,
           sticky="nsew", padx=3, pady=3, ipady=ipy)
    b.bind("<Enter>", lambda e: b.config(bg=color, fg=BG))
    b.bind("<Leave>", lambda e: b.config(bg=DARK_BTN, fg=color))
    return b


def section_label(parent, text, color):
    """Neon-colored section heading label."""
    tk.Label(parent, text=text, bg=BG, fg=color,
             font=("Consolas", 12, "bold")).pack(anchor="w", padx=14, pady=(10, 2))


def neon_entry(parent, width=30, font_size=13):
    """Styled Entry widget with neon look."""
    e = tk.Entry(parent, bg=DISPLAY, fg=NEON_CYAN,
                 font=("Consolas", font_size, "bold"),
                 insertbackground=NEON_CYAN,
                 relief="flat", bd=5, width=width,
                 highlightthickness=1, highlightbackground=NEON_CYAN)
    return e


def neon_label_pair(parent, label_text, color, row):
    """Creates a key-value label row for result display."""
    tk.Label(parent, text=label_text, bg=PANEL, fg=MUTED,
             font=("Consolas", 11), anchor="w").grid(
                 row=row, column=0, sticky="w", padx=14, pady=3)
    var = tk.StringVar(value="—")
    tk.Label(parent, textvariable=var, bg=PANEL, fg=color,
             font=("Consolas", 12, "bold"), anchor="e").grid(
                 row=row, column=1, sticky="e", padx=14, pady=3)
    return var


# ══════════════════════════════════════════════════════
#  TAB 1 — STANDARD CALCULATOR
#  Uses Python eval() for arithmetic expression evaluation.
#  History stored in a list (max 15 entries).
# ══════════════════════════════════════════════════════
def build_standard(frame):
    CLR = TAB_COLORS["Standard"]
    expr_var   = tk.StringVar(value="")
    result_var = tk.StringVar(value="0")
    history    = []

    # Display
    df = tk.Frame(frame, bg=DISPLAY, highlightthickness=1, highlightbackground=CLR)
    df.pack(fill="x", padx=10, pady=(10, 4))
    tk.Label(df, textvariable=expr_var, bg=DISPLAY, fg=MUTED,
             font=("Consolas", 11), anchor="e").pack(fill="x", padx=10, pady=(6, 0))
    tk.Label(df, textvariable=result_var, bg=DISPLAY, fg=CLR,
             font=("Consolas", 30, "bold"), anchor="e").pack(fill="x", padx=10, pady=(0, 10))

    def press(v):
        cur = expr_var.get()
        # After a completed calculation, start fresh on digit press
        if result_var.get() not in ("0", "Error") and cur.endswith("="):
            expr_var.set("")
        expr_var.set(expr_var.get() + str(v))
        result_var.set(expr_var.get())

    def clear():
        expr_var.set(""); result_var.set("0")

    def backspace():
        expr_var.set(expr_var.get()[:-1])
        result_var.set(expr_var.get() or "0")

    def calculate():
        exp = expr_var.get().replace("×", "*").replace("÷", "/").replace("−", "-")
        if not exp: return
        try:
            result = eval(exp)          # Evaluates arithmetic string as Python code
            result = round(result, 10)
            history.insert(0, f"{exp} = {result}")
            if len(history) > 15: history.pop()
            refresh_hist()
            expr_var.set(f"{exp} =")
            result_var.set(str(result))
        except ZeroDivisionError:
            result_var.set("Div/0!"); expr_var.set("")
        except:
            result_var.set("Error"); expr_var.set("")

    def refresh_hist():
        hb.delete(0, tk.END)
        for item in history:
            hb.insert(tk.END, "  " + item)

    # Button grid
    bf = tk.Frame(frame, bg=PANEL)
    bf.pack(fill="both", expand=True, padx=10, pady=4)
    for c in range(4): bf.columnconfigure(c, weight=1)

    rows = [
        [("AC",clear,NEON_PINK),  ("⌫",backspace,CLR), ("%",lambda:press("%"),CLR), ("÷",lambda:press("÷"),NEON_PURPLE)],
        [("7",lambda:press("7"),CLR),("8",lambda:press("8"),CLR),("9",lambda:press("9"),CLR),("×",lambda:press("×"),NEON_PURPLE)],
        [("4",lambda:press("4"),CLR),("5",lambda:press("5"),CLR),("6",lambda:press("6"),CLR),("−",lambda:press("−"),NEON_PURPLE)],
        [("1",lambda:press("1"),CLR),("2",lambda:press("2"),CLR),("3",lambda:press("3"),CLR),("+",lambda:press("+"),NEON_PURPLE)],
    ]
    for ri, row in enumerate(rows):
        for ci, (lbl, cmd, col) in enumerate(row):
            neon_btn(bf, lbl, cmd, col, ri, ci)
    for r in range(4): bf.rowconfigure(r, weight=1)

    # Bottom row: 0 spans 2, dot, =
    bf2 = tk.Frame(frame, bg=PANEL)
    bf2.pack(fill="x", padx=10, pady=(0, 4))
    for c in range(4): bf2.columnconfigure(c, weight=1)
    neon_btn(bf2, "0", lambda: press("0"), CLR, 0, 0, cs=2)
    neon_btn(bf2, ".", lambda: press("."), CLR, 0, 2)
    neon_btn(bf2, "=", calculate, NEON_PINK, 0, 3, ipy=10)

    # History listbox
    tk.Label(frame, text="History", bg=BG, fg=MUTED,
             font=("Consolas", 10)).pack(anchor="w", padx=12)
    hb = tk.Listbox(frame, bg=DISPLAY, fg=MUTED, font=("Consolas", 10),
                    height=4, selectbackground=DARK_BTN,
                    bd=0, highlightthickness=1, highlightbackground=CLR)
    hb.pack(fill="x", padx=10, pady=(0, 8))


# ══════════════════════════════════════════════════════
#  TAB 2 — SCIENTIFIC CALCULATOR
#  Uses Python's math module.
#  math.radians() converts degrees to radians for trig.
#  math.degrees() converts radians back for inverse trig.
#  math.factorial() computes n! for non-negative integers.
# ══════════════════════════════════════════════════════
def build_scientific(frame):
    CLR = TAB_COLORS["Scientific"]
    val_var  = tk.StringVar(value="0")
    expr_var = tk.StringVar(value="")
    deg_mode = tk.BooleanVar(value=True)    # True = Degrees, False = Radians
    left     = [None]
    op       = [None]

    df = tk.Frame(frame, bg=DISPLAY, highlightthickness=1, highlightbackground=CLR)
    df.pack(fill="x", padx=10, pady=(10, 4))
    tk.Label(df, textvariable=expr_var, bg=DISPLAY, fg=MUTED,
             font=("Consolas", 10), anchor="e").pack(fill="x", padx=8, pady=(5, 0))
    tk.Label(df, textvariable=val_var, bg=DISPLAY, fg=CLR,
             font=("Consolas", 26, "bold"), anchor="e").pack(fill="x", padx=8, pady=(0, 8))

    def press_n(n):
        cur = val_var.get()
        val_var.set(n if cur == "0" else cur + n)

    def press_dot():
        if "." not in val_var.get(): val_var.set(val_var.get() + ".")

    def press_op(o):
        left[0] = float(val_var.get())
        op[0] = o
        expr_var.set(f"{left[0]} {o}")
        val_var.set("0")

    def equals():
        if op[0] is None: return
        try:
            r = float(val_var.get()); l = left[0]
            ops = {"+": l+r, "-": l-r, "*": l*r, "/": l/r, "**": l**r}
            res = ops[op[0]]
            expr_var.set(f"{l} {op[0]} {r} =")
            val_var.set(str(round(res, 10)))
            op[0] = None
        except ZeroDivisionError:
            val_var.set("Error")

    def apply_fn(fn):
        """Reads current display value and applies math function."""
        try:
            x = float(val_var.get())
            to_r = lambda v: math.radians(v) if deg_mode.get() else v
            to_d = lambda v: math.degrees(v) if deg_mode.get() else v
            fmap = {
                "sin":   lambda v: math.sin(to_r(v)),
                "cos":   lambda v: math.cos(to_r(v)),
                "tan":   lambda v: math.tan(to_r(v)),
                "sin⁻¹": lambda v: to_d(math.asin(v)),
                "cos⁻¹": lambda v: to_d(math.acos(v)),
                "tan⁻¹": lambda v: to_d(math.atan(v)),
                "log":   lambda v: math.log10(v),       # base-10 logarithm
                "ln":    lambda v: math.log(v),          # natural logarithm (base e)
                "√":     lambda v: math.sqrt(v),
                "∛":     lambda v: v ** (1/3),
                "eˣ":    lambda v: math.exp(v),
                "x²":    lambda v: v ** 2,
                "x³":    lambda v: v ** 3,
                "1/x":   lambda v: 1 / v,
                "|x|":   lambda v: abs(v),
                "n!":    lambda v: float(math.factorial(int(v))),
            }
            result = fmap[fn](x)
            expr_var.set(f"{fn}({x}) =")
            val_var.set(str(round(result, 8)))
        except Exception as e:
            val_var.set("Error")

    def clear():
        val_var.set("0"); expr_var.set("")
        left[0] = None; op[0] = None

    def toggle_deg():
        deg_mode.set(not deg_mode.get())
        deg_btn.config(text="DEG" if deg_mode.get() else "RAD")

    # Function buttons — 4 per row
    ff = tk.Frame(frame, bg=PANEL)
    ff.pack(fill="x", padx=10, pady=(4, 2))
    for c in range(4): ff.columnconfigure(c, weight=1)

    fns = ["sin","cos","tan","sin⁻¹","cos⁻¹","tan⁻¹",
           "log","ln","√","∛","eˣ","x²","x³","1/x","|x|","n!"]
    for i, fn in enumerate(fns):
        neon_btn(ff, fn, lambda f=fn: apply_fn(f), CLR, i//4, i%4, ipy=5, fs=10)
    for r in range(4): ff.rowconfigure(r, weight=1)

    # Constants + deg/rad row
    ef = tk.Frame(frame, bg=PANEL)
    ef.pack(fill="x", padx=10, pady=(0, 2))
    for c in range(4): ef.columnconfigure(c, weight=1)
    neon_btn(ef, "π", lambda: val_var.set(str(round(math.pi, 10))), NEON_YELLOW, 0, 0, ipy=5)
    neon_btn(ef, "e", lambda: val_var.set(str(round(math.e, 10))),  NEON_YELLOW, 0, 1, ipy=5)
    neon_btn(ef, "xⁿ", lambda: press_op("**"), CLR, 0, 2, ipy=5)
    deg_btn = tk.Button(ef, text="DEG", command=toggle_deg,
                        bg=DARK_BTN, fg=NEON_ORANGE, font=("Consolas", 10, "bold"),
                        relief="flat", cursor="hand2",
                        highlightthickness=1, highlightbackground=NEON_ORANGE)
    deg_btn.grid(row=0, column=3, sticky="nsew", padx=3, pady=3, ipady=5)

    # Number pad
    nf = tk.Frame(frame, bg=PANEL)
    nf.pack(fill="both", expand=True, padx=10, pady=(2, 10))
    for c in range(4): nf.columnconfigure(c, weight=1)

    npad = [
        [("AC",clear,NEON_PINK),  ("+",lambda:press_op("+"),CLR), ("−",lambda:press_op("-"),CLR), ("×",lambda:press_op("*"),CLR)],
        [("7",lambda:press_n("7"),CLR),("8",lambda:press_n("8"),CLR),("9",lambda:press_n("9"),CLR),("÷",lambda:press_op("/"),CLR)],
        [("4",lambda:press_n("4"),CLR),("5",lambda:press_n("5"),CLR),("6",lambda:press_n("6"),CLR),("=",equals,NEON_PINK)],
        [("1",lambda:press_n("1"),CLR),("2",lambda:press_n("2"),CLR),("3",lambda:press_n("3"),CLR),("0",lambda:press_n("0"),CLR)],
        [(".",press_dot,CLR), ("⌫",lambda:val_var.set(val_var.get()[:-1] or "0"),CLR)],
    ]
    for ri, row in enumerate(npad):
        for ci, (lbl, cmd, col) in enumerate(row):
            neon_btn(nf, lbl, cmd, col, ri, ci, ipy=8)
    for r in range(5): nf.rowconfigure(r, weight=1)


# ══════════════════════════════════════════════════════
#  TAB 3 — STATISTICS CALCULATOR
#  Uses Python's built-in statistics module.
#  statistics.mean()     — arithmetic average
#  statistics.median()   — middle value of sorted data
#  statistics.stdev()    — sample standard deviation (divides by n-1)
#  statistics.variance() — sample variance
#  statistics.mode()     — most frequently occurring value
# ══════════════════════════════════════════════════════
def build_statistics(frame):
    CLR = TAB_COLORS["Statistics"]
    section_label(frame, "Enter numbers separated by commas:", CLR)

    entry = tk.Entry(frame, bg=DISPLAY, fg=CLR,
                     font=("Consolas", 13, "bold"),
                     insertbackground=CLR, relief="flat", bd=6,
                     highlightthickness=1, highlightbackground=CLR)
    entry.pack(fill="x", padx=14, pady=(0, 8))
    entry.insert(0, "5, 10, 15, 20, 25, 30")

    res_frame = tk.Frame(frame, bg=PANEL,
                         highlightthickness=1, highlightbackground=CLR)
    res_frame.pack(fill="both", expand=True, padx=14, pady=4)
    res_frame.columnconfigure(1, weight=1)

    stat_keys = ["Count","Sum","Mean","Median","Mode",
                 "Std Dev (σ)","Variance (σ²)","Min","Max","Range"]
    svars = {}
    for i, key in enumerate(stat_keys):
        svars[key] = neon_label_pair(res_frame, key, CLR, i)

    def compute():
        raw = entry.get()
        try:
            data = [float(x.strip()) for x in raw.split(",") if x.strip()]
            if len(data) < 2:
                for v in svars.values(): v.set("Need ≥ 2 values")
                return
            n = len(data)
            mn, mx = min(data), max(data)
            mean   = statistics.mean(data)
            median = statistics.median(data)
            stdev  = statistics.stdev(data)
            var    = statistics.variance(data)
            try:   mode = statistics.mode(data)
            except: mode = "No unique"
            vals = [n, round(sum(data),4), round(mean,4), round(median,4),
                    mode, round(stdev,4), round(var,4), mn, mx, round(mx-mn,4)]
            for key, val in zip(stat_keys, vals):
                svars[key].set(str(val))
        except ValueError:
            for v in svars.values(): v.set("Invalid input")

    tk.Button(frame, text="  Calculate  ", command=compute,
              bg=DARK_BTN, fg=CLR, font=("Consolas", 12, "bold"),
              relief="flat", cursor="hand2", pady=8,
              highlightthickness=1, highlightbackground=CLR).pack(pady=10)
    compute()


# ══════════════════════════════════════════════════════
#  TAB 4 — CURRENCY CONVERTER
#  Uses fixed exchange rates relative to USD (offline).
#  Formula: result = (amount / from_rate) * to_rate
#  Rates are manually defined — update them for live rates.
# ══════════════════════════════════════════════════════
def build_currency(frame):
    CLR = TAB_COLORS["Currency"]

    # Exchange rates relative to 1 USD (approximate offline rates)
    RATES = {
        "USD 🇺🇸": 1.0,
        "INR 🇮🇳": 83.5,
        "EUR 🇪🇺": 0.92,
        "GBP 🇬🇧": 0.79,
        "JPY 🇯🇵": 149.5,
        "CAD 🇨🇦": 1.36,
        "AUD 🇦🇺": 1.53,
        "CHF 🇨🇭": 0.90,
        "CNY 🇨🇳": 7.24,
        "SGD 🇸🇬": 1.34,
        "AED 🇦🇪": 3.67,
        "SAR 🇸🇦": 3.75,
        "BDT 🇧🇩": 110.0,
        "PKR 🇵🇰": 278.0,
        "MYR 🇲🇾": 4.72,
    }
    currencies = list(RATES.keys())

    section_label(frame, "Amount:", CLR)
    amt_entry = tk.Entry(frame, bg=DISPLAY, fg=CLR,
                         font=("Consolas", 16, "bold"),
                         insertbackground=CLR, relief="flat", bd=6,
                         highlightthickness=1, highlightbackground=CLR)
    amt_entry.pack(fill="x", padx=14, pady=(0, 10))
    amt_entry.insert(0, "1000")

    row_frame = tk.Frame(frame, bg=BG)
    row_frame.pack(fill="x", padx=14)
    row_frame.columnconfigure(0, weight=1)
    row_frame.columnconfigure(2, weight=1)

    def styled_combo(parent, col):
        """Creates a styled OptionMenu (dropdown) for currency selection."""
        var = tk.StringVar(value=currencies[0])
        menu = tk.OptionMenu(parent, var, *currencies)
        menu.config(bg=DARK_BTN, fg=CLR, font=("Consolas", 11, "bold"),
                    activebackground=CLR, activeforeground=BG,
                    relief="flat", bd=0, highlightthickness=1,
                    highlightbackground=CLR, cursor="hand2")
        menu["menu"].config(bg=DARK_BTN, fg=CLR,
                            font=("Consolas", 10), activebackground=CLR)
        menu.grid(row=0, column=col, sticky="ew", padx=4)
        return var

    from_var = styled_combo(row_frame, 0)
    from_var.set("INR 🇮🇳")
    tk.Label(row_frame, text="→", bg=BG, fg=CLR,
             font=("Consolas", 18, "bold")).grid(row=0, column=1, padx=6)
    to_var = styled_combo(row_frame, 2)
    to_var.set("USD 🇺🇸")

    result_var = tk.StringVar(value="")
    rate_var   = tk.StringVar(value="")

    tk.Label(frame, textvariable=result_var, bg=BG, fg=CLR,
             font=("Consolas", 22, "bold"), anchor="center").pack(pady=(18, 2))
    tk.Label(frame, textvariable=rate_var, bg=BG, fg=MUTED,
             font=("Consolas", 10), anchor="center").pack()

    def convert():
        """
        Conversion formula:
            USD_value = amount / from_rate
            result    = USD_value * to_rate
        """
        try:
            amount    = float(amt_entry.get())
            from_rate = RATES[from_var.get()]
            to_rate   = RATES[to_var.get()]
            usd_val   = amount / from_rate          # Normalize to USD first
            converted = usd_val * to_rate           # Then scale to target currency
            result_var.set(f"{amount:,.2f}  =  {converted:,.4f}")
            rate_var.set(f"1 {from_var.get().split()[0]} = "
                         f"{to_rate/from_rate:.6f} {to_var.get().split()[0]}"
                         f"  |  Rates: offline/approx")
        except:
            result_var.set("Invalid input")

    def swap():
        """Swaps From and To currencies."""
        a, b = from_var.get(), to_var.get()
        from_var.set(b); to_var.set(a)
        convert()

    btn_row = tk.Frame(frame, bg=BG)
    btn_row.pack(pady=14)
    tk.Button(btn_row, text="  Convert  ", command=convert,
              bg=DARK_BTN, fg=CLR, font=("Consolas", 12, "bold"),
              relief="flat", cursor="hand2", pady=8,
              highlightthickness=1, highlightbackground=CLR).pack(side="left", padx=6)
    tk.Button(btn_row, text="  ⇄ Swap  ", command=swap,
              bg=DARK_BTN, fg=NEON_ORANGE, font=("Consolas", 12, "bold"),
              relief="flat", cursor="hand2", pady=8,
              highlightthickness=1, highlightbackground=NEON_ORANGE).pack(side="left", padx=6)

    tk.Label(frame, text="⚠  Offline rates — approximate only",
             bg=BG, fg=MUTED, font=("Consolas", 9)).pack(pady=(10, 0))
    convert()


# ══════════════════════════════════════════════════════
#  TAB 5 — TEMPERATURE CONVERTER
#  Formulas:
#    °C to °F : (C × 9/5) + 32
#    °C to K  : C + 273.15
#    °C to °R : (C + 273.15) × 9/5
#    All others convert to °C first, then to target.
# ══════════════════════════════════════════════════════
def build_temperature(frame):
    CLR = TAB_COLORS["Temperature"]

    # All conversions go through Celsius as the common pivot
    TO_C = {
        "Celsius (°C)":    lambda v: v,
        "Fahrenheit (°F)": lambda v: (v - 32) * 5/9,
        "Kelvin (K)":      lambda v: v - 273.15,
        "Rankine (°R)":    lambda v: (v - 491.67) * 5/9,
    }
    FROM_C = {
        "Celsius (°C)":    lambda c: c,
        "Fahrenheit (°F)": lambda c: (c * 9/5) + 32,
        "Kelvin (K)":      lambda c: c + 273.15,
        "Rankine (°R)":    lambda c: (c + 273.15) * 9/5,
    }
    units = list(TO_C.keys())

    section_label(frame, "Enter temperature:", CLR)
    amt_entry = tk.Entry(frame, bg=DISPLAY, fg=CLR,
                         font=("Consolas", 16, "bold"),
                         insertbackground=CLR, relief="flat", bd=6,
                         highlightthickness=1, highlightbackground=CLR)
    amt_entry.pack(fill="x", padx=14, pady=(0, 10))
    amt_entry.insert(0, "100")

    rf = tk.Frame(frame, bg=BG)
    rf.pack(fill="x", padx=14)
    rf.columnconfigure(0, weight=1); rf.columnconfigure(2, weight=1)

    def styled_combo(parent, col, default):
        var = tk.StringVar(value=default)
        m = tk.OptionMenu(parent, var, *units)
        m.config(bg=DARK_BTN, fg=CLR, font=("Consolas", 10, "bold"),
                 activebackground=CLR, activeforeground=BG,
                 relief="flat", bd=0, highlightthickness=1,
                 highlightbackground=CLR, cursor="hand2")
        m["menu"].config(bg=DARK_BTN, fg=CLR,
                         font=("Consolas", 10), activebackground=CLR)
        m.grid(row=0, column=col, sticky="ew", padx=4)
        return var

    from_var = styled_combo(rf, 0, "Celsius (°C)")
    tk.Label(rf, text="→", bg=BG, fg=CLR,
             font=("Consolas", 18, "bold")).grid(row=0, column=1, padx=6)
    to_var = styled_combo(rf, 2, "Fahrenheit (°F)")

    result_var  = tk.StringVar(value="")
    formula_var = tk.StringVar(value="")
    tk.Label(frame, textvariable=result_var, bg=BG, fg=CLR,
             font=("Consolas", 22, "bold"), anchor="center").pack(pady=(18, 2))
    tk.Label(frame, textvariable=formula_var, bg=BG, fg=MUTED,
             font=("Consolas", 10), anchor="center", wraplength=400).pack()

    # Show all units at once
    all_frame = tk.Frame(frame, bg=PANEL,
                         highlightthickness=1, highlightbackground=CLR)
    all_frame.pack(fill="x", padx=14, pady=12)
    all_frame.columnconfigure(1, weight=1)
    all_vars = {}
    for i, u in enumerate(units):
        tk.Label(all_frame, text=u, bg=PANEL, fg=MUTED,
                 font=("Consolas", 11), anchor="w").grid(row=i, column=0, sticky="w", padx=14, pady=3)
        v = tk.StringVar(value="—")
        tk.Label(all_frame, textvariable=v, bg=PANEL, fg=CLR,
                 font=("Consolas", 12, "bold"), anchor="e").grid(row=i, column=1, sticky="e", padx=14, pady=3)
        all_vars[u] = v

    def convert():
        try:
            val   = float(amt_entry.get())
            fr    = from_var.get()
            to    = to_var.get()
            c_val = TO_C[fr](val)           # Convert input to Celsius first
            res   = FROM_C[to](c_val)       # Then convert Celsius to target
            result_var.set(f"{val} {fr.split('(')[1][:-1]}  =  {round(res, 4)} {to.split('(')[1][:-1]}")
            formula_var.set(f"via Celsius: {round(c_val, 4)} °C")
            for u in units:
                all_vars[u].set(str(round(FROM_C[u](c_val), 4)))
        except:
            result_var.set("Invalid input")

    tk.Button(frame, text="  Convert  ", command=convert,
              bg=DARK_BTN, fg=CLR, font=("Consolas", 12, "bold"),
              relief="flat", cursor="hand2", pady=8,
              highlightthickness=1, highlightbackground=CLR).pack(pady=10)
    convert()


# ══════════════════════════════════════════════════════
#  TAB 6 — PERCENTAGE CALCULATOR
#  Formulas:
#    % of value     : (percent / 100) * value
#    % increase     : ((new - old) / |old|) * 100
#    % decrease     : same formula (negative = decrease)
#    value from %   : (percent / 100) * total
#    add/remove %   : value ± (value * percent / 100)
# ══════════════════════════════════════════════════════
def build_percentage(frame):
    CLR = TAB_COLORS["Percentage"]

    def make_section(parent, title, fields, calc_fn, button_text="Calculate"):
        """
        Helper that builds a labeled input section with entry fields and result.
        fields   : list of (label, default_value)
        calc_fn  : function that takes list of entry widgets and returns result string
        """
        lf = tk.LabelFrame(parent, text=f"  {title}  ",
                           bg=PANEL, fg=CLR,
                           font=("Consolas", 10, "bold"),
                           bd=1, relief="solid",
                           highlightthickness=1, highlightbackground=CLR)
        lf.pack(fill="x", padx=14, pady=6)

        entries = []
        for label, default in fields:
            row = tk.Frame(lf, bg=PANEL)
            row.pack(fill="x", padx=10, pady=3)
            tk.Label(row, text=label, bg=PANEL, fg=MUTED,
                     font=("Consolas", 10), width=22, anchor="w").pack(side="left")
            e = tk.Entry(row, bg=DISPLAY, fg=CLR,
                         font=("Consolas", 11, "bold"), width=12,
                         insertbackground=CLR, relief="flat", bd=4,
                         highlightthickness=1, highlightbackground=CLR)
            e.pack(side="right")
            e.insert(0, default)
            entries.append(e)

        res_var = tk.StringVar(value="—")
        tk.Label(lf, textvariable=res_var, bg=PANEL, fg=CLR,
                 font=("Consolas", 13, "bold"), anchor="e").pack(fill="x", padx=10, pady=(2, 4))

        def on_calc():
            try:
                res_var.set(calc_fn(entries))
            except:
                res_var.set("Invalid input")

        tk.Button(lf, text=button_text, command=on_calc,
                  bg=DARK_BTN, fg=CLR, font=("Consolas", 10, "bold"),
                  relief="flat", cursor="hand2",
                  highlightthickness=1, highlightbackground=CLR).pack(pady=(0, 8))
        return entries

    canvas = tk.Canvas(frame, bg=BG, highlightthickness=0)
    scrollbar = tk.Scrollbar(frame, orient="vertical", command=canvas.yview)
    scroll_frame = tk.Frame(canvas, bg=BG)
    scroll_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
    canvas.create_window((0, 0), window=scroll_frame, anchor="nw")
    canvas.configure(yscrollcommand=scrollbar.set)
    canvas.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")

    # Section 1: What is X% of Y?
    make_section(scroll_frame, "What is X% of Y?",
                 [("Percentage (X):", "15"), ("Value (Y):", "200")],
                 lambda es: f"Result = {(float(es[0].get())/100) * float(es[1].get()):.4f}")

    # Section 2: X is what % of Y?
    make_section(scroll_frame, "X is what % of Y?",
                 [("X:", "30"), ("Y:", "200")],
                 lambda es: f"Result = {(float(es[0].get()) / float(es[1].get())) * 100:.4f} %")

    # Section 3: % change from old to new
    make_section(scroll_frame, "% Change (old → new)",
                 [("Old value:", "80"), ("New value:", "100")],
                 lambda es: f"Change = {((float(es[1].get()) - float(es[0].get())) / abs(float(es[0].get()))) * 100:.4f} %")

    # Section 4: Add % to value
    make_section(scroll_frame, "Add % to value",
                 [("Value:", "500"), ("Add %:", "18")],
                 lambda es: f"Result = {float(es[0].get()) * (1 + float(es[1].get())/100):.4f}")

    # Section 5: Remove % from value
    make_section(scroll_frame, "Remove % from value",
                 [("Value:", "500"), ("Remove %:", "18")],
                 lambda es: f"Result = {float(es[0].get()) * (1 - float(es[1].get())/100):.4f}")

    # Section 6: Original value before % increase
    make_section(scroll_frame, "Original before % increase",
                 [("Final value:", "590"), ("Increase %:", "18")],
                 lambda es: f"Original = {float(es[0].get()) / (1 + float(es[1].get())/100):.4f}")


# ══════════════════════════════════════════════════════
#  MAIN WINDOW
#  tk.Tk()        — creates root window
#  ttk.Notebook   — tabbed interface widget
#  mainloop()     — starts GUI event loop
# ══════════════════════════════════════════════════════
def main():
    root = tk.Tk()
    root.title("⚡ Advanced Multi-Calculator")
    root.geometry("500x700")
    root.configure(bg=BG)
    root.resizable(True, True)

    # Style the tab bar
    style = ttk.Style()
    style.theme_use("default")
    style.configure("TNotebook",     background=BG, borderwidth=0, tabmargins=0)
    style.configure("TNotebook.Tab", background=DARK_BTN, foreground=MUTED,
                                     font=("Consolas", 9, "bold"), padding=[8, 5])
    style.map("TNotebook.Tab",
              background=[("selected", NEON_PURPLE)],
              foreground=[("selected", TEXT)])

    notebook = ttk.Notebook(root)
    notebook.pack(fill="both", expand=True, padx=6, pady=6)

    tabs = [
        ("Standard",    build_standard),
        ("Scientific",  build_scientific),
        ("Statistics",  build_statistics),
        ("Currency",    build_currency),
        ("Temperature", build_temperature),
        ("Percentage",  build_percentage),
    ]

    for name, builder in tabs:
        tab_frame = tk.Frame(notebook, bg=BG)
        notebook.add(tab_frame, text=f" {name} ")
        builder(tab_frame)

    root.mainloop()     # Starts the GUI event loop — keeps window open


if __name__ == "__main__":
    main()
