import tkinter as tk                       ## Modul 9 GUI – menggunakan tkinter untuk GUI
from tkinter import ttk, messagebox        ## Modul 9 GUI – widget ttk & messagebox
from datetime import datetime              ## Modul 2 – tipe data & import library

## -------------------- CLASS (OOP) --------------------
class CatatanKalori:                       
    def __init__(self, tipe_makanan, nama_makanan, kalori, porsi, total_kalori, waktu):
        self.tipe_makanan = tipe_makanan
        self.nama_makanan = nama_makanan
        self.kalori = kalori
        self.porsi = porsi
        self.total_kalori = total_kalori
        self.waktu = waktu

## -------------------- STACK & QUEUE --------------------
undo_stack = []
redo_stack = []
saran_queue = [
    "Perbanyak air putih.",
    "Kurangi gorengan hari ini.",
    "Jangan lupa makan buah.",
    "Coba jalan kaki 10 menit."
]

## -------------------- CLASS GUI --------------------
class KaloriApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Catatan Konsumsi Kalori Harian")
        self.root.geometry("650x780")
        self.root.configure(bg="#f4f4f4")

        self.daftar_catatan = []
        self.gender = tk.StringVar()

        frame = ttk.Frame(root, padding=20)
        frame.pack(fill="both", expand=True)

        ## -------------------- INPUT --------------------
        ttk.Label(frame, text="Pilih Gender:").grid(row=0, column=0, sticky="w", pady=5)
        self.combo_gender = ttk.Combobox(frame, values=["Laki-laki", "Perempuan"],
                                         state="readonly", width=37)
        self.combo_gender.grid(row=0, column=1, pady=5)

        ttk.Label(frame, text="Nama Makanan:").grid(row=1, column=0, sticky="w", pady=5)
        self.entry_nama = ttk.Entry(frame, width=40)
        self.entry_nama.grid(row=1, column=1, pady=5)

        ttk.Label(frame, text="Tipe Makanan:").grid(row=2, column=0, sticky="w", pady=5)
        self.combo_tipe = ttk.Combobox(frame,
                                       values=["Sarapan", "Makan Siang", "Makan Malam", "Cemilan"],
                                       state="readonly", width=37)
        self.combo_tipe.grid(row=2, column=1, pady=5)

        ttk.Label(frame, text="Kalori per Porsi:").grid(row=3, column=0, sticky="w", pady=5)
        self.combo_kalori = ttk.Combobox(frame,
                                         values=["100", "150", "200", "250", "300", "350", "400",
                                                 "450", "500", "600", "700", "800", "900", "1000"],
                                         state="readonly", width=37)
        self.combo_kalori.grid(row=3, column=1, pady=5)

        ttk.Label(frame, text="Jumlah Porsi:").grid(row=4, column=0, sticky="w", pady=5)
        self.entry_porsi = ttk.Entry(frame, width=40)
        self.entry_porsi.grid(row=4, column=1, pady=5)

        ttk.Button(frame, text="Tambah Catatan", command=self.tambah_catatan)\
            .grid(row=5, column=0, columnspan=2, pady=10)

        ttk.Button(frame, text="Undo (Stack)", command=self.undo)\
            .grid(row=6, column=0, columnspan=2, pady=5)

        ttk.Button(frame, text="Redo (Stack)", command=self.redo)\
            .grid(row=7, column=0, columnspan=2, pady=5)

        ttk.Button(frame, text="Hitung Total Hari Ini", command=self.hitung_total)\
            .grid(row=8, column=0, columnspan=2, pady=15)

        ## -------------------- TABLE OUTPUT (Treeview) --------------------
        ttk.Label(frame, text="Catatan Hari Ini (Tabel):").grid(row=9, column=0,
                                                                columnspan=2, pady=5)

        columns = ("waktu", "tipe", "nama", "kalori", "porsi", "total")
        self.table = ttk.Treeview(frame, columns=columns, show="headings", height=15)

        self.table.heading("waktu", text="Waktu")
        self.table.heading("tipe", text="Tipe")
        self.table.heading("nama", text="Nama")
        self.table.heading("kalori", text="Kalori")
        self.table.heading("porsi", text="Porsi")
        self.table.heading("total", text="Total Kalori")

        self.table.column("waktu", width=80)
        self.table.column("tipe", width=100)
        self.table.column("nama", width=120)
        self.table.column("kalori", width=60)
        self.table.column("porsi", width=50)
        self.table.column("total", width=90)

        self.table.grid(row=10, column=0, columnspan=2, pady=10)

        self.label_total = ttk.Label(frame, text="Total Kalori: 0",
                                     font=("Arial", 11, "bold"))
        self.label_total.grid(row=11, column=0, columnspan=2, pady=5)

        self.label_status = ttk.Label(frame, text="", font=("Arial", 11))
        self.label_status.grid(row=12, column=0, columnspan=2, pady=5)

        self.label_saran = ttk.Label(frame, text="", font=("Arial", 11))
        self.label_saran.grid(row=13, column=0, columnspan=2, pady=5)

    ## -------------------- METHOD TAMBAH --------------------
    def tambah_catatan(self):
        nama = self.entry_nama.get()
        tipe = self.combo_tipe.get()
        kalori = self.combo_kalori.get()
        porsi = self.entry_porsi.get()
        gender = self.combo_gender.get()

        if nama == "" or tipe == "" or kalori == "" or porsi == "" or gender == "":
            messagebox.showwarning("Peringatan", "Semua data harus diisi!")
            return

        if not porsi.isdigit():
            messagebox.showwarning("Peringatan", "Porsi harus angka!")
            return

        kalori = int(kalori)
        porsi = int(porsi)
        total_kalori = kalori * porsi
        waktu = datetime.now().strftime("%H:%M:%S")

        item = CatatanKalori(tipe, nama, kalori, porsi, total_kalori, waktu)

        self.daftar_catatan.append(item)
        undo_stack.append(item)
        redo_stack.clear()

        self.update_table()

        self.entry_nama.delete(0, tk.END)
        self.combo_tipe.set("")
        self.combo_kalori.set("")
        self.entry_porsi.delete(0, tk.END)

    ## -------------------- METHOD UNDO --------------------
    def undo(self):
        if len(undo_stack) == 0:
            messagebox.showinfo("Info", "Tidak ada data untuk di-undo.")
            return

        terakhir = undo_stack.pop()
        redo_stack.append(terakhir)
        self.daftar_catatan.remove(terakhir)
        self.update_table()

    ## -------------------- METHOD REDO --------------------
    def redo(self):
        if len(redo_stack) == 0:
            messagebox.showinfo("Info", "Tidak ada data untuk di-redo.")
            return

        item = redo_stack.pop()
        self.daftar_catatan.append(item)
        undo_stack.append(item)
        self.update_table()

    ## -------------------- METHOD HITUNG --------------------
    def hitung_total(self):
        total = sum(item.total_kalori for item in self.daftar_catatan)
        self.label_total.config(text=f"Total Kalori: {total}")

        gender = self.combo_gender.get()
        if gender == "":
            messagebox.showwarning("Peringatan", "Pilih gender dulu!")
            return

        batas = 2500 if gender == "Laki-laki" else 2000

        if total < batas - 200:
            status = "Kalori kurang"
        elif batas - 200 <= total <= batas + 200:
            status = "Kalori cukup"
        else:
            status = "Kalori berlebih"

        self.label_status.config(text=f"Status: {status}")

        if len(saran_queue) > 0:
            saran = saran_queue.pop(0)
        else:
            saran = "Makan yang benerlah intinya"

        self.label_saran.config(text=f"Saran: {saran}")

    ## -------------------- METHOD UPDATE TABLE --------------------
    def update_table(self):
        for row in self.table.get_children():
            self.table.delete(row)

        for item in self.daftar_catatan:
            self.table.insert("", tk.END, values=(
                item.waktu,
                item.tipe_makanan,
                item.nama_makanan,
                item.kalori,
                item.porsi,
                item.total_kalori
            ))

## -------------------- RUN --------------------
root = tk.Tk()
app = KaloriApp(root)
root.mainloop()
