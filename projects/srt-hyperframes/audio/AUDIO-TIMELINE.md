# Audio timeline · GSAP timestamps

All positions are absolute milliseconds from video start. Scene-local GSAP offsets are resolved from index.html. WAV attacks begin at the animation event; clicks are 40ms with a sub-ms attack. Counter ticks span the actual counter tween. Decorative cursor travel, exit fades and background rings are listed in JSON without extra repeated sounds.

BGM: assets/sfx/bgm.wav · 0–40,000ms · gain −19dB. SFX: −6 to −4.5dB gain; source peaks −0.18dBFS. Final oversampled ceiling −2dBFS, no automatic makeup.

| Timestamp (ms) | SFX | Animation / target | Gain (dB) |
|---:|---|---|---:|
| 150 | paper | Paper card arrival: `#hook-calendar` | -6 |
| 450 | paper | Paper card arrival: `#hook-note` | -6 |
| 1800 | pop | Title / logo / control arrival: `#hook-payoff` | -6 |
| 2050 | paper | Paper card arrival: `#hook-warning` | -6 |
| 4500 | whoosh | Zoom-blur cross dissolve: `#hook-canvas` | -6 |
| 4620 | pop | Title / logo / control arrival: `#brand-mark` | -6 |
| 4850 | pop | Pill / form / staggered row arrival: `#brand-pill1` | -6 |
| 4930 | pop | Pill / form / staggered row arrival: `#brand-pill2` | -6 |
| 5010 | pop | Pill / form / staggered row arrival: `#brand-pill3` | -6 |
| 5090 | pop | Pill / form / staggered row arrival: `#brand-pill4` | -6 |
| 5100 | pop | Title / logo / control arrival: `#brand-entry` | -6 |
| 7000 | click | Cursor click: `#brand-nav` | -4.5 |
| 8000 | whoosh | Zoom-blur cross dissolve: `#brand-canvas` | -6 |
| 8300 | pop | Pill / form / staggered row arrival: `#register-f1` | -6 |
| 8650 | pop | Pill / form / staggered row arrival: `#register-f2` | -6 |
| 9000 | pop | Pill / form / staggered row arrival: `#register-f3` | -6 |
| 10050 | click | Cursor click: `#register-month` | -4.5 |
| 12500 | paper | UI panel arrival: `#register-calc` | -6 |
| 13300 | click | Cursor click: `#register-amount` | -4.5 |
| 13450 | pop | Counter tick: `counter-value` | -6 |
| 13600 | pop | Counter tick: `counter-value` | -6 |
| 13750 | pop | Counter tick: `counter-value` | -6 |
| 13900 | pop | Counter tick: `counter-value` | -6 |
| 14050 | pop | Counter tick: `counter-value` | -6 |
| 14200 | pop | Counter tick: `counter-value` | -6 |
| 14350 | pop | Counter tick: `counter-value` | -6 |
| 14500 | pop | Counter tick: `counter-value` | -6 |
| 16100 | pop | Title / logo / control arrival: `#register-sendrow` | -6 |
| 17000 | click | Cursor click: `#register-send` | -4.5 |
| 17250 | ting | Success badge / toast: `#register-loaded` | -4.5 |
| 19000 | whoosh | Zoom-blur cross dissolve: `#register-canvas` | -6 |
| 19250 | pop | Title / logo / control arrival: `#repay-history` | -6 |
| 21100 | click | Cursor click: `#repay-open` | -4.5 |
| 22000 | paper | UI panel arrival: `#repay-qr` | -6 |
| 23550 | click | Cursor click: `#repay-copy` | -4.5 |
| 23650 | ting | Success badge / toast: `#repay-copied` | -4.5 |
| 26500 | paper | UI panel arrival: `#repay-bill` | -6 |
| 28300 | click | Cursor click: `#repay-send` | -4.5 |
| 28500 | pop | Bill submitted badge: `#repay-status` | -6 |
| 28650 | pop | Title / logo / control arrival: `#repay-accounting` | -6 |
| 28650 | ting | Success badge / toast: `#repay-unlock` | -4.5 |
| 31000 | whoosh | Zoom-blur cross dissolve: `#repay-canvas` | -6 |
| 31150 | paper | UI panel arrival: `#rules-left` | -6 |
| 31220 | paper | UI panel arrival: `#rules-right` | -6 |
| 31500 | pop | Pill / form / staggered row arrival: `#rules-row0` | -6 |
| 31550 | pop | Pill / form / staggered row arrival: `#rules-row1` | -6 |
| 31550 | pop | Pill / form / staggered row arrival: `#rules-note1` | -6 |
| 31600 | pop | Pill / form / staggered row arrival: `#rules-row2` | -6 |
| 31650 | pop | Pill / form / staggered row arrival: `#rules-row3` | -6 |
| 31700 | pop | Pill / form / staggered row arrival: `#rules-row4` | -6 |
| 31750 | pop | Pill / form / staggered row arrival: `#rules-note2` | -6 |
| 31950 | pop | Pill / form / staggered row arrival: `#rules-note3` | -6 |
| 36000 | whoosh | Zoom-blur cross dissolve: `#rules-canvas` | -6 |
| 36150 | pop | Title / logo / control arrival: `#outro-mark` | -6 |
| 36350 | pop | Title / logo / control arrival: `#outro-line1` | -6 |
| 36550 | pop | Title / logo / control arrival: `#outro-line2` | -6 |
| 36800 | pop | Title / logo / control arrival: `#outro-cta` | -6 |
| 37000 | pop | Title / logo / control arrival: `#outro-credit` | -6 |

