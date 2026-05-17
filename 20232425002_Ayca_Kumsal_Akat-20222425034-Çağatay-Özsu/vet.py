from tkinter import *
from tkinter import messagebox, ttk
import mysql.connector


# Veritabanı bağlantısı
def db_baglan():
    try:

        return mysql.connector.connect(
            host="localhost", user="root", port=8889,password="root", database="veteriner_otomasyon"
        )
    except:
        messagebox.showerror("Hata", "Veritabanı bağlantısı kurulamadı! ")
        return None


class VeterinerSistemi:
    def __init__(self, pencere):
        self.pencere = pencere
        self.pencere.title("Vet-Takip Otomasyon Sistemi")
        self.pencere.geometry("1200x800")
        self.pencere.configure(bg="#f8f9fa")
        self.user_id = None
        self.user_rol = ""
        self.vet_id = None
        self.giris_ekrani()

    def temizle(self):
        for widget in self.pencere.winfo_children(): widget.destroy()

    def giris_ekrani(self):  # [
        self.temizle()
        frame = Frame(self.pencere, bg="white", padx=40, pady=40, bd=1, relief=SOLID)
        frame.place(relx=0.5, rely=0.5, anchor=CENTER)

        Label(frame, text="MİYHAV 'A HOŞGELDİNİZ", font=("Arial", 16, "bold"), bg="white").grid(row=0, column=0,
                                                                                                  columnspan=2, pady=10)


        Label(frame, text="Kullanıcı Adı:", bg="white").grid(row=2, column=0, sticky="e", pady=5)
        self.ent_user = Entry(frame, width=25)
        self.ent_user.grid(row=2, column=1, pady=5, padx=10)

        Label(frame, text="Şifre:", bg="white").grid(row=3, column=0, sticky="e", pady=5)
        self.ent_pass = Entry(frame, width=25, show="*")
        self.ent_pass.grid(row=3, column=1, pady=5, padx=10)

        Button(frame, text="Giriş", bg="#27ae60", fg="white", width=10, command=self.login).grid(row=4, column=1,
                                                                                                 sticky="w", pady=15)
        Button(frame, text="Kayıt Ol", bg="#2980b9", fg="white", width=10, command=self.kayit_penceresi).grid(row=4,
                                                                                                              column=1,
                                                                                                              sticky="e",
                                                                                                              pady=15)

    def login(self):  # []
        db = db_baglan()
        if db:
            cursor = db.cursor(dictionary=True)
            cursor.execute("SELECT * FROM kullanicilar WHERE kullanici_adi=%s AND sifre=%s",
                           (self.ent_user.get(), self.ent_pass.get()))
            res = cursor.fetchone()
            if res:
                self.user_id = res['id']
                self.user_rol = res['rol']
                # Veteriner ise ID eşleşmesi yap
                if self.user_rol == "admin":
                    cursor.execute("SELECT id FROM veterinerler WHERE ad_soyad = %s", (res['kullanici_adi'],))
                    vet_res = cursor.fetchone()
                    if vet_res:
                        self.vet_id = vet_res['id']
                    else:
                        messagebox.showwarning("Uyarı", "Veteriner profiliniz bulunamadı!")
                self.ana_panel()
            else:
                messagebox.showerror("Hata", "Kullanıcı adı veya şifre yanlış! ")
            db.close()

    def kayit_penceresi(self):  #
        kp = Toplevel(self.pencere);
        kp.title("Yeni Kayıt");
        kp.geometry("300x250")
        Label(kp, text="Kullanıcı Adı:").grid(row=0, column=0, pady=10, padx=10)
        u_en = Entry(kp);
        u_en.grid(row=0, column=1)
        Label(kp, text="Şifre:").grid(row=1, column=0, pady=10, padx=10)
        p_en = Entry(kp, show="*");
        p_en.grid(row=1, column=1)

        def s_kaydet():
            db = db_baglan();
            cursor = db.cursor()
            try:
                cursor.execute("INSERT INTO kullanicilar (kullanici_adi, sifre, rol) VALUES (%s, %s, 'kullanici')",
                               (u_en.get(), p_en.get()))
                db.commit();
                messagebox.showinfo("Başarılı", "Kayıt Başarılı! ]");
                kp.destroy()
            except:
                messagebox.showerror("Hata", "Bu kullanıcı adı zaten mevcut!")
            db.close()

        Button(kp, text="Kaydol", command=s_kaydet, bg="#27ae60", fg="white").grid(row=2, column=1, pady=10)

    def ana_panel(self):  #
        self.temizle()
        top = Frame(self.pencere, bg="#2c3e50", height=60);
        top.pack(side=TOP, fill=X)
        Label(top, text=f"Panel: {self.user_rol.upper()}", fg="white", bg="#2c3e50", font=("Arial", 11)).pack(side=LEFT,
                                                                                                              padx=20,
                                                                                                              pady=15)
        Button(top, text="Güvenli Çıkış", bg="#e74c3c", fg="white", command=self.giris_ekrani).pack(side=RIGHT, padx=20)

        self.main = Frame(self.pencere, bg="#f8f9fa", padx=20, pady=20)
        self.main.pack(fill=BOTH, expand=True)
        if self.user_rol == "admin":
            self.admin_panel()
        else:
            self.sahip_panel()

    def sahip_panel(self):  # [
        db = db_baglan();
        cursor = db.cursor(dictionary=True)
        cursor.execute(
            "SELECT h.*, v.ad_soyad as vet_ad FROM hayvanlar h LEFT JOIN veterinerler v ON h.veteriner_id = v.id WHERE h.kullanici_id=%s",
            (self.user_id,))
        hayvan = cursor.fetchone()
        db.close()

        if not hayvan:
            self.hayvan_kayit_formu()
        else:
            self.h_id = hayvan['id']
            f = LabelFrame(self.main, text="Evcil Hayvan Bilgileri ", padx=20, pady=20, bg="white")
            f.grid(row=0, column=0, sticky="nsew")

            detaylar = [("Hayvan Adı:", hayvan['hayvan_adi']), ("Tür/Cins:", hayvan['tur_cins']),
                        ("Atanan Veteriner:", hayvan['vet_ad']), ("Aşı Durumu:", hayvan['asi_takvimi'])]

            for i, (l, v) in enumerate(detaylar):
                Label(f, text=l, font=("Arial", 9, "bold"), bg="white").grid(row=i, column=0, sticky="w", pady=2)
                Label(f, text=v, bg="white", wraplength=400).grid(row=i, column=1, sticky="w", padx=10)

            Button(self.main, text="Yeni Randevu Al ", bg="#2ecc71", fg="white", command=self.randevu_penceresi).grid(
                row=1, column=0, pady=20, sticky="w")

            # Randevu Listesi
            self.r_tree = ttk.Treeview(self.main, columns=("t", "d"), show="headings", height=5)
            self.r_tree.heading("t", text="Tarih/Saat");
            self.r_tree.heading("d", text="Durum")
            self.r_tree.grid(row=2, column=0, sticky="ew")

            db = db_baglan();
            cur = db.cursor();
            cur.execute("SELECT tarih_saat, durum FROM randevular WHERE hayvan_id=%s", (self.h_id,))
            for r in cur.fetchall(): self.r_tree.insert("", END, values=r)
            db.close()

    def hayvan_kayit_formu(self):  #
        Label(self.main, text="Devam etmek için hayvanınızı kaydedin ", font=("Arial", 11, "bold")).grid(
            row=0, column=0, pady=20)
        fields = ["Hayvan Adı:", "Tür/Cins:", "Geçmiş Hastalıklar:"]
        self.ents = []
        for i, text in enumerate(fields):
            Label(self.main, text=text).grid(row=i + 1, column=0, sticky="e", pady=5)
            e = Entry(self.main, width=30);
            e.grid(row=i + 1, column=1, pady=5, padx=10);
            self.ents.append(e)

        Label(self.main, text="Veteriner Seçin:").grid(row=4, column=0, sticky="e")
        db = db_baglan();
        cur = db.cursor();
        cur.execute("SELECT id, ad_soyad FROM veterinerler");
        vets = cur.fetchall();
        db.close()
        self.v_box = ttk.Combobox(self.main, values=[f"{v[0]}-{v[1]}" for v in vets], state="readonly")
        self.v_box.grid(row=4, column=1, pady=5, padx=10)

        def kaydet():
            v_sel = self.v_box.get()
            if not v_sel: return messagebox.showwarning("Uyarı", "Lütfen veteriner seçin!")
            v_id = v_sel.split('-')[0]
            db = db_baglan();
            cur = db.cursor()
            cur.execute(
                "INSERT INTO hayvanlar (kullanici_id, hayvan_adi, tur_cins, gecmis_hastaliklar, veteriner_id) VALUES (%s,%s,%s,%s,%s)",
                (self.user_id, self.ents[0].get(), self.ents[1].get(), self.ents[2].get(), v_id))
            db.commit();
            db.close();
            self.ana_panel()

        Button(self.main, text="Kaydı Tamamla", bg="#27ae60", fg="white", command=kaydet).grid(row=5, column=1, pady=20)

    def randevu_penceresi(self):  #
        rp = Toplevel(self.pencere);
        rp.title("Randevu Talebi");
        rp.geometry("300x150")
        Label(rp, text="Tarih/Saat (Örn: 22.12 14:00):").pack(pady=10)
        ts_en = Entry(rp);
        ts_en.pack()

        def talep():
            db = db_baglan();
            cur = db.cursor()
            cur.execute("INSERT INTO randevular (hayvan_id, tarih_saat) VALUES (%s, %s)", (self.h_id, ts_en.get()))
            db.commit();
            db.close();
            rp.destroy();
            self.ana_panel()

        Button(rp, text="Talep Et", command=talep, bg="#2ecc71").pack(pady=10)

    def admin_panel(self):  #
        f_hastalar = LabelFrame(self.main, text="Sorumlu Olduğum Hastalar ", padx=10, pady=10)
        f_hastalar.grid(row=0, column=0, columnspan=2, sticky="nsew", pady=10)

        self.h_tree = ttk.Treeview(f_hastalar, columns=("id", "ad", "tur", "sahip", "hastalik"), show="headings",
                                   height=6)
        for c, t in zip(("id", "ad", "tur", "sahip", "hastalik"),
                        ("ID", "Hayvan Adı", "Tür/Cins", "Sahip", "Geçmiş Bilgi")):
            self.h_tree.heading(c, text=t);
            self.h_tree.column(c, width=120)
        self.h_tree.pack(fill=X)


        f_randevu = LabelFrame(self.main, text="Randevu Talepleri ", padx=10, pady=10)
        f_randevu.grid(row=1, column=0, sticky="nsew")

        self.r_tree_adm = ttk.Treeview(f_randevu, columns=("rid", "had", "zaman", "durum"), show="headings", height=6)
        for c, t in zip(("rid", "had", "zaman", "durum"), ("ID", "Hayvan", "Zaman", "Durum")):
            self.r_tree_adm.heading(c, text=t);
            self.r_tree_adm.column(c, width=100)
        self.r_tree_adm.pack()

        f_guncelle = LabelFrame(self.main, text="Hasta Kaydı Güncelle ", padx=10, pady=10)
        f_guncelle.grid(row=1, column=1, sticky="nsew", padx=10)
        Label(f_guncelle, text="Hayvan ID (Tablodan):").grid(row=0, column=0, sticky="e")
        self.hid_input = Entry(f_guncelle);
        self.hid_input.grid(row=0, column=1, pady=5)
        Label(f_guncelle, text="Aşı/Durum Notu:").grid(row=1, column=0, sticky="ne")
        self.asi_note = Text(f_guncelle, width=30, height=4);
        self.asi_note.grid(row=1, column=1)

        def verileri_yukle():  # Filtreleme
            for i in self.h_tree.get_children(): self.h_tree.delete(i)
            for i in self.r_tree_adm.get_children(): self.r_tree_adm.delete(i)

            db = db_baglan();
            cur = db.cursor()
            # Hastaları getir
            cur.execute(
                "SELECT h.id, h.hayvan_adi, h.tur_cins, k.kullanici_adi, h.gecmis_hastaliklar FROM hayvanlar h JOIN kullanicilar k ON h.kullanici_id = k.id WHERE h.veteriner_id = %s",
                (self.vet_id,))
            for row in cur.fetchall(): self.h_tree.insert("", END, values=row)

            # Randevuları getir
            cur.execute(
                "SELECT r.id, h.hayvan_adi, r.tarih_saat, r.durum FROM randevular r JOIN hayvanlar h ON r.hayvan_id = h.id WHERE h.veteriner_id = %s",
                (self.vet_id,))
            for row in cur.fetchall(): self.r_tree_adm.insert("", END, values=row)
            db.close()

        def r_islem(yeni_durum):
            sel = self.r_tree_adm.selection()
            if not sel: return
            rid = self.r_tree_adm.item(sel)['values'][0]
            db = db_baglan();
            cur = db.cursor()
            cur.execute("UPDATE randevular SET durum=%s WHERE id=%s", (yeni_durum, rid))
            db.commit();
            db.close();
            verileri_yukle()

        def asi_kaydet():
            hid = self.hid_input.get()
            note = self.asi_note.get("1.0", END)
            if not hid: return
            db = db_baglan();
            cur = db.cursor()
            cur.execute("UPDATE hayvanlar SET asi_takvimi=%s WHERE id=%s", (note, hid))
            db.commit();
            db.close();
            messagebox.showinfo("Bilgi", "Kayıt güncellendi! ");
            verileri_yukle()

        Button(f_randevu, text="Onayla", bg="#27ae60", fg="white", command=lambda: r_islem("Onaylandı")).pack(side=LEFT,
                                                                                                              pady=5,
                                                                                                              padx=5)
        Button(f_randevu, text="Reddet", bg="#e74c3c", fg="white", command=lambda: r_islem("Reddedildi")).pack(
            side=LEFT, pady=5)
        Button(f_guncelle, text="Aşı Takvimini Güncelle", bg="#3498db", fg="white", command=asi_kaydet).grid(row=2,
                                                                                                             column=1,
                                                                                                             pady=10)

        verileri_yukle()


if __name__ == "__main__":
    root = Tk();
    app = VeterinerSistemi(root);
    root.mainloop()