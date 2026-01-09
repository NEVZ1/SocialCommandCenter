import tkinter as tk
from tkinter import ttk, messagebox
import re, math

def score_post(title, caption):
    text = f"{title} {caption}".lower()
    
    # Hook strength
    power_words = ["how", "why", "secret", "exposed", "don't", "never", "warning", "UFC", "manga", "anime", "AI", "music"]
    hook = sum(1 for w in power_words if w.lower() in text)
    hook_score = min(10, hook * 1.2)

    # SEO strength
    seo_keywords = re.findall(r"[a-z0-9]+", text)
    seo_score = min(10, math.log1p(len(set(seo_keywords))) * 1.5)

    # Shareability
    share = sum(1 for w in ["lol", "funny", "wtf", "bro", "legend", "goat", "drive", "komodo"] if w in text)
    share_score = min(10, share * 1.5)

    # Retention
    retention = sum(1 for w in ["?", "!", "…"] if w in caption)
    retention_score = min(10, retention * 2.0)

    total = 0.40 * hook_score + 0.25 * seo_score + 0.15 * share_score + 0.20 * retention_score
    return round(min(10, total), 2)

def run_score():
    s = score_post(title_var.get(), caption_var.get())
    score_label.config(text=f"Success Score: {s}/10")
    tweaks_btn.config(state="normal")

def show_tweaks():
    s = score_post(title_var.get(), caption_var.get())
    tips = []
    if s > 7: tips.append("Strong hook. Use for Reels/Shorts.")
    if "?" in caption_var.get(): tips.append("Good engagement. Keep the question early.")
    if len(caption_var.get()) < 80: tips.append("Caption is concise. Works well for TikTok.")
    if "drive" in caption_var.get().lower(): tips.append("Include motion blur or speed lines in visuals.")
    tips.append("Use niche keywords in the first 3 seconds of video or first line of caption.")
    messagebox.showinfo("Platform Optimization Tips", "\n".join(tips))

# === UI ===
app = tk.Tk()
app.title("Social Posting Command Center")
app.geometry("700x400")
app.configure(bg="#111")

title_var = tk.StringVar()
caption_var = tk.StringVar()

tk.Label(app, text="Media Title:", fg="white", bg="#111").pack(pady=4)
ttk.Entry(app, textvariable=title_var, width=60).pack()

tk.Label(app, text="Caption:", fg="white", bg="#111").pack(pady=4)
ttk.Entry(app, textvariable=caption_var, width=60).pack()

tk.Button(app, text="Score It", command=run_score, bg="#c9a227", fg="black").pack(pady=10)

score_label = tk.Label(app, text="Success Score: —/10", fg="#c9a227", bg="#111", font=("Arial", 14))
score_label.pack()

tweaks_btn = tk.Button(app, text="Show Platform Tweaks", command=show_tweaks, bg="#222", fg="white", state="disabled")
tweaks_btn.pack()

app.mainloop()
