import customtkinter as ctk
import requests
import webbrowser
import socket
import subprocess
import dns.resolver
from threading import Thread

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-blue")

RED   = "#cc0000"
GREEN = "#00cc44"
CYAN  = "#00cccc"
GREY  = "#888888"
DARK  = "#0d0d0d"
PANEL = "#111111"
ENTRY = "#1a1a1a"

WORDLIST = [
    "admin", "login", "dashboard", "panel", "cpanel", "wp-admin", "administrator",
    "user", "users", "account", "accounts", "profile", "settings", "config",
    "backup", "backups", "db", "database", "sql", "phpmyadmin", "mysql",
    "api", "api/v1", "api/v2", "swagger", "docs", "documentation",
    "upload", "uploads", "files", "file", "media", "images", "img",
    "static", "assets", "css", "js", "scripts",
    "test", "testing", "dev", "development", "staging", "demo",
    "old", "bak", "tmp", "temp", "cache",
    "robots.txt", "sitemap.xml", ".env", ".git", ".htaccess",
    "console", "shell", "cmd", "exec",
    "register", "signup", "signin", "logout", "auth",
    "wp-login.php", "wp-content", "wp-includes", "xmlrpc.php",
    "index.php", "index.html", "info.php", "phpinfo.php",
    "server-status", "server-info", ".well-known",
    "manage", "manager", "management", "portal", "control",
    "secret", "private", "internal", "hidden",
    "download", "downloads", "export", "import",
    "log", "logs", "error", "errors", "debug",
    "shop", "store", "cart", "checkout", "payment",
    "mail", "email", "smtp", "webmail",
    "ftp", "sftp", "ssh", "vpn",
]

