# #030 If you lock your car (arms-race format)

Format: NEW arms-race ladder (Demir 12-08 "2 video dene"). You build, the masked Pixel car thief beats it, next layer. 6 rounds, ~80 s. Overhead 3/4 scenes (driveway, house, street). Defensive framing only: no step-by-step theft detail, every attack stays at headline level. Honest ending ("really hard to steal").

## Hook
| # | Mechanism | VO | On-screen | Frame 0 | Stop | Gap | Self | Spec | Orig | =25 | + / - |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | If you X (arms race) | "If you lock your car, a thief just breaks the window and starts it with two wires." | IF YOU LOCK YOUR CAR | Overhead driveway: Prof locks the car, the masked thief taps the window, sparks under the dash | 5 | 4 | 5 | 4 | 4 | 22 | + every driver / - must stay non-instructional |
| 2 | Hidden fact | "Your car key whispers a secret code every time you start the car." | YOUR KEY HAS A SECRET | Key x-ray, chip glows | 3 | 4 | 4 | 3 | 3 | 17 | + curious / - slow start |
| 3 | You story | "Your key is on the hook by your front door. Your car is already gone." | KEY HOME. CAR GONE. | Night driveway, empty spot | 4 | 4 | 5 | 3 | 4 | 20 | + scary / - jumps to round 3 |
Chosen: #1 (22/25, deliverability 5/5). #3 becomes the relay beat and the CTA. Opus hook gate: PASS (12-08).

## Facts (checked)
- Hot-wiring older cars; immobilizers: a transponder chip in the key sends a code, and the engine computer will not start without it (standard immobilizer design).
- Fixed-code remotes can be recorded and replayed; rolling (hopping) codes change on every press so an old code is rejected.
- Relay attack on keyless (passive entry) cars: two devices extend the fob's signal from inside the house to the car. Defences: fobs that sleep when motionless; ultra-wideband (UWB) keys measure time of flight, so a relayed signal arrives late and the car knows the key is too far (patents US8930045, vendor docs). VO says "some newer cars".
- Towing: alarms with tilt sensors; GPS trackers.
- CAN injection (2023, Toyota RAV4, Ian Tabor / Ken Tindell): thieves reached the car's network via the headlight wiring and sent fake "key valid" messages. Proposed fix: cryptographically authenticated messages. VO frames it as "you make every message carry a secret signature".
Sources: https://www.theregister.com/2023/04/06/can_injection_attack_car_theft · https://patents.google.com/patent/US8930045 · https://vicone-origin.trendmicro.com/blog/from-key-fob-to-uwb-explaining-and-securing-ultra-wideband-in-vehicles

## VO (final, Opus-written)
If you lock your car, a thief just breaks the window and starts it with two wires. So you put a tiny chip in the key. The engine won't start unless it hears the chip's secret code. So the thief stops breaking in. He records the signal from your remote and plays it back later. However, you make the code change every time you press the button. An old code opens nothing. So the thief goes after keyless cars. One partner stands by your front door and passes your key's signal to a partner at the car. To stop this, the key goes to sleep when it isn't moving. And some newer cars time the signal. Radio moves at the speed of light, so a passed-along signal arrives a tiny bit late, and the car knows the key is too far away. Now the thief gives up on the key. He just tows the car away. So you add a tilt sensor that sets off the alarm, and a GPS tracker that shows where it went. Before giving up, he tries one last thing. He pulls off a headlight and taps the wires behind it to send fake key messages. So you make every message carry a secret signature, and the fakes get ignored. And with this, you have a car that's really hard to steal. Send this to the friend who leaves the key by the front door.
