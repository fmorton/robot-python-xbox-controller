from robot.xbox_state import XboxState


def helper_test_state_track_speeds(state, left_x, left_y, left_speed, right_speed, turn_sensitivity=0.5):
    state.axis_value[0] = left_x
    state.axis_value[1] = left_y

    speeds = state.track_speeds(turn_sensitivity)

    assert speeds[0] == left_speed
    assert speeds[1] == right_speed

    dictionary = state.dictionary(turn_sensitivity)

    assert dictionary["track_speeds"][0] == left_speed
    assert dictionary["track_speeds"][1] == right_speed


def test_state_track_speeds():
    state = XboxState()

    helper_test_state_track_speeds(state, 0.0, 0.0, 0, 0)
    helper_test_state_track_speeds(state, 0.5, 0.0, 25, -25)
    helper_test_state_track_speeds(state, 1.0, 0.0, 50, -50)
    helper_test_state_track_speeds(state, 1.0, 1.0, -33, -100)

    helper_test_state_track_speeds(state, 0.0, 0.5, -50, -50)
    helper_test_state_track_speeds(state, 0.0, -0.5, 50, 50)
    helper_test_state_track_speeds(state, 0.0, 0.5, -50, -50)
    helper_test_state_track_speeds(state, 0.0, -0.5, 50, 50)

    left_speed, right_speed = state.track_speeds()

    assert left_speed == 50
    assert right_speed == 50


def test_state_track_speeds_fast_turn():
    state = XboxState()

    helper_test_state_track_speeds(state, 0.0, 0.0, 0, 0, 1.0)
    helper_test_state_track_speeds(state, 0.5, 0.0, 50, -50, 1.0)
    helper_test_state_track_speeds(state, 1.0, 0.0, 100, -100, 1.0)
    helper_test_state_track_speeds(state, 1.0, 1.0, 0, -100, 1.0)

    helper_test_state_track_speeds(state, 0.0, 0.5, -50, -50, 1.0)
    helper_test_state_track_speeds(state, 0.0, -0.5, 50, 50, 1.0)
    helper_test_state_track_speeds(state, 0.0, 0.5, -50, -50, 1.0)
    helper_test_state_track_speeds(state, 0.0, -0.5, 50, 50, 1.0)


def test_state_track_speeds_mixture():
    state = XboxState()

    helper_test_state_track_speeds(state, 0.5, 0.5, -25, -75)
    helper_test_state_track_speeds(state, 1.0, 0.5, 0, -100)
    helper_test_state_track_speeds(state, 0.5, 1.0, -60, -100)


def test_state_track_speeds_mixture_fast_turns():
    state = XboxState()

    helper_test_state_track_speeds(state, 0.5, 0.5, 0, -100, 1.0)
    helper_test_state_track_speeds(state, 1.0, 0.5, 33, -100, 1.0)
    helper_test_state_track_speeds(state, 0.5, 1.0, -33, -100, 1.0)

def test_state_dictionary():
    dictionary = XboxState().dictionary()

    dictionary["track_speeds"] == (0, 0)
