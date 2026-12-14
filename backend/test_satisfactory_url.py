#Self-check for the Satisfactory map URL builder, run with python3 test_satisfactory_url.py
import base64
import struct
from recipes import satisfactory_map_url

#10 percent is the 10x space elevator gain case
url = satisfactory_map_url("My Server", 10)
assert url == ("/Game/FactoryGame/Map/GameLevel01/Persistent_Level"
               "?sessionName=My Server"
               "?gameModeSettings=FG.GameMode.SpacePartsCostMultiplier=DgAAAAQAAAAKAAAA"), url

#The encoded payload is type 14, size 4 and the percent value, the game rejects anything else
payload = base64.b64decode(url.rsplit("=", 1)[-1])
assert struct.unpack("<iii", payload) == (14, 4, 10), payload

#Default leaves the container without a command so the image boots normally
assert satisfactory_map_url("x", "") is None
assert satisfactory_map_url("x", None) is None
assert satisfactory_map_url("x", 0) is None
assert satisfactory_map_url("x", "abc") is None

#A question mark in the name would cut the URL options short
assert "?" not in satisfactory_map_url("a?b", 10).split("?sessionName=")[1].split("?")[0]

print("satisfactory_map_url ok")
