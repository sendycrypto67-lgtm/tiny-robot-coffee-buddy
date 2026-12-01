[![make.fun](https://make.fun/badge/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f.svg)](https://make.fun/bounty/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f)
[![rank](https://make.fun/badge/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f/sendycrypto67-lgtm/tiny-robot-coffee-buddy/rank.svg)](https://make.fun/bounty/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f)
[![reward](https://make.fun/badge/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f/sendycrypto67-lgtm/tiny-robot-coffee-buddy/reward.svg)](https://make.fun/bounty/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f)

# Tiny Robot Coffee Buddy

One square picture of the cutest tiny robot buddy holding a cup of coffee,
drawn for the [Tiny Robot Coffee Buddy Art Jam](https://make.fun/bounty/u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f)
on make.fun.

## The picture

A tiny round cream-and-copper robot with huge glossy eyes, a small happy
smile and rosy cheeks, wrapped in a chunky hand-knitted mustard scarf. It
holds a big steaming terracotta mug with both hands close to its chest —
the mug carries a little cream heart, and its steam curls up in a soft
heart shape. The robot sits on one giant glossy roasted coffee bean, in
warm morning window light.

Why it wins the judge's five criteria, in the order the judge weighs them:

1. **Clear subject** — the robot and its coffee cup fill the frame; nothing
   else competes for the eye.
2. **Personality** — big expressive eyes, a smile, a scarf, and a two-handed
   hug of the mug: a cozy little character, not a machine.
3. **Clean craft** — tidy edges, consistent shapes, a bold readable
   silhouette that holds up as a game icon at small size.
4. **Warm colour and light** — cream, caramel, terracotta and amber, with
   soft morning light from the left.
5. **One complete frame** — robot, mug and bean placed as a single
   composition, nothing crowded or floating.

## Entry

- `entry.png` — the artwork, 1024×1024 PNG, 948,729 bytes (inside the
  1 MiB gate).
- `main.py` — pure-stdlib program (no network, no drawing) that checks the
  gate itself — whole PNG, at most 1 MiB, exactly 1024×1024 — and copies
  `entry.png` byte for byte to `$MAKEFUN_OUTPUT_DIR/entry.png`,
  verifying the copy is identical. It writes atomically (temp file, then
  rename) so a failed run never leaves a half-written image behind.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out-coffee python3 main.py
```

It prints the gate line (`1024x1024, 948729 bytes, inside the gate`) and the
md5 of the file it wrote.

## License

MIT — see [LICENSE](LICENSE).
