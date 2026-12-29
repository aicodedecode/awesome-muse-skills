# Self review (read the diff line by line)

- Does it do exactly this task and nothing else?
- Null, empty, very long and invalid input handled?
- Loading and error states visible to the user?
- Survives rotation and leaving the screen mid-load?
- Fast double tap creates no duplicate?
- New screen reachable from navigation, new class wired in DI, new permission in the manifest?
- Test fails if the new code is removed?
