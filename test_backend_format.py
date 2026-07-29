from backend.format import HBCAnimHeader, HBCAnimTrack

header = HBCAnimHeader()


header.fps = 30

header.duration = 12

header.track_count = 1


track = HBCAnimTrack()


track.target = "EYE_LID_TOP"

track.property = "position"

track.key_count = 3


print(header)

print(track)