class ShadowCheck(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("SHADOW-CHECK v2.1")
        self.geometry("800x700")
        self.configure(fg_color=DARK)
        self.resizable(False, False)
        self._dir_scan_running = False

        self.sites = [
            "https://github.com/{}", "https://t.me/{}", "https://vk.com/{}",
            "https://ok.ru/{}", "https://reddit.com/user/{}", "https://twitter.com/{}",
            "https://instagram.com/{}", "https://www.tiktok.com/@{}",
            "https://www.pinterest.com/{}", "https://www.facebook.com/{}",
            "https://linktr.ee/{}", "https://medium.com/@{}",
            "https://www.youtube.com/@{}", "https://www.twitch.tv/{}",
            "https://soundcloud.com/{}", "https://vimeo.com/{}",
            "https://leetcode.com/{}", "https://habr.com/ru/users/{}",
            "https://gitlab.com/{}", "https://bitbucket.org/{}",
            "https://replit.com/@{}", "https://codepen.io/{}",
            "https://dev.to/{}", "https://tryhackme.com/p/{}",
            "https://hackthebox.com/profile/{}", "https://www.hackerrank.com/{}",
            "https://www.behance.net/{}", "https://dribbble.com/{}",
            "https://steamcommunity.com/id/{}", "https://www.chess.com/member/{}",
            "https://lichess.org/@{}", "https://www.duolingo.com/profile/{}",
            "https://keybase.io/{}", "https://www.last.fm/user/{}", "https://ask.fm/{}",
        ]

        self._build_header()
        self._build_tabs()

    def _build_header(self):
        header = ctk.CTkFrame(self, fg_color=PANEL, corner_radius=0, height=90)
        header.pack(fill="x")
        header.pack_propagate(False)
        ctk.CTkLabel(header, text="▓ SHADOW-CHECK OSINT TOOL ▓",
                     font=("Courier", 20, "bold"), text_color=RED).pack(pady=(18, 2))
        ctk.CTkLabel(header, text="[ AngelHack  & Eternal  ]  —  v2.0",
                     font=("Courier", 11), text_color="#333399").pack()
        ctk.CTkFrame(self, fg_color=RED, height=2, corner_radius=0).pack(fill="x")

    def _build_tabs(self):
        self.tabview = ctk.CTkTabview(
            self, width=760, height=570, fg_color=PANEL,
            segmented_button_fg_color=DARK,
            segmented_button_selected_color=RED,
            segmented_button_selected_hover_color="#990000",
            segmented_button_unselected_color=DARK,
            segmented_button_unselected_hover_color="#1a1a1a",
            text_color="white", border_color=RED, border_width=1
        )
        self.tabview.pack(pady=12, padx=18)
        for tab in ["USERNAME", "EMAIL LEAKS", "GOOGLE DORKS", "NET RECON", "DIR SCAN"]:
            self.tabview.add(tab)
        self._build_username_tab()
        self._build_email_tab()
        self._build_dorks_tab()
        self._build_recon_tab()
        self._build_dirscan_tab()

    def _entry(self, parent, placeholder, width=500):
        return ctk.CTkEntry(parent, placeholder_text=placeholder, width=width,
                            fg_color=ENTRY, border_color="#333333", border_width=1,
                            text_color="white", placeholder_text_color=GREY,
                            font=("Courier", 12))

    def _button(self, parent, text, command, color=RED, width=180):
        return ctk.CTkButton(parent, text=text, command=command,
                             fg_color=color, hover_color="#880000",
                             font=("Courier", 11, "bold"),
                             corner_radius=4, width=width)

    def _textbox(self, parent, height=300):
        return ctk.CTkTextbox(parent, width=700, height=height,
                              fg_color=DARK, text_color=GREEN,
                              font=("Courier", 11),
                              border_color="#222222", border_width=1,
                              corner_radius=4)

    def _label(self, parent, text, color=GREY):
        return ctk.CTkLabel(parent, text=text, font=("Courier", 10), text_color=color)

    def _build_username_tab(self):
        tab = self.tabview.tab("USERNAME")
        self._label(tab, "TARGET USERNAME").pack(pady=(15, 3))
        self.user_entry = self._entry(tab, "введи никнейм...")
        self.user_entry.pack(pady=4)
        self._button(tab, "[ НАЧАТЬ ПОИСК ]", self.start_username_thread).pack(pady=8)
        self.user_result = self._textbox(tab, 340)
        self.user_result.pack(pady=6)

    def _build_email_tab(self):
        tab = self.tabview.tab("EMAIL LEAKS")
        self._label(tab, "TARGET EMAIL").pack(pady=(15, 3))
        self.email_entry = self._entry(tab, "example@mail.com")
        self.email_entry.pack(pady=4)
        self._button(tab, "[ ПРОВЕРИТЬ УТЕЧКИ ]", self.start_email_thread).pack(pady=8)
        self.email_result = self._textbox(tab, 340)
        self.email_result.pack(pady=6)

    def _build_dorks_tab(self):
        tab = self.tabview.tab("GOOGLE DORKS")
        self._label(tab, "TARGET DOMAIN").pack(pady=(15, 3))
        self.dork_entry = self._entry(tab, "target.com")
        self.dork_entry.pack(pady=4)
        btn_frame = ctk.CTkFrame(tab, fg_color="transparent")
        btn_frame.pack(pady=8)
        dorks = [
            ("Find PDF",     "filetype:pdf",                                       0, 0),
            ("Find DOC/XLS", "filetype:doc OR filetype:xls OR filetype:docx",      0, 1),
            ("Admin Panels", "intitle:admin OR inurl:login OR inurl:admin",         1, 0),
            ("Config Files", "extension:env OR extension:config OR extension:bak",  1, 1),
            ("Camera/CCTV",  "inurl:view/index.shtml OR inurl:ViewerFrame",         2, 0),
            ("SQL Errors",   "intext:sql syntax OR intext:mysql_fetch",             2, 1),
        ]
        for label, query, row, col in dorks:
            ctk.CTkButton(btn_frame, text=label, width=155,
                          fg_color="#1a1a1a", hover_color=RED,
                          font=("Courier", 10), border_color="#333333", border_width=1,
                          command=lambda q=query: self.generate_dork(q)
                          ).grid(row=row, column=col, padx=5, pady=4)
        self.dork_result = self._textbox(tab, 130)
        self.dork_result.pack(pady=6)
        self._button(tab, "[ ОТКРЫТЬ В БРАУЗЕРЕ ]", self.open_in_google, width=220).pack(pady=4)

    def _build_recon_tab(self):
        tab = self.tabview.tab("NET RECON")
        self._label(tab, "TARGET DOMAIN / IP").pack(pady=(15, 3))
        self.recon_entry = self._entry(tab, "example.com или 1.2.3.4")
        self.recon_entry.pack(pady=4)
        btn_row = ctk.CTkFrame(tab, fg_color="transparent")
        btn_row.pack(pady=8)
        for text, cmd, col in [
            ("[ WHOIS ]",      self.start_whois_thread,  0),
            ("[ DNS ]",        self.start_dns_thread,    1),
            ("[ SHODAN ]",     self.start_shodan_thread, 2),
            ("[ ГЕОЛОКАЦИЯ ]", self.start_geo_thread,    3),
            ("[ ВСЁ ]",        self.start_full_recon,    4),
        ]:
            ctk.CTkButton(btn_row, text=text, width=120,
                          fg_color="#1a1a1a", hover_color=RED,
                          font=("Courier", 10), border_color="#333333", border_width=1,
                          command=cmd).grid(row=0, column=col, padx=4)
        self.recon_result = self._textbox(tab, 360)
        self.recon_result.pack(pady=6)

    def _build_dirscan_tab(self):
        tab = self.tabview.tab("DIR SCAN")
        self._label(tab, "TARGET URL (с http/https)").pack(pady=(15, 3))
        self.dir_entry = self._entry(tab, "https://example.com")
        self.dir_entry.pack(pady=4)

        self.dir_status = ctk.CTkLabel(tab, text="", font=("Courier", 10), text_color=CYAN)
        self.dir_status.pack()

        self.dir_progress = ctk.CTkProgressBar(tab, width=600, fg_color="#1a1a1a",
                                                progress_color=RED)
        self.dir_progress.pack(pady=4)
        self.dir_progress.set(0)

        btn_row = ctk.CTkFrame(tab, fg_color="transparent")
        btn_row.pack(pady=6)

        self.dir_start_btn = ctk.CTkButton(
            btn_row, text="[ ЗАПУСТИТЬ СКАНИРОВАНИЕ ]", width=250,
            fg_color=RED, hover_color="#880000",
            font=("Courier", 11, "bold"), corner_radius=4,
            command=self.start_dirscan)
        self.dir_start_btn.grid(row=0, column=0, padx=8)

        ctk.CTkButton(
            btn_row, text="[ СТОП ]", width=100,
            fg_color="#1a1a1a", hover_color="#880000",
            font=("Courier", 11, "bold"), corner_radius=4,
            border_color="#333333", border_width=1,
            command=self.stop_dirscan).grid(row=0, column=1, padx=8)

        self._label(tab, "─── НАЙДЕННЫЕ ДИРЕКТОРИИ ───", GREY).pack(pady=(8, 2))
        self.dir_result = self._textbox(tab, 290)
        self.dir_result.pack(pady=4)

    def start_dirscan(self):
        if self._dir_scan_running:
            return
        Thread(target=self.run_dirscan, daemon=True).start()

    def stop_dirscan(self):
        self._dir_scan_running = False

    def run_dirscan(self):
        url = self.dir_entry.get().strip().rstrip("/")
        if not url:
            self.log(self.dir_result, "[!] Введи URL!\n", RED)
            return

        self._dir_scan_running = True
        self.dir_result.configure(state="normal")
        self.dir_result.delete("1.0", "end")
        self.dir_result.configure(state="disabled")
        self.log(self.dir_result, f"[*] Цель: {url}\n", CYAN)
        self.log(self.dir_result, f"[*] Слов: {len(WORDLIST)}\n\n", CYAN)

        headers = {"User-Agent": "Mozilla/5.0"}
        found = []
        total = len(WORDLIST)

        for i, path in enumerate(WORDLIST):
            if not self._dir_scan_running:
                self.log(self.dir_result, "\n[!] Остановлено.\n", RED)
                break

            full_url = f"{url}/{path}"
            self.dir_status.configure(text=f"Проверяю: /{path}")
            self.dir_progress.set((i + 1) / total)

            try:
                res = requests.get(full_url, headers=headers, timeout=5, allow_redirects=True)
                code = res.status_code
                if code == 200:
                    self.log(self.dir_result, f"[200] ✓  {full_url}\n", GREEN)
                    found.append(full_url)
                elif code in (301, 302):
                    self.log(self.dir_result, f"[{code}] →  {full_url}\n", CYAN)
                    found.append(full_url)
                elif code == 403:
                    self.log(self.dir_result, f"[403] ⚠  {full_url}\n", "#ff6600")
                    found.append(full_url)
            except:
                pass

        self.dir_status.configure(text=f"✓ Готово | Найдено: {len(found)}")
        self.dir_progress.set(1)
        self.log(self.dir_result, f"\n[✓] Завершено. Найдено: {len(found)}\n", RED)
        self._dir_scan_running = False

    def start_username_thread(self):
        Thread(target=self.search_username, daemon=True).start()

    def search_username(self):
        username = self.user_entry.get().strip()
        if not username: return
        self.user_result.configure(state="normal")
        self.user_result.delete("1.0", "end")
        self.user_result.configure(state="disabled")
        self.log(self.user_result, f"[*] Поиск: {username}...\n", CYAN)
        found = []
        headers = {"User-Agent": "Mozilla/5.0"}
        for site in self.sites:
            url = site.format(username)
            try:
                res = requests.get(url, headers=headers, timeout=5)
                if res.status_code == 200:
                    self.log(self.user_result, f"[+] НАЙДЕН:     {url}\n", GREEN)
                    found.append(url)
                else:
                    self.log(self.user_result, f"[-] отсутствует: {url.split('/')[2]}\n", GREY)
            except: pass
        with open(f"{username}_report.txt", "w", encoding="utf-8") as f:
            f.write("\n".join(found))
        self.log(self.user_result, f"\n[✓] Найдено: {len(found)} | Отчёт сохранён.\n", RED)

    def start_email_thread(self):
        Thread(target=self.check_email, daemon=True).start()

    def check_email(self):
        email = self.email_entry.get().strip()
        if not email: return
        self.email_result.configure(state="normal")
        self.email_result.delete("1.0", "end")
        self.email_result.configure(state="disabled")
        self.log(self.email_result, f"[*] Проверка: {email}...\n", CYAN)
        try:
            res = requests.get(f"https://api.proxynova.com/comb?query={email}", timeout=10).json()
            if res.get("results"):
                self.log(self.email_result, f"[!] Найдено {len(res['results'])} упоминаний!\n", RED)
                for item in res["results"]:
                    self.log(self.email_result, f"  -> {item}\n", GREEN)
            else:
                self.log(self.email_result, "[+] Утечек не найдено.\n", GREEN)
        except:
            self.log(self.email_result, "[!] Ошибка подключения.\n", RED)

    def generate_dork(self, query_type):
        domain = self.dork_entry.get().strip()
        self.dork_result.configure(state="normal")
        self.dork_result.delete("1.0", "end")
        self.dork_result.configure(state="disabled")
        if not domain:
            self.log(self.dork_result, "[!] Введи домен!\n", RED)
            return
        self.log(self.dork_result, f"Запрос:\nsite:{domain} {query_type}\n", GREEN)

    def open_in_google(self):
        content = self.dork_result.get("1.0", "end").strip().split("\n")
        if len(content) > 1:
            webbrowser.open(f"https://www.google.com/search?q={content[1]}")

    def _clean_target(self):
        return self.recon_entry.get().strip().replace("https://", "").replace("http://", "").strip("/")

    def start_whois_thread(self):
        Thread(target=self.run_whois, daemon=True).start()

    def run_whois(self):
        target = self._clean_target()
        self.recon_result.configure(state="normal")
        self.recon_result.delete("1.0", "end")
        self.recon_result.configure(state="disabled")
        self.log(self.recon_result, f"[*] WHOIS → {target}\n", CYAN)
        try:
            result = subprocess.run(["C:\\whois\\whois.exe", "-accepteula", target],
                                    capture_output=True, text=True, timeout=30)
            for line in result.stdout.split("\n"):
                if "For more information on Whois status codes" in line: break
                line = line.strip()
                if line and not line.startswith("%") and not line.startswith(">>>"):
                    self.log(self.recon_result, f"  {line}\n", GREEN)
        except Exception as e:
            self.log(self.recon_result, f"[!] Ошибка: {e}\n", RED)

    def start_dns_thread(self):
        Thread(target=self.run_dns, daemon=True).start()

    def run_dns(self):
        target = self._clean_target()
        self.recon_result.configure(state="normal")
        self.recon_result.delete("1.0", "end")
        self.recon_result.configure(state="disabled")
        self.log(self.recon_result, f"[*] DNS → {target}\n", CYAN)
        for rtype in ["A", "MX", "NS", "TXT", "AAAA"]:
            try:
                for r in dns.resolver.resolve(target, rtype):
                    self.log(self.recon_result, f"  {rtype}: {r}\n", GREEN)
            except:
                self.log(self.recon_result, f"  {rtype}: не найден\n", GREY)

    def start_shodan_thread(self):
        Thread(target=self.run_shodan, daemon=True).start()

    def run_shodan(self):
        target = self._clean_target()
        self.recon_result.configure(state="normal")
        self.recon_result.delete("1.0", "end")
        self.recon_result.configure(state="disabled")
        self.log(self.recon_result, f"[*] SHODAN → {target}\n", CYAN)
        try:
            ip = socket.gethostbyname(target)
            res = requests.get(f"https://internetdb.shodan.io/{ip}", timeout=10).json()
            self.log(self.recon_result, f"  IP:         {ip}\n", GREEN)
            self.log(self.recon_result, f"  Порты:      {res.get('ports', 'N/A')}\n", GREEN)
            self.log(self.recon_result, f"  Теги:       {res.get('tags', 'N/A')}\n", GREEN)
            self.log(self.recon_result, f"  Уязвимости: {res.get('vulns', 'N/A')}\n", GREEN)
            self.log(self.recon_result, f"  Hostnames:  {res.get('hostnames', 'N/A')}\n", GREEN)
        except Exception as e:
            self.log(self.recon_result, f"[!] Ошибка: {e}\n", RED)

    def start_geo_thread(self):
        Thread(target=self.run_geo, daemon=True).start()

    def run_geo(self):
        target = self._clean_target()
        self.recon_result.configure(state="normal")
        self.recon_result.delete("1.0", "end")
        self.recon_result.configure(state="disabled")
        self.log(self.recon_result, f"[*] ГЕОЛОКАЦИЯ → {target}\n", CYAN)
        try:
            ip = socket.gethostbyname(target)
            data = requests.get(f"http://ip-api.com/json/{ip}", timeout=10).json()
            for k, v in [("IP", ip), ("Страна", data.get("country")),
                         ("Город", data.get("city")), ("Регион", data.get("regionName")),
                         ("Провайдер", data.get("isp")), ("Широта", data.get("lat")),
                         ("Долгота", data.get("lon"))]:
                self.log(self.recon_result, f"  {k:<12}{v}\n", GREEN)
        except Exception as e:
            self.log(self.recon_result, f"[!] Ошибка: {e}\n", RED)

    def start_full_recon(self):
        Thread(target=self._full_recon, daemon=True).start()

    def _full_recon(self):
        target = self._clean_target()
        self.recon_result.configure(state="normal")
        self.recon_result.delete("1.0", "end")
        self.recon_result.configure(state="disabled")
        self.log(self.recon_result, f"[*] FULL RECON → {target}\n\n", RED)
        self.log(self.recon_result, "── WHOIS ──────────────────────\n", CYAN)
        try:
            result = subprocess.run(["C:\\whois\\whois.exe", "-accepteula", target],
                                    capture_output=True, text=True, timeout=30)
            for line in result.stdout.split("\n"):
                if "For more information on Whois status codes" in line: break
                line = line.strip()
                if line and not line.startswith("%") and not line.startswith(">>>"):
                    self.log(self.recon_result, f"  {line}\n", GREEN)
        except Exception as e:
            self.log(self.recon_result, f"  Ошибка: {e}\n", RED)
        self.log(self.recon_result, "\n── DNS ────────────────────────\n", CYAN)
        for rtype in ["A", "MX", "NS", "TXT", "AAAA"]:
            try:
                for r in dns.resolver.resolve(target, rtype):
                    self.log(self.recon_result, f"  {rtype}: {r}\n", GREEN)
            except:
                self.log(self.recon_result, f"  {rtype}: не найден\n", GREY)
        self.log(self.recon_result, "\n── SHODAN ─────────────────────\n", CYAN)
        try:
            ip = socket.gethostbyname(target)
            res = requests.get(f"https://internetdb.shodan.io/{ip}", timeout=10).json()
            self.log(self.recon_result, f"  IP:         {ip}\n", GREEN)
            self.log(self.recon_result, f"  Порты:      {res.get('ports', 'N/A')}\n", GREEN)
            self.log(self.recon_result, f"  Уязвимости: {res.get('vulns', 'N/A')}\n", GREEN)
        except Exception as e:
            self.log(self.recon_result, f"  Ошибка: {e}\n", RED)
        self.log(self.recon_result, "\n── ГЕОЛОКАЦИЯ ─────────────────\n", CYAN)
        try:
            ip = socket.gethostbyname(target)
            data = requests.get(f"http://ip-api.com/json/{ip}", timeout=10).json()
            self.log(self.recon_result, f"  Страна:    {data.get('country', 'N/A')}\n", GREEN)
            self.log(self.recon_result, f"  Город:     {data.get('city', 'N/A')}\n", GREEN)
            self.log(self.recon_result, f"  Провайдер: {data.get('isp', 'N/A')}\n", GREEN)
        except Exception as e:
            self.log(self.recon_result, f"  Ошибка: {e}\n", RED)
        self.log(self.recon_result, "\n[✓] RECON ЗАВЕРШЁН.\n", RED)

    def log(self, textbox, text, color=None):
        textbox.configure(state="normal")
        textbox.insert("end", text)
        textbox.see("end")
        textbox.configure(state="disabled")


if __name__ == "__main__":
    app = ShadowCheck()
    app.mainloop()

