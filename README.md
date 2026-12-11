# PS4 → Xbox 360 Pad Bridge for GTA 3

A tiny Python tool that makes a **PlayStation 4 (DualShock 4) controller work properly in GTA 3 on PC**, and in other older games that only understand Xbox-style pads.

It reads your PS4 pad and presents it to Windows as a **virtual Xbox 360 controller**. Old games handle that standard layout correctly, which fixes the classic problem where only left/right on the left analog stick works.

---

## Table of contents

- [The problem](#the-problem)
- [How it works](#how-it-works)
- [Features](#features)
- [Requirements](#requirements)
- [Installation](#installation)
- [Usage](#usage)
- [Button mapping](#button-mapping)
- [Configuration](#configuration)
- [Optional: one-click launcher](#optional-one-click-launcher)
- [Troubleshooting](#troubleshooting)
- [Limitations](#limitations)
- [Alternatives](#alternatives)
- [FAQ](#faq)
- [Contributing](#contributing)
- [License](#license)
- [Acknowledgements](#acknowledgements)

---

## The problem

GTA 3 on PC was written in the early 2000s and reads gamepads through legacy APIs. The PS4 controller reports its sticks and triggers on different axes than those old games expect, so you end up with symptoms like:

- Left stick only moves **left and right**, never up and down
- Buttons that do nothing or trigger the wrong action
- Triggers that behave like buttons stuck on
- The pad being detected twice (once raw, once through another tool)

Xbox 360 controllers, by contrast, are the layout practically every game supports. This tool makes your PS4 pad look like one.

## How it works

```
PS4 controller ──► pygame (SDL2 game controller mapping) ──► this script ──► ViGEmBus ──► virtual Xbox 360 pad ──► GTA 3
```

1. **pygame / SDL2** reads the PS4 pad using SDL's standard controller mapping, so every button and axis has a consistent meaning.
2. The script polls the pad about **250 times per second**.
3. **vgamepad** sends the state to **ViGEmBus**, a Windows driver that creates a virtual Xbox 360 controller.
4. The game sees a normal Xbox 360 pad and works as expected.

## Features

- Full button, D-pad, analog stick and trigger support
- Y-axis inversion handled for both sticks (including the full-up edge case)
- Adjustable stick deadzone
- Waits for the controller if it isn't plugged in yet
- Works over USB or Bluetooth
- One small, readable file you can edit

## Requirements

| Requirement | Notes |
|---|---|
| Windows 10 or 11 | ViGEmBus is Windows-only |
| Python 3.8 or newer | Must be added to PATH during install |
| [ViGEmBus driver](https://github.com/nefarius/ViGEmBus/releases) | Creates the virtual controller |
| `pygame` | Reads the PS4 controller |
| `vgamepad` | Talks to ViGEmBus |
| A PS4 / DualShock 4 controller | USB cable or Bluetooth |

## Installation

### 1. Install Python

1. Download Python from [python.org/downloads](https://www.python.org/downloads/).
2. Run the installer and **tick "Add python.exe to PATH"** on the first screen.
3. Click **Install Now**.
4. Open a **new** Command Prompt and check it works:
   ```
   python --version
   ```

> If you see "Python was not found", the Microsoft Store shortcut is intercepting the command. Reinstall with the PATH box ticked, or turn off the `python.exe` and `python3.exe` entries under **Settings → Apps → Advanced app settings → App execution aliases**. You can also try `py` instead of `python`.

### 2. Install the ViGEmBus driver

1. Go to the [ViGEmBus releases page](https://github.com/nefarius/ViGEmBus/releases).
2. Download the latest installer `.exe` from **Assets**.
3. Run it, allow the driver install, and restart your PC if prompted.
4. To confirm, open **Device Manager → System devices** and look for *Nefarius Virtual Gamepad Emulation Bus*.

### 3. Get this project

Either clone it:

```
git clone https://github.com/YOUR_USERNAME/ps4-to-xbox-bridge.git
cd ps4-to-xbox-bridge
```

or download the ZIP from the green **Code** button and extract it.

### 4. Install the Python libraries

```
pip install pygame vgamepad
```

If `pip` isn't recognised:

```
python -m pip install pygame vgamepad
```

## Usage

1. Close **Steam**, **DS4Windows** and any other controller software, so nothing else grabs the pad.
2. Connect your PS4 controller.
   - **USB:** use a data-capable micro-USB cable (charge-only cables won't work).
   - **Bluetooth:** hold **Share + PS** until the light bar flashes quickly, then pair it in **Settings → Bluetooth & devices**.
3. Run the bridge:
   ```
   python ps4_to_xbox.py
   ```
4. You should see:
   ```
   Connected: PS4 Controller
   Virtual Xbox 360 pad created. Running...
   ```
5. **Leave the window open** and launch GTA 3.
6. In the game, go to **Options → Controller Setup → Redefine Controls** and bind your buttons.
7. Press `Ctrl+C` in the console to stop.

### Test the virtual pad

Press `Win + R`, type `joy.cpl`, and press Enter. You should see **Xbox 360 Controller for Windows**. Open its Properties and move the left stick in all four directions to confirm it works.

## Button mapping

| PS4 | Virtual Xbox 360 |
|---|---|
| Cross (✕) | A |
| Circle (○) | B |
| Square (□) | X |
| Triangle (△) | Y |
| L1 | Left bumper (LB) |
| R1 | Right bumper (RB) |
| L2 | Left trigger (LT) |
| R2 | Right trigger (RT) |
| Share | Back |
| Options | Start |
| L3 / R3 | Left / right stick click |
| D-pad | D-pad |
| Left / right stick | Left / right stick |

The PS button and touchpad aren't mapped.

## Configuration

Everything lives at the top of `ps4_to_xbox.py`.

**Deadzone**: if the character walks by itself, raise it:

```python
DEADZONE = 6000   # out of 32767; try 9000 for a worn stick
```

**Remapping buttons**: edit the `BUTTONS` dictionary. For example, to swap A and B:

```python
pygame.CONTROLLER_BUTTON_A: vg.XUSB_BUTTON.XUSB_GAMEPAD_B,
pygame.CONTROLLER_BUTTON_B: vg.XUSB_BUTTON.XUSB_GAMEPAD_A,
```

**Polling rate**: change the `time.sleep(0.004)` value near the bottom. A smaller number means a faster rate and more CPU use.

## Optional: one-click launcher

Create `start_pad.bat` next to the script:

```bat
@echo off
cd /d "%~dp0"
python ps4_to_xbox.py
pause
```

Double-click it before you play.

## Troubleshooting

| Problem | Fix |
|---|---|
| `Python was not found` | Reinstall Python with **Add to PATH** ticked, or disable the Store aliases (see [Installation](#1-install-python)). Try `py` instead of `python`. |
| `No module named vgamepad` | Pip installed into a different Python. Use `python -m pip install vgamepad`. |
| `VIGEM_ERROR_BUS_NOT_FOUND` | ViGEmBus isn't installed, or you need to restart after installing it. |
| Stuck on "Waiting for a controller..." | Try a different cable or USB port, or re-pair over Bluetooth. |
| Game sees two controllers | Close Steam / DS4Windows, unplug the pad, plug it back in, then run the script. |
| Character drifts | Increase `DEADZONE`. |
| Up/down is inverted | Remove the minus signs in the `left_joystick` / `right_joystick` lines. |
| Buttons do the wrong thing in-game | Rebind them in **Options → Controller Setup → Redefine Controls**. |
| Game ignores the pad entirely | Open `joy.cpl` and make sure only the Xbox 360 pad is listed. |

## Limitations

- **Windows only**, because of ViGEmBus.
- No **rumble/vibration**, **gyro**, **touchpad** or **light bar** support.
- The script must stay running while you play.
- Games that already support the PS4 pad natively don't need this.

## Alternatives

If you'd rather not run a script, these do the same job with a graphical interface:

- **[DS4Windows](https://github.com/Ryochan7/DS4Windows)**: dedicated PS4-to-Xbox emulator with profiles, lightbar and touchpad options.
- **Steam Input**: add the game to Steam and enable PlayStation Configuration Support in Steam's controller settings.
- **GInput**: a plugin that adds native modern gamepad support to the 3D-era GTA games.

## FAQ

**Does this modify GTA 3?**
No. It never touches the game files. It only creates a virtual controller that the game then reads.

**Will it work with other games?**
Yes, with most games that expect an Xbox 360 pad. Games with native PS4 support don't need it.

**Is it safe?**
The script only reads your controller and sends input to a virtual device. ViGEmBus is a widely used open-source driver, but as with any driver, download it from its official page.

**Why not just use DS4Windows?**
You can. This project is a lightweight, hackable alternative that you can read in a couple of minutes.

## Contributing

Issues and pull requests are welcome. Ideas worth adding:

- Rumble passthrough
- Touchpad-as-button mapping
- A config file for remapping without editing code
- A small GUI or system tray icon
- Auto-reconnect when the controller disconnects

To contribute: fork the repo, create a branch, make your change, and open a pull request describing what you changed and why.

## License

Released under the **MIT License**. Add a `LICENSE` file to the repository root with the standard MIT text and your name.

## Acknowledgements

- [ViGEmBus](https://github.com/nefarius/ViGEmBus) by Nefarius: the virtual gamepad driver
- [vgamepad](https://github.com/yannbouteiller/vgamepad): Python bindings for ViGEm
- [pygame](https://www.pygame.org/) / SDL2: controller input

*This project is not affiliated with Sony, Microsoft or Rockstar Games. PlayStation, DualShock, Xbox and Grand Theft Auto are trademarks of their respective owners.*
