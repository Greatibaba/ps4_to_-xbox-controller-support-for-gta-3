"""
PS4 -> virtual Xbox 360 pad bridge (for GTA 3 and other old PC games).

Setup (Windows):
  1. Install ViGEmBus driver: https://github.com/nefarius/ViGEmBus/releases
  2. pip install pygame vgamepad
  3. Plug in the PS4 pad (USB or Bluetooth), then run:  python ps4_to_xbox.py
  4. Leave this window open, start GTA 3, and set controls in
     Options > Controller Setup.

Press Ctrl+C to quit.
"""
import time
import pygame
import vgamepad as vg
from pygame._sdl2 import controller

# SDL button -> Xbox 360 button (PS4: Cross=A, Circle=B, Square=X, Triangle=Y)
BUTTONS = {
    pygame.CONTROLLER_BUTTON_A: vg.XUSB_BUTTON.XUSB_GAMEPAD_A,
    pygame.CONTROLLER_BUTTON_B: vg.XUSB_BUTTON.XUSB_GAMEPAD_B,
    pygame.CONTROLLER_BUTTON_X: vg.XUSB_BUTTON.XUSB_GAMEPAD_X,
    pygame.CONTROLLER_BUTTON_Y: vg.XUSB_BUTTON.XUSB_GAMEPAD_Y,
    pygame.CONTROLLER_BUTTON_BACK: vg.XUSB_BUTTON.XUSB_GAMEPAD_BACK,
    pygame.CONTROLLER_BUTTON_START: vg.XUSB_BUTTON.XUSB_GAMEPAD_START,
    pygame.CONTROLLER_BUTTON_LEFTSTICK: vg.XUSB_BUTTON.XUSB_GAMEPAD_LEFT_THUMB,
    pygame.CONTROLLER_BUTTON_RIGHTSTICK: vg.XUSB_BUTTON.XUSB_GAMEPAD_RIGHT_THUMB,
    pygame.CONTROLLER_BUTTON_LEFTSHOULDER: vg.XUSB_BUTTON.XUSB_GAMEPAD_LEFT_SHOULDER,
    pygame.CONTROLLER_BUTTON_RIGHTSHOULDER: vg.XUSB_BUTTON.XUSB_GAMEPAD_RIGHT_SHOULDER,
    pygame.CONTROLLER_BUTTON_DPAD_UP: vg.XUSB_BUTTON.XUSB_GAMEPAD_DPAD_UP,
    pygame.CONTROLLER_BUTTON_DPAD_DOWN: vg.XUSB_BUTTON.XUSB_GAMEPAD_DPAD_DOWN,
    pygame.CONTROLLER_BUTTON_DPAD_LEFT: vg.XUSB_BUTTON.XUSB_GAMEPAD_DPAD_LEFT,
    pygame.CONTROLLER_BUTTON_DPAD_RIGHT: vg.XUSB_BUTTON.XUSB_GAMEPAD_DPAD_RIGHT,
}

DEADZONE = 6000  # out of 32767; raise if the character drifts


def dz(v):
    return 0 if abs(v) < DEADZONE else max(-32768, min(32767, v))


def main():
    pygame.init()
    controller.init()
    while controller.get_count() == 0:
        print("Waiting for a controller...")
        time.sleep(1)
        pygame.event.pump()
    pad = controller.Controller(0)
    pad.init()
    print("Connected:", pad.name)

    virtual = vg.VX360Gamepad()
    print("Virtual Xbox 360 pad created. Running...")

    try:
        while True:
            pygame.event.pump()

            for sdl_btn, x_btn in BUTTONS.items():
                if pad.get_button(sdl_btn):
                    virtual.press_button(button=x_btn)
                else:
                    virtual.release_button(button=x_btn)

            lx = dz(pad.get_axis(pygame.CONTROLLER_AXIS_LEFTX))
            ly = dz(pad.get_axis(pygame.CONTROLLER_AXIS_LEFTY))
            rx = dz(pad.get_axis(pygame.CONTROLLER_AXIS_RIGHTX))
            ry = dz(pad.get_axis(pygame.CONTROLLER_AXIS_RIGHTY))
            # SDL: down is positive. XInput: up is positive. Invert Y.
            virtual.left_joystick(x_value=lx, y_value=-ly if ly != -32768 else 32767)
            virtual.right_joystick(x_value=rx, y_value=-ry if ry != -32768 else 32767)

            virtual.left_trigger(
                value=pad.get_axis(pygame.CONTROLLER_AXIS_TRIGGERLEFT) * 255 // 32767)
            virtual.right_trigger(
                value=pad.get_axis(pygame.CONTROLLER_AXIS_TRIGGERRIGHT) * 255 // 32767)

            virtual.update()
            time.sleep(0.004)  # ~250 Hz
    except KeyboardInterrupt:
        print("Stopped.")


if __name__ == "__main__":
    main()

