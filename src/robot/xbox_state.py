import pygame
import time


class XboxState:
    JOYSTICK_DRIFT = 0.18

    AXIS_LEFT_X = 0
    AXIS_LEFT_Y = 1
    AXIS_RIGHT_X = 2
    AXIS_RIGHT_Y = 3
    AXIS_LEFT_TRIGGER = 4
    AXIS_RIGHT_TRIGGER = 5

    BUTTON_A = 0
    BUTTON_B = 1
    BUTTON_X = 2
    BUTTON_Y = 3
    BUTTON_VIEW = 4  #  left middle button
    BUTTON_XBOX = 5  #  center middle button
    BUTTON_MENU = 6  #  right middle button
    BUTTON_LEFT_JOYSTICK = 7
    BUTTON_RIGHT_JOYSTICK = 8
    BUTTON_LEFT_BUMPER = 9
    BUTTON_RIGHT_BUMPER = 10
    BUTTON_FORWARD = 11
    BUTTON_BACKWARD = 12
    BUTTON_LEFT = 13
    BUTTON_RIGHT = 14
    BUTTON_SHARE = 15

    def __init__(self):
        self.axis_value = [0.0, 0.0, 0.0, 0.0, -1.0, -1.0]
        self.button_down_at = [0] * 16
        pass

    def show_value_string(self, value):
        return "{:6.2f}".format(value)

    def state_string(self, extra_string=None):
        s = ""
        s = s + self.show_value_string(self.left_x())
        s = s + self.show_value_string(self.left_y())
        s = s + self.show_value_string(self.right_x())
        s = s + self.show_value_string(self.right_y())
        s = s + self.show_value_string(self.left_trigger())
        s = s + self.show_value_string(self.right_trigger())
        if extra_string is not None:
            s = s + " " + extra_string

        for button in range(16):
            down_seconds = self.button_down_seconds(button)

            if down_seconds > 0:
                s += f" button{button:3d} down: {down_seconds:4.2f} seconds"

        return s

    def print_state_string(self, extra_string=None):
        print(self.state_string(extra_string))

    def event_button(self, button):
        return button

    def event_axis_motion(self, axis, value):
        self.axis_value[axis] = value

    def event_hat_motion(self, hat, value):
        self.axis_value[hat] = value

    def event_unprocessed(self, event):
        print("Unprocessed event", event)

    def event_debugging(self, event):
        print(self.state_string())

    def event_axis_value(self, value):
        if isinstance(value, tuple):
            return value

        if abs(value) < XboxState.JOYSTICK_DRIFT:
            return 0.0

        return round(value, 2)

    def event(self, event, debugging=False):
        if event.type == pygame.JOYBUTTONUP:
            self.button_down_at[self.event_button(event.button)] = 0
        elif event.type == pygame.JOYBUTTONDOWN:
            self.button_down_at[self.event_button(event.button)] = time.perf_counter()
        elif event.type == pygame.JOYAXISMOTION:
            self.event_axis_motion(event.axis, self.event_axis_value(event.value))
        elif event.type == pygame.JOYHATMOTION:
            self.event_hat_motion(event.hat, self.event_axis_value(event.value))
        else:
            self.event_unprocessed(event)

        if debugging:
            self.event_debugging(event)

    def dictionary(self, turn_sensitivity=0.5, debugging=False):
        d = {}
        d["left_x"] = self.left_x()
        d["left_y"] = self.left_y()
        d["right_x"] = self.right_x()
        d["right_y"] = self.right_y()
        d["left_trigger"] = self.left_trigger()
        d["right_trigger"] = self.right_trigger()

        for button in range(16):
            d[str(button)] = self.button_down_milliseconds(button)

        d["a_button"] = self.button_down_milliseconds(0)
        d["b_button"] = self.button_down_milliseconds(1)
        d["x_button"] = self.button_down_milliseconds(2)
        d["y_button"] = self.button_down_milliseconds(3)
        d["view_button"] = self.button_down_milliseconds(4)
        d["xbox_button"] = self.button_down_milliseconds(5)
        d["menu_button"] = self.button_down_milliseconds(6)
        d["left_joystick_button"] = self.button_down_milliseconds(7)
        d["right_joystick_button"] = self.button_down_milliseconds(8)
        d["left_bumper"] = self.button_down_milliseconds(9)
        d["right_bumper"] = self.button_down_milliseconds(10)
        d["d_pad_up"] = self.button_down_milliseconds(11)
        d["d_pad_down"] = self.button_down_milliseconds(12)
        d["d_pad_left"] = self.button_down_milliseconds(13)
        d["d_pad_right"] = self.button_down_milliseconds(14)
        d["share_button"] = self.button_down_milliseconds(15)

        d["track_speeds"] = self.track_speeds(turn_sensitivity)

        if debugging:
            print(d)

        return d

    def left_x(self):
        return self.axis_value[0]

    def left_y(self):
        return self.axis_value[1]

    def left_axis(self):
        return self.left_x(), self.left_y()

    def right_x(self):
        return self.axis_value[2]

    def right_y(self):
        return self.axis_value[3]

    def right_axis(self):
        return self.right_x(), self.right_y()

    def adjusted_trigger_value(self, value):
        return round((value + 1.0) / 2.0, 2)

    def left_trigger(self):
        return self.adjusted_trigger_value(self.axis_value[4])

    def right_trigger(self):
        return self.adjusted_trigger_value(self.axis_value[5])

    def left_trigger_raw(self):
        return self.axis_value[4]

    def right_trigger_raw(self):
        return self.axis_value[5]

    def button_down_seconds(self, button):
        if self.button_down_at[button] <= 0:
            return 0

        return time.perf_counter() - self.button_down_at[button]

    def button_down_milliseconds(self, button):
        return int(self.button_down_seconds(button) * 1000.0)

    def track_speeds(self, turn_sensitivity=0.5):
        x = self.left_x()
        y = self.left_y()

        x = -x * turn_sensitivity

        left = y + x
        right = y - x

        max_val = max(abs(left), abs(right), 1.0)
        left /= max_val
        right /= max_val

        left_speed = -round(left * 100)
        right_speed = -round(right * 100)

        return int(left_speed), int(right_speed)
