
import sys
import json

from core.themes import (
    is_valid_name,
    list_themes,
    get_tabs_from_theme,
    delete_theme_file,
    create_theme_file,
    THEMES_FOLDER
)
from core.windows import (
    open_new_window
)


def help():
    return """usage:
    python3 ff_open_window.py [--theme-name NAME] [--urls URL1 URL2 ...] [--workspace WS [--special]]
    python3 ff_open_window.py --create-theme --theme-name NAME --urls URL1 URL2 ...
    python3 ff_open_window.py --delete --theme-name NAME
    python3 ff_open_window.py --list 
    python3 ff_open_window.py --list-theme-tabs THEME_NAME
    
    Without --workspace the window opens in the first unoccupied special workspace
    """

def main():
    themes_path=THEMES_FOLDER
    themes_path.mkdir(parents=True, exist_ok=True)
    args=sys.argv[1:]
    current_option=None
    theme_name=""
    suppelementary_urls=[]
    workspace_destination=None
    special=False
    delete=False
    create=False
    if args and args[0]=="--list":
        if len(args) != 1:
            print(help(), file=sys.stderr)
            return 2

        print(json.dumps(list_themes()))
        return 0
    if args and args[0] == "--list-theme-tabs":
        if len(args) != 2:
            print(help(), file=sys.stderr)
            return 2

        print(json.dumps(get_tabs_from_theme(args[1])))
        return 0
    for arg in args:
        if arg.startswith("--"):
            if arg not in ("--theme-name", "--urls", "--workspace","--special","--delete","--create-theme"):
                print(help(), file=sys.stderr)
                return 2
            if arg == "--special":
                special = True
                current_option = None
                continue
            if arg =="--delete":
                delete=True                
                current_option = None
                continue
            if arg=="--create-theme":
                create=True
                current_option=None
                continue
            current_option = arg
            continue
        if current_option=="--theme-name":
            theme_name=arg #supress the other theme name to keep only the last one
        elif current_option=="--urls":
            suppelementary_urls.append(arg)
        elif current_option=="--workspace":
            workspace_destination=arg#also suppress the other workspace_destination to keep only the last one
        else:
            print(help(), file=sys.stderr)
            return 2
    if create and delete:
        raise ValueError("Cannot create and delete a theme simultaneously")
    if delete:
        if not is_valid_name(theme_name):
            raise ValueError(f"{theme_name} is not a valid name")
        delete_theme_file(theme_name)
    elif create:
        if not is_valid_name(theme_name):
            raise ValueError(f"{theme_name} is not a valid name")
        create_theme_file(theme_name,[{"url":url,"title":url,"pinned":False } for url in suppelementary_urls])#we use supplementary urk even if we should create a var new_theme_url but i dont care, it work and dont break anything
        print(json.dumps({"success": True}))
    else:
        open_new_window(
            themes_path,
            name=theme_name,
            supplementary_urls=suppelementary_urls,
            workspace_destination=workspace_destination,
            special=special
        )

    return 0
if __name__ == "__main__":
    import traceback

    try:
        sys.exit(main())
    except Exception:
        traceback.print_exc(file=sys.stderr)
        sys.exit(1)