from pathlib import Path
import tkinter as tk
from tkinter import messagebox
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

DATA_PATH = Path(r"veri\Garbage classification\Garbage classification")
CLASSES = ["cardboard", "glass", "metal", "paper", "plastic", "trash"]
EXTENSIONS = {".jpg", ".jpeg", ".png"}
RULES = {
    "cardboard": "Recycling (Paper/Cardboard)",
    "glass": "Recycling (Glass)",
    "metal": "Recycling (Metal)",
    "paper": "Recycling (Paper/Cardboard)",
    "plastic": "Recycling (Plastic)",
    "trash": "General waste (Non-recyclable)",
}

BIN_SUGGESTIONS = {
    "cardboard": ("Blue Recycling Bin", "#1e88e5", "#e3f2fd"),
    "glass": ("Green / Teal Glass Bin", "#00897b", "#e0f2f1"),
    "metal": ("Grey / Metal Recycling Bin", "#546e7a", "#eceff1"),
    "paper": ("Blue Recycling Bin", "#1976d2", "#e3f2fd"),
    "plastic": ("Yellow / Orange Recycling Bin", "#ef6c00", "#fff3e0"),
    "trash": ("Black / Grey General Waste Bin", "#c62828", "#ffebee"),
}

CATEGORY_COLORS = {
    "cardboard": "#8d6e63",
    "glass": "#00acc1",
    "metal": "#78909c",
    "paper": "#1e88e5",
    "plastic": "#fb8c00",
    "trash": "#e53935",
}


def count_data():
    counts = {}
    for waste_class in CLASSES:
        folder = DATA_PATH / waste_class
        count = 0
        if folder.exists():
            for file in folder.iterdir():
                if file.is_file() and file.suffix.lower() in EXTENSIONS:
                    count += 1
        counts[waste_class] = count
    return counts


counts = count_data()
total_count = sum(counts.values())
recyclable_count = total_count - counts["trash"]
recycling_potential = (recyclable_count / total_count) * 100 if total_count > 0 else 0.0


def calc_percentage(count):
    return (count / total_count) * 100 if total_count > 0 else 0.0


def show_rule():
    selected = selection.get()
    count = counts[selected]
    percentage = calc_percentage(count)
    suggestion_text, accent_color, bg_color = BIN_SUGGESTIONS[selected]

    rule_card.config(bg=bg_color, highlightbackground=accent_color, highlightthickness=1)
    for widget in rule_card.winfo_children():
        widget.config(bg=bg_color)

    selected_lbl.config(text=f"Selected: {selected}", fg=accent_color)
    count_lbl.config(text=f"Image Count: {count} ({percentage:.1f}%)", fg="#1f2937")
    rule_lbl.config(text=f"Rule: {RULES[selected]}", fg="#1f2937")
    suggestion_lbl.config(text=f"Suggestion: {suggestion_text}", fg=accent_color)


def generate_charts():
    plt.figure(figsize=(8, 5))
    plt.bar(
        counts.keys(),
        counts.values(),
        color=[CATEGORY_COLORS[c] for c in CLASSES],
    )
    plt.title("Zero Waste - Image Count by Class")
    plt.xlabel("Waste Type")
    plt.ylabel("Image Count")
    plt.tight_layout()
    plt.savefig("grafik1.png")
    plt.close()

    plt.figure(figsize=(7, 7))
    plt.pie(
        counts.values(),
        labels=counts.keys(),
        autopct="%1.1f%%",
        startangle=90,
        colors=[CATEGORY_COLORS[c] for c in CLASSES],
    )
    plt.title("Zero Waste - Percentage Distribution by Waste Type")
    plt.tight_layout()
    plt.savefig("grafik2.png")
    plt.close()

    draw_embedded_charts()
    messagebox.showinfo("Done", "grafik1.png and grafik2.png have been created.")


embedded_fig = None
embedded_canvas = None


def draw_embedded_charts():
    global embedded_fig, embedded_canvas

    if embedded_fig is not None:
        plt.close(embedded_fig)

    embedded_fig, (ax_pie, ax_bar) = plt.subplots(1, 2, figsize=(7.6, 3.2), dpi=100)
    embedded_fig.patch.set_facecolor("#ffffff")

    if total_count > 0:
        ax_pie.pie(
            list(counts.values()),
            labels=list(counts.keys()),
            autopct="%1.1f%%",
            startangle=140,
            colors=[CATEGORY_COLORS[c] for c in CLASSES],
            textprops={"fontsize": 8, "color": "#1f2937"},
            pctdistance=0.62,
        )
    ax_pie.set_title(
        "Waste Type Distribution (%)",
        fontsize=9,
        fontweight="bold",
        color="#1f2937",
        pad=6,
    )

    groups = ["Recyclable", "General Waste"]
    values = [recyclable_count, counts["trash"]]
    colors = ["#2e7d32", "#e53935"]

    bars = ax_bar.bar(groups, values, color=colors, width=0.52)
    ax_bar.set_title(
        "Recycling Potential",
        fontsize=9,
        fontweight="bold",
        color="#1f2937",
        pad=6,
    )
    ax_bar.tick_params(axis="x", labelsize=8, colors="#1f2937")
    ax_bar.tick_params(axis="y", labelsize=8, colors="#4b5563")
    ax_bar.spines["top"].set_visible(False)
    ax_bar.spines["right"].set_visible(False)
    ax_bar.set_ylim(0, max(values + [1]) * 1.18)

    for bar, val in zip(bars, values):
        ax_bar.text(
            bar.get_x() + bar.get_width() / 2,
            val + max(values + [1]) * 0.03,
            f"{val}",
            ha="center",
            va="bottom",
            fontsize=8,
            fontweight="bold",
            color="#1f2937",
        )

    embedded_fig.tight_layout(pad=1.1)

    if embedded_canvas is None:
        embedded_canvas = FigureCanvasTkAgg(embedded_fig, master=bottom_right_box)
        embedded_canvas.get_tk_widget().pack(fill="both", expand=True, padx=8, pady=(0, 8))
    else:
        embedded_canvas.figure = embedded_fig
    embedded_canvas.draw()


