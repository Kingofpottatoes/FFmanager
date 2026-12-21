# FFmanager

This is a useful extension to reopen your Firefox windows smoothly, save themes and (if you want to) open them with a QML component integrated into the Caelestia shell.



https://github.com/user-attachments/assets/8566603d-4f7d-40b9-9bf7-08e63b1df888



**▶ [Download the signed extension (.xpi)](https://addons.mozilla.org/firefox/downloads/file/5446204/85e87d1fd5374c718e2f-1.0.4.xpi)**

## Features

- Auto-save of a theme on every change
- Reopen a theme in a new window or in a chosen workspace
- A cool Caelestia dashboard widget :D
- A CLI to build your own tools or integrations

## Requirements

This is made by and for people with Firefox, Hyprland 0.55+ with a Lua config, and Python 3.12+,
and the Caelestia shell if you want the QML component.

If you want to contribute and add more compatibility, feel free!

## Installation

### 1. Native host (required)
```
git clone https://github.com/Kingofpottatoes/FFmanager
cd FFmanager
./install.sh
```
Without the native host, the extension is useless, so please install it.

### 2. Firefox extension

**▶ [Download the signed extension (.xpi)](https://addons.mozilla.org/firefox/downloads/file/5446204/85e87d1fd5374c718e2f-1.0.4.xpi)**

Open it in Firefox and accept the installation prompt.

### 3. Caelestia widget (optional)
```
./install.sh --caelestia
```

A Caelestia shell update may overwrite this, so re-run the installation script after updating.

### Uninstall
```
./install.sh --uninstall
```

## Usage

### Popup

![popup](popup.png)

Click the top-right button: a popup opens where you can give your window a name and create a theme.

### Caelestia widget

![caelestia QML component](caelestia.png)

With the component, you can see the URLs of a theme, launch it, add supplementary URLs, and create shortcuts and themes.

### CLI
```
usage:
    python3 ff_open_window.py [--theme-name NAME] [--urls URL1 URL2 ...] [--workspace WS [--special]]
    python3 ff_open_window.py --create-theme --theme-name NAME --urls URL1 URL2 ...
    python3 ff_open_window.py --delete --theme-name NAME
    python3 ff_open_window.py --list
    python3 ff_open_window.py --list-theme-tabs THEME_NAME

Without --workspace, the window opens in the first unoccupied special workspace.
```

### Hyprland keybind example
```lua
hl.bind("SUPER + F", hl.dsp.exec_cmd("python3 $HOME/.local/share/ffmanager/host/ff_open_window.py --theme-name myTheme"))
```
You should adapt the path if you use XDG_DATA_HOME.

## How it works

The CLI launches Firefox with a marker URL, then the Firefox extension reads it to get the theme and the supplementary URLs.
Then the extension asks the native host for the theme's URLs and opens them.
At the same time, the CLI also detects the window and moves it to the right workspace.
The tabs are saved as JSON 1 second after every change, so you keep everything when you close the window or turn off your PC.

## Limitations

- This extension only works with Hyprland.
- To relaunch your windows, you need to open them through the CLI or the widget: if you only reopen them with Firefox session restore, it will not work.
- Pinned tabs are not restored as pinned.
