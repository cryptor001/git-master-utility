import os
import sys
import datetime
from git_engine import run_git, get_repo_info, LOG_FILE

os.system("")

C_RESET = "\033[0m"
C_CYAN = "\033[96m"
C_GREEN = "\033[92m"
C_YELLOW = "\033[93m"
C_RED = "\033[91m"
C_BOLD = "\033[1m"

def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")

def pause(msg="Нажмите Enter, чтобы вернуться в меню..."):
    input(f"\n{C_YELLOW}{msg}{C_RESET}")

def main():
    while True:
        clear_screen()
        info = get_repo_info()
        cwd = os.getcwd()

        print(f"{C_CYAN}{C_BOLD}╔══════════════════════════════════════════════════════════╗")
        print(f"║             GIT MASTER — УПРАВЛЕНИЕ РЕПОЗИТОРИЕМ         ║")
        print(f"╚══════════════════════════════════════════════════════════╝{C_RESET}")
        print(f" 📁 Папка:   {cwd}")

        if info["is_repo"]:
            chg_color = C_YELLOW if info["changes"] > 0 else C_GREEN
            print(f" 🌿 Ветка:   {C_GREEN}{C_BOLD}{info['branch']}{C_RESET}")
            print(f" 📝 Файлы:   {chg_color}{info['changes']} измен.{C_RESET}")
            print(f" 🕒 Коммит:  {info['last_commit']}")
        else:
            print(f" 🌿 Ветка:   {C_RED}{C_BOLD}Нет Git-репозитория в этой папке{C_RESET}")

        print(f"{C_CYAN}────────────────────────────────────────────────────────────{C_RESET}")
        print(f" {C_BOLD}[1]{C_RESET} ⚡ Быстрый коммит (git add . + commit)")
        print(f" {C_BOLD}[2]{C_RESET} 🚀 Отправить на сервер (Push)")
        print(f" {C_BOLD}[3]{C_RESET} 📥 Забрать с сервера (Pull)")
        print(f" {C_BOLD}[4]{C_RESET} 📊 Подробный статус файлов")
        print(f" {C_BOLD}[5]{C_RESET} 🌿 Переключить / Создать ветку")
        print(f" {C_BOLD}[6]{C_RESET} 📜 История последних 10 коммитов")
        print(f" {C_BOLD}[7]{C_RESET} 🛠  Инициализировать новый Git-репозиторий")
        print(f" {C_BOLD}[8]{C_RESET} 🚨 Открыть лог ошибок и событий")
        print(f" {C_BOLD}[0]{C_RESET} ❌ Выход")
        print(f"{C_CYAN}────────────────────────────────────────────────────────────{C_RESET}")

        choice = input(f"\n{C_BOLD}Выберите действие (0-8): {C_RESET}").strip()

        if choice == "0" or choice.lower() == "q":
            clear_screen()
            break
        elif choice == "1":
            msg = input(f"\n{C_YELLOW}Введите текст коммита (Enter = авто-дата): {C_RESET}").strip()
            if not msg:
                msg = f"Auto-commit {datetime.datetime.now().strftime('%Y-%m-%d %H:%M')}"
            ok_add, out_add = run_git(["add", "."], "Git Add All")
            if not ok_add:
                print(f"\n{C_RED}{C_BOLD}Ошибка добавления файлов:{C_RESET}\n{out_add}")
            else:
                ok_c, out_c = run_git(["commit", "-m", msg], f"Commit: {msg}")
                color = C_GREEN if ok_c else C_RED
                print(f"\n{color}{C_BOLD}Результат:{C_RESET}\n{out_c}")
            pause()
        elif choice == "2":
            branch = info["branch"]
            print(f"\n{C_CYAN}Отправка ветки {branch} на сервер...{C_RESET}")
            ok, out = run_git(["push", "-u", "origin", branch], f"Push to {branch}")
            color = C_GREEN if ok else C_RED
            print(f"\n{color}{out}{C_RESET}")
            pause()
        elif choice == "3":
            print(f"\n{C_CYAN}Получение изменений с сервера...{C_RESET}")
            ok, out = run_git(["pull"], "Pull")
            color = C_GREEN if ok else C_RED
            print(f"\n{color}{out}{C_RESET}")
            pause()
        elif choice == "4":
            ok, out = run_git(["status", "-s"], "Status")
            if ok and out == "Выполнено успешно.":
                out = "Рабочая директория чиста. Изменений нет."
            color = C_GREEN if ok else C_RED
            print(f"\n{C_BOLD}Статус файлов:{C_RESET}\n{color}{out}{C_RESET}")
            pause()
        elif choice == "5":
            _, branches = run_git(["branch", "-a"], "List Branches")
            print(f"\n{C_CYAN}Доступные ветки:{C_RESET}\n{branches}")
            b_name = input(f"\n{C_YELLOW}Введите имя ветки (создаст, если нет, Enter = отмена): {C_RESET}").strip()
            if b_name:
                ok, out = run_git(["checkout", b_name], f"Checkout {b_name}")
                if not ok:
                    ok, out = run_git(["checkout", "-b", b_name], f"Create Branch {b_name}")
                color = C_GREEN if ok else C_RED
                print(f"\n{color}{out}{C_RESET}")
                pause()
        elif choice == "6":
            ok, out = run_git(["log", "-n", "10", "--oneline", "--decorate"], "Git Log")
            color = C_CYAN if ok else C_RED
            print(f"\n{C_BOLD}Последние 10 коммитов:{C_RESET}\n{color}{out}{C_RESET}")
            pause()
        elif choice == "7":
            ok, out = run_git(["init"], "Git Init")
            color = C_GREEN if ok else C_RED
            print(f"\n{color}{out}{C_RESET}")
            pause()
        elif choice == "8":
            print(f"\n{C_BOLD}=== Журнал операций и ошибок ==={C_RESET}\n")
            if os.path.exists(LOG_FILE):
                with open(LOG_FILE, "r", encoding="utf-8") as f:
                    print(f.read()[-3000:] or "Лог пуст.")
            else:
                print("Файл логов еще не создан.")
            pause()

if __name__ == "__main__":
    main()