root = tk.Tk()
root.title("COP31 Sıfır Atık Sınıflandırma Paneli")
root.geometry("1280x780")
root.minsize(1100, 680)
root.configure(bg="#f1f5f9")

top_banner = tk.Frame(root, bg="#16a34a", padx=18, pady=10)
top_banner.pack(fill="x")

banner_left = tk.Frame(top_banner, bg="#16a34a")
banner_left.pack(side="left", fill="x", expand=True)

tk.Label(
    banner_left,
    text="♻  Sıfır Atık Atık Sınıflandırma Paneli",
    font=("Segoe UI", 16, "bold"),
    fg="#ffffff",
    bg="#16a34a",
    anchor="w",
).pack(fill="x")

tk.Label(
    banner_left,
    text="COP31 Sıfır Atık Projesi | Veri Seti Analizi ve Sınıflandırma Kuralları",
    font=("Segoe UI", 9),
    fg="#dcfce7",
    bg="#16a34a",
    anchor="w",
).pack(fill="x", pady=(2, 0))

badge = tk.Label(
    top_banner,
    text=f"Veri Seti: {total_count} Fotoğraf",
    font=("Segoe UI", 9, "bold"),
    fg="#ffffff",
    bg="#22c55e",
    padx=12,
    pady=5,
)
badge.pack(side="right")

main_content = tk.Frame(root, bg="#f1f5f9", padx=14, pady=12)
main_content.pack(fill="both", expand=True)

summary_row = tk.Frame(main_content, bg="#f1f5f9")
summary_row.pack(fill="x", pady=(0, 10))

summary_cards = [
    ("Toplam Atık", f"{total_count}", "#2563eb", "▦"),
    ("Geri Dönüştürülebilir", f"{recyclable_count}", "#16a34a", "♻"),
    ("Genel Atık (Trash)", f"{counts['trash']}", "#dc2626", "🗑"),
    ("Geri Dönüşüm Potansiyeli", f"%{recycling_potential:.1f}", "#047857", "◎"),
]

for idx, (card_title, value_text, color, icon) in enumerate(summary_cards):
    summary_row.columnconfigure(idx, weight=1, uniform="summary")
    card = tk.Frame(summary_row, bg=color, padx=14, pady=10)
    card.grid(
        row=0,
        column=idx,
        sticky="nsew",
        padx=(0 if idx == 0 else 6, 6 if idx < 3 else 0),
    )

    top_row = tk.Frame(card, bg=color)
    top_row.pack(fill="x")
    tk.Label(
        top_row,
        text=icon,
        font=("Segoe UI", 16, "bold"),
        fg="#ffffff",
        bg=color,
    ).pack(side="left", padx=(0, 10))

    text_block = tk.Frame(top_row, bg=color)
    text_block.pack(side="left", fill="x", expand=True)
    tk.Label(
        text_block,
        text=value_text,
        font=("Segoe UI", 17, "bold"),
        fg="#ffffff",
        bg=color,
        anchor="w",
    ).pack(fill="x")
    tk.Label(
        text_block,
        text=card_title,
        font=("Segoe UI", 8, "bold"),
        fg="#f8fafc",
        bg=color,
        anchor="w",
    ).pack(fill="x")

category_row = tk.Frame(main_content, bg="#f1f5f9")
category_row.pack(fill="x", pady=(0, 12))

for idx, waste_class in enumerate(CLASSES):
    category_row.columnconfigure(idx, weight=1, uniform="cat")
    count = counts[waste_class]
    percentage = calc_percentage(count)
    color = CATEGORY_COLORS[waste_class]

    cat_card = tk.Frame(category_row, bg=color, padx=12, pady=10)
    cat_card.grid(
        row=0,
        column=idx,
        sticky="nsew",
        padx=(0 if idx == 0 else 6, 6 if idx < 5 else 0),
    )

    tk.Label(
        cat_card,
        text=waste_class,
        font=("Segoe UI", 9, "bold"),
        fg="#ffffff",
        bg=color,
        anchor="w",
    ).pack(fill="x")
    tk.Label(
        cat_card,
        text=f"{count} Fotoğraf",
        font=("Segoe UI", 12, "bold"),
        fg="#ffffff",
        bg=color,
        anchor="w",
    ).pack(fill="x", pady=(3, 1))
    tk.Label(
        cat_card,
        text=f"%{percentage:.1f}",
        font=("Segoe UI", 9),
        fg="#f8fafc",
        bg=color,
        anchor="w",
    ).pack(fill="x")

