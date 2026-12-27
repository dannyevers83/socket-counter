from socket_counter import count_per_room, find_problems

def test_count_per_room():
    sockets = [
        {"room_number": "0.01", "room_name": "office"},
        {"room_number": "0.01", "room_name": "office"},
        {"room_number": "", "room_name": ""},
    ]
    assert count_per_room(sockets) == {"0.01 office": 2, "No room": 1}

def test_no_problems():
    sockets = [
        {"element_id": "1", "room_number": "0.01", "elevation_mm": "300"},
    ]
    assert find_problems(sockets) == []

def test_no_room():
    sockets = [
        {"element_id": "1", "room_number": "", "elevation_mm": "300"},
    ]
    assert find_problems(sockets) == ["1: no room"]

def test_no_height():
    sockets = [
        {"element_id": "1", "room_number": "0.01", "elevation_mm": ""},
    ]
    assert find_problems(sockets) == ["1: no height"]

def test_height_is_not_a_number():
    sockets = [
        {"element_id": "1", "room_number": "0.01", "elevation_mm": "300mm"},
    ]
    assert find_problems(sockets) == ["1: height is not a number: 300mm"]

def test_height_is_negative():
    sockets = [
        {"element_id": "1", "room_number": "0.01", "elevation_mm": "-50"},
    ]
    assert find_problems(sockets) == ["1: height must be above 0: -50"]

def test_height_is_zero():
    sockets = [
        {"element_id": "1", "room_number": "0.01", "elevation_mm": "0"},
    ]
    assert find_problems(sockets) == ["1: height must be above 0: 0"]

def test_height_is_above_zero():
    sockets = [
        {"element_id": "1", "room_number": "0.01", "elevation_mm": "1"},
    ]
    assert find_problems(sockets) == []

def test_2_problems():
    sockets = [
        {"element_id": "1", "room_number": "", "elevation_mm": ""},
    ]
    assert find_problems(sockets) == ["1: no room", "1: no height"]