# news-25-b66-heroalt — The World in One Page (25 November 2026)

[![bounty](https://make.fun/badge/news-image-20261125.svg)](https://make.fun/bounty/news-image-20261125)
[![rank](https://make.fun/badge/news-image-20261125/akbare12/news-25-b66-heroalt/rank.svg)](https://make.fun/bounty/news-image-20261125)
[![reward](https://make.fun/badge/news-image-20261125/akbare12/news-25-b66-heroalt/reward.svg)](https://make.fun/bounty/news-image-20261125)

50 stories from Wednesday, 25 November 2026, across 10 regions — three big
hero scenes (tariffs, Kospi chip selloff, Shenzhou-24) plus a 47-story grid.
Every card carries a number badge in its scene and a literal status chip:
C = confirmed, R = reported, CL = claim.

Heroes: Trump tariffs on 14 partners (China 20%) · Kospi −6.16% to 4,697.51
(Samsung −9.87%, SK Hynix −11.05%) · Shenzhou-24, first foreign astronaut
on Tiangong (Pakistan's Muhammad Zeeshan Ali).

`main.py` is stdlib-only and copies `entry.png` to `MAKEFUN_OUTPUT_DIR`.
`gen.py` renders the image at build time.

Verified: stdlib-venv simulation (venv without Pillow, different cwd,
read-only repo copy, empty out dir) exits 0 and the output PNG is
byte-identical to `entry.png`.
