import subprocess
import datetime
import os
from error_parser import explain_git_error

LOG_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "history.log")

def log_event(action: str, success: bool, details: str):
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    status = "OK" if success else "ERROR"
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(f"[{timestamp}] [{status}] {action}\n{details.strip()}\n{'-'*50}\n")

def run_git(args: list, action_name: str = "Git Command") -> tuple[bool, str]:
    try:
        res = subprocess.run(
            ["git"] + args,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace"
        )
        if res.returncode == 0:
            out = res.stdout.strip() or "Выполнено успешно."
            log_event(action_name, True, out)
            return True, out
        else:
            raw_err = res.stderr.strip() or res.stdout.strip()
            friendly_err = explain_git_error(raw_err)
            log_event(action_name, False, f"Понятно: {friendly_err}\nСырой вывод: {raw_err}")
            return False, friendly_err
    except FileNotFoundError:
        msg = "Git не установлен в системе! Установите git и повторите попытку."
        log_event(action_name, False, msg)
        return False, msg

def get_repo_info() -> dict:
    ok, branch = run_git(["rev-parse", "--abbrev-ref", "HEAD"], "Check Branch")
    if not ok:
        return {"is_repo": False, "branch": "Нет репозитория", "changes": 0, "last_commit": "-"}
    
    _, status_out = run_git(["status", "--porcelain"], "Check Status")
    changes = len([line for line in status_out.splitlines() if line.strip() and "Выполнено успешно" not in line])
    
    ok_log, last_commit = run_git(["log", "-1", "--pretty=format:%h - %s (%cr)"], "Check Last Commit")
    if not ok_log:
        last_commit = "Нет коммитов"
        
    return {
        "is_repo": True,
        "branch": branch,
        "changes": changes,
        "last_commit": last_commit
    }