## All visual tween starts

| Start (ms) | Duration (ms) | Scene | Target |
|---:|---:|---|---|
| 0 | 550 | hook | `#hook-title` |
| 150 | 650 | hook | `#hook-calendar` |
| 450 | 500 | hook | `#hook-note` |
| 1800 | 550 | hook | `#hook-payoff` |
| 2050 | 500 | hook | `#hook-warning` |
| 4500 | 350 | hook | `#hook-canvas` |
| 4500 | 350 | brand | `#brand-canvas` |
| 4620 | 550 | brand | `#brand-mark` |
| 4650 | 1600 | brand | `#brand-ring-a` |
| 4850 | 500 | brand | `#brand-pill1` |
| 4930 | 500 | brand | `#brand-pill2` |
| 5000 | 1600 | brand | `#brand-ring-b` |
| 5010 | 500 | brand | `#brand-pill3` |
| 5090 | 500 | brand | `#brand-pill4` |
| 5100 | 500 | brand | `#brand-entry` |
| 5500 | 2200 | brand | `#brand-pill1` |
| 5500 | 2200 | brand | `#brand-pill2` |
| 5500 | 2200 | brand | `#brand-pill3` |
| 5500 | 2200 | brand | `#brand-pill4` |
| 6100 | 200 | brand | `#brand-cursor` |
| 6300 | 550 | brand | `#brand-cursor` |
| 7000 | 150 | brand | `#brand-nav` |
| 7000 | 450 | brand | `#brand-ring` |
| 8000 | 350 | brand | `#brand-canvas` |
| 8000 | 350 | register | `#register-canvas` |
| 8300 | 500 | register | `#register-f1` |
| 8650 | 500 | register | `#register-f2` |
| 9000 | 500 | register | `#register-f3` |
| 9000 | 200 | register | `#register-cursor` |
| 9400 | 550 | register | `#register-cursor` |
| 10050 | 150 | register | `#register-month` |
| 10050 | 450 | register | `#register-ring` |
| 12150 | 300 | register | `#register-form` |
| 12500 | 400 | register | `#register-calc` |
| 12650 | 550 | register | `#register-cursor` |
| 13300 | 150 | register | `#register-amount` |
| 13300 | 450 | register | `#register-ring` |
| 13300 | 150 | register | `#register-amount` |
| 13300 | 1250 | register | `counter-value` |
| 16100 | 350 | register | `#register-sendrow` |
| 16300 | 550 | register | `#register-cursor` |
| 17000 | 150 | register | `#register-send` |
| 17000 | 450 | register | `#register-ring` |
| 17250 | 360 | register | `#register-loaded` |
| 19000 | 350 | register | `#register-canvas` |
| 19000 | 350 | repay | `#repay-canvas` |
| 19250 | 400 | repay | `#repay-history` |
| 19500 | 2100 | repay | `#repay-alert` |
| 19800 | 200 | repay | `#repay-cursor` |
| 20350 | 550 | repay | `#repay-cursor` |
| 21100 | 150 | repay | `#repay-open` |
| 21100 | 450 | repay | `#repay-ring` |
| 21700 | 250 | repay | `#repay-history` |
| 22000 | 500 | repay | `#repay-qr` |
| 22850 | 550 | repay | `#repay-cursor` |
| 23550 | 150 | repay | `#repay-copy` |
| 23550 | 450 | repay | `#repay-ring` |
| 23650 | 300 | repay | `#repay-copied` |
| 25800 | 250 | repay | `#repay-copied` |
| 26200 | 300 | repay | `#repay-qr` |
| 26500 | 450 | repay | `#repay-bill` |
| 27550 | 550 | repay | `#repay-cursor` |
| 28300 | 150 | repay | `#repay-send` |
| 28300 | 450 | repay | `#repay-ring` |
| 28500 | 360 | repay | `#repay-status` |
| 28650 | 300 | repay | `#repay-accounting` |
| 28650 | 400 | repay | `#repay-unlock` |
| 29100 | 200 | repay | `#repay-cursor` |
| 31000 | 350 | repay | `#repay-canvas` |
| 31000 | 350 | rules | `#rules-canvas` |
| 31150 | 500 | rules | `#rules-left` |
| 31220 | 500 | rules | `#rules-right` |
| 31500 | 400 | rules | `#rules-row0` |
| 31550 | 400 | rules | `#rules-row1` |
| 31550 | 400 | rules | `#rules-note1` |
| 31600 | 400 | rules | `#rules-row2` |
| 31650 | 400 | rules | `#rules-row3` |
| 31700 | 400 | rules | `#rules-row4` |
| 31750 | 400 | rules | `#rules-note2` |
| 31950 | 400 | rules | `#rules-note3` |
| 36000 | 350 | rules | `#rules-canvas` |
| 36000 | 350 | outro | `#outro-canvas` |
| 36000 | 700 | outro | `#outro-backdrop` |
| 36150 | 500 | outro | `#outro-mark` |
| 36350 | 500 | outro | `#outro-line1` |
| 36550 | 500 | outro | `#outro-line2` |
| 36800 | 500 | outro | `#outro-cta` |
| 37000 | 400 | outro | `#outro-credit` |