bottom_section = tk.Frame(main_content, bg="#f1f5f9")
bottom_section.pack(fill="both", expand=True)
bottom_section.columnconfigure(0, weight=42, uniform="bottom")
bottom_section.columnconfigure(1, weight=58, uniform="bottom")
bottom_section.rowconfigure(0, weight=1)

bottom_left_box = tk.Frame(
    bottom_section,
    bg="#ffffff",
    padx=14,
    pady=12,
    highlightbackground="#e2e8f0",
    highlightthickness=1,
)
bottom_left_box.grid(row=0, column=0, sticky="nsew", padx=(0, 6))

tk.Label(
    bottom_left_box,
    text="Sınıflandırılacak Atık Türü Seçin:",
    font=("Segoe UI", 9, "bold"),
    fg="#1e293b",
    bg="#ffffff",
    anchor="w",
).pack(fill="x", pady=(0, 6))

selection = tk.StringVar(value=CLASSES[0])
dropdown_frame = tk.Frame(
    bottom_left_box,
    bg="#f8fafc",
    highlightbackground="#cbd5e1",
    highlightthickness=1,
)
dropdown_frame.pack(fill="x", pady=(0, 10))

dropdown_menu = tk.OptionMenu(dropdown_frame, selection, *CLASSES)
dropdown_menu.config(
    font=("Segoe UI", 9),
    bg="#f8fafc",
    fg="#0f172a",
    activebackground="#e2e8f0",
    activeforeground="#0f172a",
    relief="flat",
    highlightthickness=0,
    anchor="w",
)
dropdown_menu["menu"].config(font=("Segoe UI", 9), bg="#ffffff", fg="#0f172a")
dropdown_menu.pack(fill="x", padx=4, pady=2)

button_row = tk.Frame(bottom_left_box, bg="#ffffff")
button_row.pack(fill="x", pady=(0, 12))
button_row.columnconfigure(0, weight=1)
button_row.columnconfigure(1, weight=1)

rule_btn = tk.Button(
    button_row,
    text="♻ Hangi Kutu Gider?",
    command=show_rule,
    font=("Segoe UI", 9, "bold"),
    fg="#ffffff",
    bg="#16a34a",
    activebackground="#15803d",
    activeforeground="#ffffff",
    relief="flat",
    cursor="hand2",
    pady=7,
)
rule_btn.grid(row=0, column=0, sticky="ew", padx=(0, 4))

chart_btn = tk.Button(
    button_row,
    text="📊 Grafikleri Oluştur (2 Grafik)",
    command=generate_charts,
    font=("Segoe UI", 9, "bold"),
    fg="#ffffff",
    bg="#0d9488",
    activebackground="#0f766e",
    activeforeground="#ffffff",
    relief="flat",
    cursor="hand2",
    pady=7,
)
chart_btn.grid(row=0, column=1, sticky="ew", padx=(4, 0))

rule_card = tk.Frame(
    bottom_left_box,
    bg="#e3f2fd",
    padx=12,
    pady=10,
    highlightbackground="#1e88e5",
    highlightthickness=1,
)
rule_card.pack(fill="both", expand=True)

selected_lbl = tk.Label(
    rule_card,
    text="",
    font=("Segoe UI", 10, "bold"),
    bg="#e3f2fd",
    anchor="w",
)
selected_lbl.pack(fill="x", pady=(0, 4))

count_lbl = tk.Label(
    rule_card,
    text="",
    font=("Segoe UI", 9),
    bg="#e3f2fd",
    anchor="w",
)
count_lbl.pack(fill="x", pady=(0, 2))

rule_lbl = tk.Label(
    rule_card,
    text="",
    font=("Segoe UI", 9),
    bg="#e3f2fd",
    anchor="w",
)
rule_lbl.pack(fill="x", pady=(0, 2))

suggestion_lbl = tk.Label(
    rule_card,
    text="",
    font=("Segoe UI", 9, "bold"),
    bg="#e3f2fd",
    anchor="w",
)
suggestion_lbl.pack(fill="x", pady=(2, 0))

show_rule()

bottom_right_box = tk.Frame(
    bottom_section,
    bg="#ffffff",
    padx=6,
    pady=8,
    highlightbackground="#e2e8f0",
    highlightthickness=1,
)
bottom_right_box.grid(row=0, column=1, sticky="nsew", padx=(6, 0))

tk.Label(
    bottom_right_box,
    text="Embedded Grafikler",
    font=("Segoe UI", 9, "bold"),
    fg="#1e293b",
    bg="#ffffff",
    anchor="w",
).pack(fill="x", padx=8, pady=(0, 2))

draw_embedded_charts()

root.mainloop()