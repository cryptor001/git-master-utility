def explain_git_error(raw_error: str) -> str:
    err = raw_error.lower()
    if "not a git repository" in err:
        return "Эта папка не является Git-репозиторием. Сначала инициализируйте его (пункт меню 'Инициализировать Git')."
    if "nothing to commit" in err or "no changes added" in err:
        return "Нет изменений для коммита. Вы еще не редактировали файлы."
    if "failed to push some refs" in err or "updates were rejected" in err:
        return "Удаленный репозиторий содержит новые изменения. Сначала сделайте Pull (забрать изменения), затем Push."
    if "could not resolve host" in err or "unable to access" in err:
        return "Нет подключения к интернету или сервер Git (GitHub/GitLab) недоступен."
    if "authentication failed" in err or "permission denied" in err:
        return "Ошибка доступа. Проверьте SSH-ключи или токен авторизации."
    if "merge conflict" in err or "conflict" in err:
        return "Конфликт версий! Одни и те же строки изменены локально и на сервере. Откройте файлы и разрешите конфликты вручную."
    if "author identity unknown" in err or "please tell me who you are" in err:
        return "Git не знает ваше имя или email. Выполните в терминале: git config --global user.name 'Имя' и user.email 'почта'."
    if "no upstream branch" in err or "has no upstream" in err:
        return "Локальная ветка не привязана к удаленной. Используйте команду отправки с привязкой (пункт Push)."
    return f"Неизвестная ошибка Git. Детали:\n{raw_error.strip()}"
