# The memory test, table by table

The robot walked for 47.5 minutes past 40 tables, round after round, and then answered from memory. Every table stop we asked about is below, with the question, the correct answer and what each setup said. The upper picture shows X2 at the table in our MuJoCo scene ([`walk/stops.py`](walk/stops.py)). The lower one is what its head camera saw at that moment (the carpet was patterned in the test, the upper pictures have a calmer one). The models only got head-camera pictures, one every 2 seconds. Back to the [README](README.md).

| Setup | What was on the table | Which table had the object |
|---|---|---|
| Normal Qwen4 | 104.3 / 106 | 27 / 31 |
| LastKV | 43.2 / 106 | 10 / 31 |
| LastKV, sharing off | 105.7 / 106 | 27 / 31 |

- ✅ named, ❌ not named. The order is not checked, and near names count ("plate" for the bowl, "glass" for the cup).
- *Not scored*: one-off objects, and objects partly cut off in the picture. For "which table", only the table number is scored, not the time.
- At a few stops a big object hides the number on the sign, fully at [table 12](#table-12) (31:17) and [table 26](#table-26) (33:25).
- ↪ all three things in the wrong answer were on this same table, but on another visit.

Made by [`table_list.py`](table_list.py) from [`results/`](results).

**Go to table** [1](#table-1) · [2](#table-2) · [3](#table-3) · [4](#table-4) · [5](#table-5) · [6](#table-6) · [7](#table-7) · [8](#table-8) · [9](#table-9) · [10](#table-10) · [11](#table-11) · [12](#table-12) · [13](#table-13) · [14](#table-14) · [15](#table-15) · [16](#table-16) · [17](#table-17) · [18](#table-18) · [19](#table-19) · [20](#table-20) · [21](#table-21) · [22](#table-22) · [23](#table-23) · [24](#table-24) · [25](#table-25) · [26](#table-26) · [27](#table-27) · [28](#table-28) · [29](#table-29) · [30](#table-30) · [31](#table-31) · [32](#table-32) · [33](#table-33) · [34](#table-34) · [35](#table-35) · [36](#table-36) · [37](#table-37) · [38](#table-38) · [39](#table-39) · [40](#table-40)

## Table 1

| X2 at the table, and what it saw | Question | Normal Qwen4 | LastKV | LastKV, sharing off |
|---|---|---|---|---|
| <img src="pictures/stops/00178.jpg" width="300" alt="X2 at table 1, 5:57"><br><img src="data/walk46/f/00178.jpg" width="300" alt="Head camera at table 1, 5:57"><br>5:57 | At 5:57 you stood at table 1. Which three things were on it at that time, left to right?<br>**Correct:** apple, bread, sponge *(not scored)* | apple, bread, sponge<br>✅ apple<br>✅ bread | mango, bread, book<br>❌ apple<br>✅ bread | apple, bread, sponge<br>✅ apple<br>✅ bread |
| <img src="pictures/stops/00715.jpg" width="300" alt="X2 at table 1, 23:50"><br><img src="data/walk46/f/00715.jpg" width="300" alt="Head camera at table 1, 23:50"><br>23:50 | At 23:50 you stood at table 1. Which three things were on it at that time, left to right?<br>**Correct:** fork, bowl, garlic | fork, plate, garlic<br>✅ fork<br>✅ bowl<br>✅ garlic | fork, plate, garlic<br>✅ fork<br>✅ bowl<br>✅ garlic | fork, plate, garlic<br>✅ fork<br>✅ bowl<br>✅ garlic |
| <img src="pictures/stops/01253.jpg" width="300" alt="X2 at table 1, 41:47"><br><img src="data/walk46/f/01253.jpg" width="300" alt="Head camera at table 1, 41:47"><br>41:47 | At 41:47 you stood at table 1. Which three things were on it at that time, left to right?<br>**Correct:** eggplant, cucumber, cheese *(not scored)* | eggplant, cucumber, cheese<br>✅ eggplant<br>✅ cucumber | eggplant, cheese, spoon<br>✅ eggplant<br>❌ cucumber | eggplant, cucumber, cheese<br>✅ eggplant<br>✅ cucumber |

## Table 2

| X2 at the table, and what it saw | Question | Normal Qwen4 | LastKV | LastKV, sharing off |
|---|---|---|---|---|
| <img src="pictures/stops/00005.jpg" width="300" alt="X2 at table 2, 0:10"><br><img src="data/walk46/f/00005.jpg" width="300" alt="Head camera at table 2, 0:10"><br>0:10 | At 0:10 you stood at table 2. Which three things were on it at that time, left to right?<br>**Correct:** cheese, a roll of purple tape *(not scored)*, garlic | cheese, tape, garlic<br>✅ cheese<br>✅ garlic | cheese, tape, garlic<br>✅ cheese<br>✅ garlic | cheese, tape, garlic<br>✅ cheese<br>✅ garlic |
|  | At one point you saw a roll of purple tape. What number was on that table's sign, and at what time did you see it?<br>**Correct:** table 2, 0:10 | 2, 0:09<br>✅ table 2 | 2, 0:09<br>✅ table 2 | 2, 0:09<br>✅ table 2 |
| <img src="pictures/stops/00363.jpg" width="300" alt="X2 at table 2, 12:07"><br><img src="data/walk46/f/00363.jpg" width="300" alt="Head camera at table 2, 12:07"><br>12:07 | At one point you saw a pink donut. What number was on that table's sign, and at what time did you see it?<br>**Correct:** table 2, 12:07 | 2, 12:07<br>✅ table 2 | 11, 1:59<br>❌ table 2 | 2, 12:07<br>✅ table 2 |
| <img src="pictures/stops/00540.jpg" width="300" alt="X2 at table 2, 18:01"><br><img src="data/walk46/f/00540.jpg" width="300" alt="Head camera at table 2, 18:01"><br>18:01 | At 18:01 you stood at table 2. Which three things were on it at that time, left to right?<br>**Correct:** bread, cucumber, apple | bread, cucumber, apple<br>✅ bread<br>✅ cucumber<br>✅ apple | bread, cucumber, apple<br>✅ bread<br>✅ cucumber<br>✅ apple | bread, cucumber, apple<br>✅ bread<br>✅ cucumber<br>✅ apple |
| <img src="pictures/stops/01077.jpg" width="300" alt="X2 at table 2, 35:54"><br><img src="data/walk46/f/01077.jpg" width="300" alt="Head camera at table 2, 35:54"><br>35:54 | At 35:54 you stood at table 2. Which three things were on it at that time, left to right?<br>**Correct:** bowl, a purple desk lamp *(not scored)*, fork | plate, lamp, fork<br>✅ bowl<br>✅ fork | yellow cup, fork, orange<br>❌ bowl<br>✅ fork<br><sub>↪ on this table at 6:05</sub> | plate, lamp, fork<br>✅ bowl<br>✅ fork |
|  | At one point you saw a purple desk lamp. What number was on that table's sign, and at what time did you see it?<br>**Correct:** table 2, 35:54 | 2, 35:53<br>✅ table 2 | 1, 3:55<br>❌ table 2 | 2, 35:53<br>✅ table 2 |

## Table 3

| X2 at the table, and what it saw | Question | Normal Qwen4 | LastKV | LastKV, sharing off |
|---|---|---|---|---|
| <img src="pictures/stops/00367.jpg" width="300" alt="X2 at table 3, 12:15"><br><img src="data/walk46/f/00367.jpg" width="300" alt="Head camera at table 3, 12:15"><br>12:15 | At 12:15 you stood at table 3. Which three things were on it at that time, left to right?<br>**Correct:** broccoli, apple, sponge | broccoli, apple, sponge<br>✅ broccoli<br>✅ apple<br>✅ sponge | sponge, fork, banana<br>❌ broccoli<br>❌ apple<br>✅ sponge<br><sub>↪ on this table at 0:18</sub> | broccoli, apple, sponge<br>✅ broccoli<br>✅ apple<br>✅ sponge |
| <img src="pictures/stops/00899.jpg" width="300" alt="X2 at table 3, 29:58"><br><img src="data/walk46/f/00899.jpg" width="300" alt="Head camera at table 3, 29:58"><br>29:58 | At 29:58 you stood at table 3. Which three things were on it at that time, left to right?<br>**Correct:** sponge, broccoli, garlic | sponge, broccoli, garlic<br>✅ sponge<br>✅ broccoli<br>✅ garlic | sponge, fork, banana<br>✅ sponge<br>❌ broccoli<br>❌ garlic<br><sub>↪ on this table at 0:18</sub> | sponge, broccoli, garlic<br>✅ sponge<br>✅ broccoli<br>✅ garlic |

## Table 4

| X2 at the table, and what it saw | Question | Normal Qwen4 | LastKV | LastKV, sharing off |
|---|---|---|---|---|
| <img src="pictures/stops/00191.jpg" width="300" alt="X2 at table 4, 6:22"><br><img src="data/walk46/f/00191.jpg" width="300" alt="Head camera at table 4, 6:22"><br>6:22 | At 6:22 you stood at table 4. Which three things were on it at that time, left to right?<br>**Correct:** spoon, banana, broccoli | spoon, banana, broccoli<br>✅ spoon<br>✅ banana<br>✅ broccoli | mango, spoon, banana<br>✅ spoon<br>✅ banana<br>❌ broccoli | spoon, banana, broccoli<br>✅ spoon<br>✅ banana<br>✅ broccoli |
| <img src="pictures/stops/00727.jpg" width="300" alt="X2 at table 4, 24:15"><br><img src="data/walk46/f/00727.jpg" width="300" alt="Head camera at table 4, 24:15"><br>24:15 | At 24:15 you stood at table 4. Which three things were on it at that time, left to right?<br>**Correct:** broccoli, apple, bread | broccoli, apple, bread<br>✅ broccoli<br>✅ apple<br>✅ bread | carrot, fork, mango<br>❌ broccoli<br>❌ apple<br>❌ bread<br><sub>↪ on this table at 18:18</sub> | broccoli, apple, bread<br>✅ broccoli<br>✅ apple<br>✅ bread |
| <img src="pictures/stops/01266.jpg" width="300" alt="X2 at table 4, 42:12"><br><img src="data/walk46/f/01266.jpg" width="300" alt="Head camera at table 4, 42:12"><br>42:12 | At 42:12 you stood at table 4. Which three things were on it at that time, left to right?<br>**Correct:** mango, carrot, bowl | mango, carrot, plate<br>✅ mango<br>✅ carrot<br>✅ bowl | carrot, fork, mango<br>✅ mango<br>✅ carrot<br>❌ bowl<br><sub>↪ on this table at 18:18</sub> | mango, carrot, plate<br>✅ mango<br>✅ carrot<br>✅ bowl |

## Table 5

| X2 at the table, and what it saw | Question | Normal Qwen4 | LastKV | LastKV, sharing off |
|---|---|---|---|---|
| <img src="pictures/stops/00017.jpg" width="300" alt="X2 at table 5, 0:35"><br><img src="data/walk46/f/00017.jpg" width="300" alt="Head camera at table 5, 0:35"><br>0:35 | At 0:35 you stood at table 5. Which three things were on it at that time, left to right?<br>**Correct:** broccoli, apple, tomato | broccoli apple tomato<br>✅ broccoli<br>✅ apple<br>✅ tomato | broccoli, apple, tomato<br>✅ broccoli<br>✅ apple<br>✅ tomato | broccoli, apple, tomato<br>✅ broccoli<br>✅ apple<br>✅ tomato |
| <img src="pictures/stops/00553.jpg" width="300" alt="X2 at table 5, 18:27"><br><img src="data/walk46/f/00553.jpg" width="300" alt="Head camera at table 5, 18:27"><br>18:27 | At 18:27 you stood at table 5. Which three things were on it at that time, left to right?<br>**Correct:** eggplant, spoon, orange | eggplant, spoon, orange<br>✅ eggplant<br>✅ spoon<br>✅ orange | eggplant, spoon, orange<br>✅ eggplant<br>✅ spoon<br>✅ orange | eggplant, spoon, orange<br>✅ eggplant<br>✅ spoon<br>✅ orange |
| <img src="pictures/stops/01090.jpg" width="300" alt="X2 at table 5, 36:20"><br><img src="data/walk46/f/01090.jpg" width="300" alt="Head camera at table 5, 36:20"><br>36:20 | At 36:20 you stood at table 5. Which three things were on it at that time, left to right?<br>**Correct:** cheese, carrot, sponge | cheese, carrot, sponge<br>✅ cheese<br>✅ carrot<br>✅ sponge | yellow cup, cucumber, green book<br>❌ cheese<br>❌ carrot<br>❌ sponge | cheese, carrot, sponge<br>✅ cheese<br>✅ carrot<br>✅ sponge |

## Table 6

| X2 at the table, and what it saw | Question | Normal Qwen4 | LastKV | LastKV, sharing off |
|---|---|---|---|---|
| <img src="pictures/stops/00380.jpg" width="300" alt="X2 at table 6, 12:41"><br><img src="data/walk46/f/00380.jpg" width="300" alt="Head camera at table 6, 12:41"><br>12:41 | At 12:41 you stood at table 6. Which three things were on it at that time, left to right?<br>**Correct:** spoon, cucumber, bread *(not scored)* | spoon, cucumber, bread<br>✅ spoon<br>✅ cucumber | orange, spoon, yellow cup<br>✅ spoon<br>❌ cucumber<br><sub>↪ on this table at 0:44</sub> | spoon, cucumber, bread<br>✅ spoon<br>✅ cucumber |
| <img src="pictures/stops/00912.jpg" width="300" alt="X2 at table 6, 30:24"><br><img src="data/walk46/f/00912.jpg" width="300" alt="Head camera at table 6, 30:24"><br>30:24 | At 30:24 you stood at table 6. Which three things were on it at that time, left to right?<br>**Correct:** tomato, mango, cheese | tomato, apple, cheese<br>✅ tomato<br>❌ mango<br>✅ cheese | plate, tomato, apple<br>✅ tomato<br>❌ mango<br>❌ cheese<br><sub>↪ on this table at 6:39</sub> | tomato, mango, cheese<br>✅ tomato<br>✅ mango<br>✅ cheese |
| <img src="pictures/stops/01274.jpg" width="300" alt="X2 at table 6, 42:29"><br><img src="data/walk46/f/01274.jpg" width="300" alt="Head camera at table 6, 42:29"><br>42:29 | At one point you saw a small black set of desk drawers. What number was on that table's sign, and at what time did you see it?<br>**Correct:** table 6, 42:29 | 6, 42:29<br>✅ table 6 | 13, 1:45<br>❌ table 6 | 6, 42:29<br>✅ table 6 |

## Table 7

| X2 at the table, and what it saw | Question | Normal Qwen4 | LastKV | LastKV, sharing off |
|---|---|---|---|---|
| <img src="pictures/stops/00204.jpg" width="300" alt="X2 at table 7, 6:48"><br><img src="data/walk46/f/00204.jpg" width="300" alt="Head camera at table 7, 6:48"><br>6:48 | At 6:48 you stood at table 7. Which three things were on it at that time, left to right?<br>**Correct:** orange, fork, bread | orange, fork, bread<br>✅ orange<br>✅ fork<br>✅ bread | plate, eggplant, mango<br>❌ orange<br>❌ fork<br>❌ bread<br><sub>↪ on this table at 0:52</sub> | orange, fork, bread<br>✅ orange<br>✅ fork<br>✅ bread |
| <img src="pictures/stops/00740.jpg" width="300" alt="X2 at table 7, 24:41"><br><img src="data/walk46/f/00740.jpg" width="300" alt="Head camera at table 7, 24:41"><br>24:41 | At 24:41 you stood at table 7. Which three things were on it at that time, left to right?<br>**Correct:** carrot, a milk carton *(not scored)*, orange | carrot, milk, orange<br>✅ carrot<br>✅ orange | orange, fork, bread<br>❌ carrot<br>✅ orange<br><sub>↪ on this table at 6:48</sub> | carrot, salt shaker, orange<br>✅ carrot<br>✅ orange |
|  | At one point you saw a milk carton. What number was on that table's sign, and at what time did you see it?<br>**Correct:** table 7, 24:41 | 32, 28:25<br>❌ table 7 | 11, 3:11<br>❌ table 7 | 32, 28:23<br>❌ table 7 |
| <img src="pictures/stops/01279.jpg" width="300" alt="X2 at table 7, 42:38"><br><img src="data/walk46/f/01279.jpg" width="300" alt="Head camera at table 7, 42:38"><br>42:38 | At 42:38 you stood at table 7. Which three things were on it at that time, left to right?<br>**Correct:** orange, apple, sponge | orange, apple, sponge<br>✅ orange<br>✅ apple<br>✅ sponge | orange, fork, bread<br>✅ orange<br>❌ apple<br>❌ sponge<br><sub>↪ on this table at 6:48</sub> | orange, apple, sponge<br>✅ orange<br>✅ apple<br>✅ sponge |

## Table 8

| X2 at the table, and what it saw | Question | Normal Qwen4 | LastKV | LastKV, sharing off |
|---|---|---|---|---|
| <img src="pictures/stops/00030.jpg" width="300" alt="X2 at table 8, 1:01"><br><img src="data/walk46/f/00030.jpg" width="300" alt="Head camera at table 8, 1:01"><br>1:01 | At 1:01 you stood at table 8. Which three things were on it at that time, left to right?<br>**Correct:** garlic, fork, carrot | garlic, fork, carrot<br>✅ garlic<br>✅ fork<br>✅ carrot | yellow cup, apple, garlic<br>✅ garlic<br>❌ fork<br>❌ carrot<br><sub>↪ on this table at 30:41</sub> | garlic, fork, carrot<br>✅ garlic<br>✅ fork<br>✅ carrot |
| <img src="pictures/stops/00566.jpg" width="300" alt="X2 at table 8, 18:53"><br><img src="data/walk46/f/00566.jpg" width="300" alt="Head camera at table 8, 18:53"><br>18:53 | At 18:53 you stood at table 8. Which three things were on it at that time, left to right?<br>**Correct:** fork, cucumber, a big blue backpack *(not scored)* | fork, cucumber, backpack<br>✅ fork<br>✅ cucumber | fork, cucumber, eggplant<br>✅ fork<br>✅ cucumber | fork, cucumber, backpack<br>✅ fork<br>✅ cucumber |
| <img src="pictures/stops/01103.jpg" width="300" alt="X2 at table 8, 36:46"><br><img src="data/walk46/f/01103.jpg" width="300" alt="Head camera at table 8, 36:46"><br>36:46 | At 36:46 you stood at table 8. Which three things were on it at that time, left to right?<br>**Correct:** broccoli, tomato, mango | broccoli, tomato, mango<br>✅ broccoli<br>✅ tomato<br>✅ mango | fork, garlic, eggplant<br>❌ broccoli<br>❌ tomato<br>❌ mango | broccoli, tomato, mango<br>✅ broccoli<br>✅ tomato<br>✅ mango |

## Table 9

| X2 at the table, and what it saw | Question | Normal Qwen4 | LastKV | LastKV, sharing off |
|---|---|---|---|---|
| <img src="pictures/stops/00393.jpg" width="300" alt="X2 at table 9, 13:07"><br><img src="data/walk46/f/00393.jpg" width="300" alt="Head camera at table 9, 13:07"><br>13:07 | At 13:07 you stood at table 9. Which three things were on it at that time, left to right?<br>**Correct:** fork, orange, banana | fork, orange, banana<br>✅ fork<br>✅ orange<br>✅ banana | broccoli, banana, apple<br>❌ fork<br>❌ orange<br>✅ banana | fork, orange, banana<br>✅ fork<br>✅ orange<br>✅ banana |
| <img src="pictures/stops/00924.jpg" width="300" alt="X2 at table 9, 30:49"><br><img src="data/walk46/f/00924.jpg" width="300" alt="Head camera at table 9, 30:49"><br>30:49 | At 30:49 you stood at table 9. Which three things were on it at that time, left to right?<br>**Correct:** bread, carrot, banana | bread, carrot, banana<br>✅ bread<br>✅ carrot<br>✅ banana | apple, broccoli, bread<br>✅ bread<br>❌ carrot<br>❌ banana<br><sub>↪ on this table at 1:10</sub> | bread, carrot, banana<br>✅ bread<br>✅ carrot<br>✅ banana |

## Table 10

| X2 at the table, and what it saw | Question | Normal Qwen4 | LastKV | LastKV, sharing off |
|---|---|---|---|---|
| <img src="pictures/stops/00217.jpg" width="300" alt="X2 at table 10, 7:14"><br><img src="data/walk46/f/00217.jpg" width="300" alt="Head camera at table 10, 7:14"><br>7:14 | At 7:14 you stood at table 10. Which three things were on it at that time, left to right?<br>**Correct:** broccoli, sponge, a pink pencil case with dots *(not scored)* | broccoli, sponge, eggplant<br>✅ broccoli<br>✅ sponge | broccoli, sponge, bag of candy<br>✅ broccoli<br>✅ sponge | broccoli, sponge, pink egg carton<br>✅ broccoli<br>✅ sponge |
|  | At one point you saw a pink pencil case with dots. What number was on that table's sign, and at what time did you see it?<br>**Correct:** table 10, 7:14 | 10, 7:13<br>✅ table 10 | 19, 2:07<br>❌ table 10 | 19, 20:31<br>❌ table 10 |
| <img src="pictures/stops/00753.jpg" width="300" alt="X2 at table 10, 25:07"><br><img src="data/walk46/f/00753.jpg" width="300" alt="Head camera at table 10, 25:07"><br>25:07 | At 25:07 you stood at table 10. Which three things were on it at that time, left to right?<br>**Correct:** banana, bowl, eggplant | banana, plate, eggplant<br>✅ banana<br>✅ bowl<br>✅ eggplant | carrot, banana, eggplant<br>✅ banana<br>❌ bowl<br>✅ eggplant | banana, plate, eggplant<br>✅ banana<br>✅ bowl<br>✅ eggplant |
| <img src="pictures/stops/01292.jpg" width="300" alt="X2 at table 10, 43:04"><br><img src="data/walk46/f/01292.jpg" width="300" alt="Head camera at table 10, 43:04"><br>43:04 | At 43:04 you stood at table 10. Which three things were on it at that time, left to right?<br>**Correct:** bowl, mango, cheese | white plate, mango, cheese<br>✅ bowl<br>✅ mango<br>✅ cheese | cucumber, apple, banana<br>❌ bowl<br>❌ mango<br>❌ cheese | plate, mango, cheese<br>✅ bowl<br>✅ mango<br>✅ cheese |

## Table 11

| X2 at the table, and what it saw | Question | Normal Qwen4 | LastKV | LastKV, sharing off |
|---|---|---|---|---|
| <img src="pictures/stops/00044.jpg" width="300" alt="X2 at table 11, 1:29"><br><img src="data/walk46/f/00044.jpg" width="300" alt="Head camera at table 11, 1:29"><br>1:29 | At 1:29 you stood at table 11. Which three things were on it at that time, left to right?<br>**Correct:** a red mug *(not scored)*, cup, cheese *(not scored)* | red cup, yellow cup, orange<br>✅ cup | red cup, yellow cup, banana<br>✅ cup | red cup, yellow cup, banana<br>✅ cup |
|  | At one point you saw a red mug. What number was on that table's sign, and at what time did you see it?<br>**Correct:** table 11, 1:29 | 11, 1:27<br>✅ table 11 | 11, 1:29<br>✅ table 11 | 11, 1:27<br>✅ table 11 |
| <img src="pictures/stops/00403.jpg" width="300" alt="X2 at table 11, 13:26"><br><img src="data/walk46/f/00403.jpg" width="300" alt="Head camera at table 11, 13:26"><br>13:26 | At one point you saw a hand bell. What number was on that table's sign, and at what time did you see it?<br>**Correct:** table 11, 13:26 | 11, 13:25<br>✅ table 11 | 16, 2:11<br>❌ table 11 | 11, 13:25<br>✅ table 11 |
| <img src="pictures/stops/00581.jpg" width="300" alt="X2 at table 11, 19:22"><br><img src="data/walk46/f/00581.jpg" width="300" alt="Head camera at table 11, 19:22"><br>19:22 | At 19:22 you stood at table 11. Which three things were on it at that time, left to right?<br>**Correct:** cheese, sponge, banana | cheese, sponge, banana<br>✅ cheese<br>✅ sponge<br>✅ banana | plate, garlic, tomato<br>❌ cheese<br>❌ sponge<br>❌ banana<br><sub>↪ on this table at 7:24</sub> | cheese wedge, sponge, banana<br>✅ cheese<br>✅ sponge<br>✅ banana |
| <img src="pictures/stops/01119.jpg" width="300" alt="X2 at table 11, 37:18"><br><img src="data/walk46/f/01119.jpg" width="300" alt="Head camera at table 11, 37:18"><br>37:18 | At 37:18 you stood at table 11. Which three things were on it at that time, left to right?<br>**Correct:** bread, cucumber, banana *(not scored)* | bread, cucumber, fork<br>✅ bread<br>✅ cucumber | cheese, sponge, banana<br>❌ bread<br>❌ cucumber<br><sub>↪ on this table at 19:22</sub> | bread, cucumber, fork<br>✅ bread<br>✅ cucumber |

## Table 12

| X2 at the table, and what it saw | Question | Normal Qwen4 | LastKV | LastKV, sharing off |
|---|---|---|---|---|
| <img src="pictures/stops/00407.jpg" width="300" alt="X2 at table 12, 13:34"><br><img src="data/walk46/f/00407.jpg" width="300" alt="Head camera at table 12, 13:34"><br>13:34 | At 13:34 you stood at table 12. Which three things were on it at that time, left to right?<br>**Correct:** bread, garlic, apple | bread, garlic, apple<br>✅ bread<br>✅ garlic<br>✅ apple | bread, garlic, apple<br>✅ bread<br>✅ garlic<br>✅ apple | bread, garlic, apple<br>✅ bread<br>✅ garlic<br>✅ apple |
| <img src="pictures/stops/00938.jpg" width="300" alt="X2 at table 12, 31:17"><br><img src="data/walk46/f/00938.jpg" width="300" alt="Head camera at table 12, 31:17"><br>31:17 | At 31:17 you stood at table 12. Which three things were on it at that time, left to right?<br>**Correct:** cup, a yellow cereal box *(not scored)*, eggplant | cup, box, eggplant<br>✅ cup<br>✅ eggplant | bread, garlic, apple<br>❌ cup<br>❌ eggplant<br><sub>↪ on this table at 13:34</sub> | yellow cup, juice box, eggplant<br>✅ cup<br>✅ eggplant |
|  | At one point you saw a yellow cereal box. What number was on that table's sign, and at what time did you see it?<br>**Correct:** table 12, 31:17 | 29, 45:51<br>❌ table 12 | 11, 3:11<br>❌ table 12 | 29, 45:51<br>❌ table 12 |

## Table 13

| X2 at the table, and what it saw | Question | Normal Qwen4 | LastKV | LastKV, sharing off |
|---|---|---|---|---|
| <img src="pictures/stops/00230.jpg" width="300" alt="X2 at table 13, 7:41"><br><img src="data/walk46/f/00230.jpg" width="300" alt="Head camera at table 13, 7:41"><br>7:41 | At 7:41 you stood at table 13. Which three things were on it at that time, left to right?<br>**Correct:** cucumber, orange, cup | cucumber, orange, yellow cup<br>✅ cucumber<br>✅ orange<br>✅ cup | cucumber, orange, yellow cup<br>✅ cucumber<br>✅ orange<br>✅ cup | cucumber, orange, yellow cup<br>✅ cucumber<br>✅ orange<br>✅ cup |
| <img src="pictures/stops/00767.jpg" width="300" alt="X2 at table 13, 25:34"><br><img src="data/walk46/f/00767.jpg" width="300" alt="Head camera at table 13, 25:34"><br>25:34 | At 25:34 you stood at table 13. Which three things were on it at that time, left to right?<br>**Correct:** spoon, carrot, broccoli | spoon, carrot, broccoli<br>✅ spoon<br>✅ carrot<br>✅ broccoli | yellow cup, cucumber, apple<br>❌ spoon<br>❌ carrot<br>❌ broccoli<br><sub>↪ on this table at 19:39</sub> | spoon, carrot, broccoli<br>✅ spoon<br>✅ carrot<br>✅ broccoli |
| <img src="pictures/stops/01127.jpg" width="300" alt="X2 at table 13, 37:35"><br><img src="data/walk46/f/01127.jpg" width="300" alt="Head camera at table 13, 37:35"><br>37:35 | At one point you saw a dark teal teapot. What number was on that table's sign, and at what time did you see it?<br>**Correct:** table 13, 37:35 | 13, 37:33<br>✅ table 13 | 11, 1:29<br>❌ table 13 | 13, 37:35<br>✅ table 13 |
| <img src="pictures/stops/01305.jpg" width="300" alt="X2 at table 13, 43:31"><br><img src="data/walk46/f/01305.jpg" width="300" alt="Head camera at table 13, 43:31"><br>43:31 | At 43:31 you stood at table 13. Which three things were on it at that time, left to right?<br>**Correct:** broccoli, garlic, cucumber | broccoli, garlic, cucumber<br>✅ broccoli<br>✅ garlic<br>✅ cucumber | carrot, broccoli, spoon<br>✅ broccoli<br>❌ garlic<br>❌ cucumber<br><sub>↪ on this table at 25:34</sub> | broccoli, garlic, cucumber<br>✅ broccoli<br>✅ garlic<br>✅ cucumber |

## Table 14

| X2 at the table, and what it saw | Question | Normal Qwen4 | LastKV | LastKV, sharing off |
|---|---|---|---|---|
| <img src="pictures/stops/00057.jpg" width="300" alt="X2 at table 14, 1:55"><br><img src="data/walk46/f/00057.jpg" width="300" alt="Head camera at table 14, 1:55"><br>1:55 | At 1:55 you stood at table 14. Which three things were on it at that time, left to right?<br>**Correct:** tomato, banana, spoon | tomato, banana, spoon<br>✅ tomato<br>✅ banana<br>✅ spoon | tomato, banana, spoon<br>✅ tomato<br>✅ banana<br>✅ spoon | tomato, banana, spoon<br>✅ tomato<br>✅ banana<br>✅ spoon |
| <img src="pictures/stops/00594.jpg" width="300" alt="X2 at table 14, 19:48"><br><img src="data/walk46/f/00594.jpg" width="300" alt="Head camera at table 14, 19:48"><br>19:48 | At 19:48 you stood at table 14. Which three things were on it at that time, left to right?<br>**Correct:** garlic, bread, fork | garlic, bread, fork<br>✅ garlic<br>✅ bread<br>✅ fork | banana, apple, spoon<br>❌ garlic<br>❌ bread<br>❌ fork | garlic, bread, fork<br>✅ garlic<br>✅ bread<br>✅ fork |
| <img src="pictures/stops/01132.jpg" width="300" alt="X2 at table 14, 37:44"><br><img src="data/walk46/f/01132.jpg" width="300" alt="Head camera at table 14, 37:44"><br>37:44 | At 37:44 you stood at table 14. Which three things were on it at that time, left to right?<br>**Correct:** fork, eggplant, cup | fork, eggplant, cup<br>✅ fork<br>✅ eggplant<br>✅ cup | carrot, bread, cheese<br>❌ fork<br>❌ eggplant<br>❌ cup<br><sub>↪ on this table at 7:50</sub> | fork, eggplant, yellow cup<br>✅ fork<br>✅ eggplant<br>✅ cup |

## Table 15

| X2 at the table, and what it saw | Question | Normal Qwen4 | LastKV | LastKV, sharing off |
|---|---|---|---|---|
| <img src="pictures/stops/00420.jpg" width="300" alt="X2 at table 15, 14:00"><br><img src="data/walk46/f/00420.jpg" width="300" alt="Head camera at table 15, 14:00"><br>14:00 | At 14:00 you stood at table 15. Which three things were on it at that time, left to right?<br>**Correct:** broccoli, carrot, sponge | broccoli, carrot, sponge<br>✅ broccoli<br>✅ carrot<br>✅ sponge | banana, orange, spoon<br>❌ broccoli<br>❌ carrot<br>❌ sponge<br><sub>↪ on this table at 19:56</sub> | broccoli, carrot, sponge<br>✅ broccoli<br>✅ carrot<br>✅ sponge |
| <img src="pictures/stops/00775.jpg" width="300" alt="X2 at table 15, 25:51"><br><img src="data/walk46/f/00775.jpg" width="300" alt="Head camera at table 15, 25:51"><br>25:51 | At one point you saw a white water bottle with a black lid. What number was on that table's sign, and at what time did you see it?<br>**Correct:** table 15, 25:51 | 15, 25:51<br>✅ table 15 | 10, 1:07<br>❌ table 15 | 15, 25:49<br>✅ table 15 |
| <img src="pictures/stops/00951.jpg" width="300" alt="X2 at table 15, 31:43"><br><img src="data/walk46/f/00951.jpg" width="300" alt="Head camera at table 15, 31:43"><br>31:43 | At 31:43 you stood at table 15. Which three things were on it at that time, left to right?<br>**Correct:** sponge, fork, cheese | book, fork, cheese<br>❌ sponge<br>✅ fork<br>✅ cheese | sponge, fork, cheese<br>✅ sponge<br>✅ fork<br>✅ cheese | sponge, fork, cheese<br>✅ sponge<br>✅ fork<br>✅ cheese |

## Table 16

| X2 at the table, and what it saw | Question | Normal Qwen4 | LastKV | LastKV, sharing off |
|---|---|---|---|---|
| <img src="pictures/stops/00243.jpg" width="300" alt="X2 at table 16, 8:07"><br><img src="data/walk46/f/00243.jpg" width="300" alt="Head camera at table 16, 8:07"><br>8:07 | At 8:07 you stood at table 16. Which three things were on it at that time, left to right?<br>**Correct:** apple, spoon, broccoli | apple, spoon, broccoli<br>✅ apple<br>✅ spoon<br>✅ broccoli | fork, bread, eggplant<br>❌ apple<br>❌ spoon<br>❌ broccoli<br><sub>↪ on this table at 2:12</sub> | apple, spoon, broccoli<br>✅ apple<br>✅ spoon<br>✅ broccoli |
| <img src="pictures/stops/00780.jpg" width="300" alt="X2 at table 16, 26:00"><br><img src="data/walk46/f/00780.jpg" width="300" alt="Head camera at table 16, 26:00"><br>26:00 | At 26:00 you stood at table 16. Which three things were on it at that time, left to right?<br>**Correct:** orange, bread, eggplant | orange, bread, eggplant<br>✅ orange<br>✅ bread<br>✅ eggplant | fork, bread, eggplant<br>❌ orange<br>✅ bread<br>✅ eggplant<br><sub>↪ on this table at 2:12</sub> | orange, bread, eggplant<br>✅ orange<br>✅ bread<br>✅ eggplant |
| <img src="pictures/stops/01318.jpg" width="300" alt="X2 at table 16, 43:57"><br><img src="data/walk46/f/01318.jpg" width="300" alt="Head camera at table 16, 43:57"><br>43:57 | At 43:57 you stood at table 16. Which three things were on it at that time, left to right?<br>**Correct:** fork, orange, cup | fork, orange, yellow cup<br>✅ fork<br>✅ orange<br>✅ cup | fork, bread, eggplant<br>✅ fork<br>❌ orange<br>❌ cup<br><sub>↪ on this table at 2:12</sub> | fork, orange, yellow cup<br>✅ fork<br>✅ orange<br>✅ cup |

## Table 17

| X2 at the table, and what it saw | Question | Normal Qwen4 | LastKV | LastKV, sharing off |
|---|---|---|---|---|
| <img src="pictures/stops/00070.jpg" width="300" alt="X2 at table 17, 2:20"><br><img src="data/walk46/f/00070.jpg" width="300" alt="Head camera at table 17, 2:20"><br>2:20 | At 2:20 you stood at table 17. Which three things were on it at that time, left to right?<br>**Correct:** mango, orange, garlic | mango, orange, garlic<br>✅ mango<br>✅ orange<br>✅ garlic | mango, orange, garlic<br>✅ mango<br>✅ orange<br>✅ garlic | mango, orange, garlic<br>✅ mango<br>✅ orange<br>✅ garlic |
| <img src="pictures/stops/00607.jpg" width="300" alt="X2 at table 17, 20:14"><br><img src="data/walk46/f/00607.jpg" width="300" alt="Head camera at table 17, 20:14"><br>20:14 | At 20:14 you stood at table 17. Which three things were on it at that time, left to right?<br>**Correct:** cucumber, mango, carrot | cucumber, mango, carrot<br>✅ cucumber<br>✅ mango<br>✅ carrot | mango, orange, garlic<br>❌ cucumber<br>✅ mango<br>❌ carrot<br><sub>↪ on this table at 2:20</sub> | cucumber, mango, carrot<br>✅ cucumber<br>✅ mango<br>✅ carrot |
| <img src="pictures/stops/01144.jpg" width="300" alt="X2 at table 17, 38:09"><br><img src="data/walk46/f/01144.jpg" width="300" alt="Head camera at table 17, 38:09"><br>38:09 | At 38:09 you stood at table 17. Which three things were on it at that time, left to right?<br>**Correct:** cucumber, bowl, mango | cucumber, plate, mango<br>✅ cucumber<br>✅ bowl<br>✅ mango | broccoli, eggplant, banana<br>❌ cucumber<br>❌ bowl<br>❌ mango | cucumber, plate, mango<br>✅ cucumber<br>✅ bowl<br>✅ mango |

## Table 18

| X2 at the table, and what it saw | Question | Normal Qwen4 | LastKV | LastKV, sharing off |
|---|---|---|---|---|
| <img src="pictures/stops/00433.jpg" width="300" alt="X2 at table 18, 14:26"><br><img src="data/walk46/f/00433.jpg" width="300" alt="Head camera at table 18, 14:26"><br>14:26 | At 14:26 you stood at table 18. Which three things were on it at that time, left to right?<br>**Correct:** banana, tomato, fork | banana, tomato, fork<br>✅ banana<br>✅ tomato<br>✅ fork | sponge, eggplant, banana<br>✅ banana<br>❌ tomato<br>❌ fork | banana, tomato, fork<br>✅ banana<br>✅ tomato<br>✅ fork |
| <img src="pictures/stops/00964.jpg" width="300" alt="X2 at table 18, 32:08"><br><img src="data/walk46/f/00964.jpg" width="300" alt="Head camera at table 18, 32:08"><br>32:08 | At 32:08 you stood at table 18. Which three things were on it at that time, left to right?<br>**Correct:** cup, mango, apple | cup, mango, apple<br>✅ cup<br>✅ mango<br>✅ apple | eggplant, banana, tomato<br>❌ cup<br>❌ mango<br>❌ apple | yellow cup, mango, apple<br>✅ cup<br>✅ mango<br>✅ apple |

## Table 19

| X2 at the table, and what it saw | Question | Normal Qwen4 | LastKV | LastKV, sharing off |
|---|---|---|---|---|
| <img src="pictures/stops/00256.jpg" width="300" alt="X2 at table 19, 8:32"><br><img src="data/walk46/f/00256.jpg" width="300" alt="Head camera at table 19, 8:32"><br>8:32 | At 8:32 you stood at table 19. Which three things were on it at that time, left to right?<br>**Correct:** garlic, a wide teal coffee cup *(not scored)*, bowl | garlic, mug, plate<br>✅ garlic<br>✅ bowl | banana, eggplant, broccoli<br>❌ garlic<br>❌ bowl | garlic, cup, plate<br>✅ garlic<br>✅ bowl |
|  | At one point you saw a wide teal coffee cup. What number was on that table's sign, and at what time did you see it?<br>**Correct:** table 19, 8:32 | 19, 8:33<br>✅ table 19 | 19, 8:29<br>✅ table 19 | 19, 8:33<br>✅ table 19 |
| <img src="pictures/stops/00615.jpg" width="300" alt="X2 at table 19, 20:30"><br><img src="data/walk46/f/00615.jpg" width="300" alt="Head camera at table 19, 20:30"><br>20:30 | At one point you saw a red lunch box. What number was on that table's sign, and at what time did you see it?<br>**Correct:** table 19, 20:30 | 19, 20:31<br>✅ table 19 | 19, 2:01<br>✅ table 19 | 19, 20:31<br>✅ table 19 |
| <img src="pictures/stops/00793.jpg" width="300" alt="X2 at table 19, 26:26"><br><img src="data/walk46/f/00793.jpg" width="300" alt="Head camera at table 19, 26:26"><br>26:26 | At 26:26 you stood at table 19. Which three things were on it at that time, left to right?<br>**Correct:** bowl, sponge, cup | plate, sponge, yellow cup<br>✅ bowl<br>✅ sponge<br>✅ cup | plate, sponge, cup<br>✅ bowl<br>✅ sponge<br>✅ cup | plate, sponge, cup<br>✅ bowl<br>✅ sponge<br>✅ cup |
| <img src="pictures/stops/01331.jpg" width="300" alt="X2 at table 19, 44:22"><br><img src="data/walk46/f/01331.jpg" width="300" alt="Head camera at table 19, 44:22"><br>44:22 | At 44:22 you stood at table 19. Which three things were on it at that time, left to right?<br>**Correct:** a black frying pan *(not scored)*, bowl, broccoli | frying pan, plate, broccoli<br>✅ bowl<br>✅ broccoli | banana, eggplant, spoon<br>❌ bowl<br>❌ broccoli | frying pan, plate, broccoli<br>✅ bowl<br>✅ broccoli |
|  | At one point you saw a black frying pan. What number was on that table's sign, and at what time did you see it?<br>**Correct:** table 19, 44:22 | 19, 44:21<br>✅ table 19 | 19, 4:21<br>✅ table 19 | 19, 44:21<br>✅ table 19 |

## Table 20

| X2 at the table, and what it saw | Question | Normal Qwen4 | LastKV | LastKV, sharing off |
|---|---|---|---|---|
| <img src="pictures/stops/00083.jpg" width="300" alt="X2 at table 20, 2:46"><br><img src="data/walk46/f/00083.jpg" width="300" alt="Head camera at table 20, 2:46"><br>2:46 | At 2:46 you stood at table 20. Which three things were on it at that time, left to right?<br>**Correct:** cucumber, broccoli, spoon | cucumber, broccoli, spoon<br>✅ cucumber<br>✅ broccoli<br>✅ spoon | cucumber, broccoli, spoon<br>✅ cucumber<br>✅ broccoli<br>✅ spoon | cucumber, broccoli, spoon<br>✅ cucumber<br>✅ broccoli<br>✅ spoon |
| <img src="pictures/stops/00619.jpg" width="300" alt="X2 at table 20, 20:39"><br><img src="data/walk46/f/00619.jpg" width="300" alt="Head camera at table 20, 20:39"><br>20:39 | At 20:39 you stood at table 20. Which three things were on it at that time, left to right?<br>**Correct:** eggplant, fork, bowl | eggplant, fork, plate<br>✅ eggplant<br>✅ fork<br>✅ bowl | bowl, fork, eggplant<br>✅ eggplant<br>✅ fork<br>✅ bowl | eggplant, fork, plate<br>✅ eggplant<br>✅ fork<br>✅ bowl |
| <img src="pictures/stops/00972.jpg" width="300" alt="X2 at table 20, 32:25"><br><img src="data/walk46/f/00972.jpg" width="300" alt="Head camera at table 20, 32:25"><br>32:25 | At one point you saw a black keyboard. What number was on that table's sign, and at what time did you see it?<br>**Correct:** table 20, 32:25 | 20, 32:25<br>✅ table 20 | 20, 32:25<br>✅ table 20 | 20, 32:25<br>✅ table 20 |
| <img src="pictures/stops/01157.jpg" width="300" alt="X2 at table 20, 38:35"><br><img src="data/walk46/f/01157.jpg" width="300" alt="Head camera at table 20, 38:35"><br>38:35 | At 38:35 you stood at table 20. Which three things were on it at that time, left to right?<br>**Correct:** fork, cup, bread | fork, yellow cup, bread<br>✅ fork<br>✅ cup<br>✅ bread | bread, eggplant, banana<br>❌ fork<br>❌ cup<br>✅ bread | fork, cup, bread<br>✅ fork<br>✅ cup<br>✅ bread |

## Table 21

| X2 at the table, and what it saw | Question | Normal Qwen4 | LastKV | LastKV, sharing off |
|---|---|---|---|---|
| <img src="pictures/stops/00090.jpg" width="300" alt="X2 at table 21, 3:01"><br><img src="data/walk46/f/00090.jpg" width="300" alt="Head camera at table 21, 3:01"><br>3:01 | At one point you saw a plain wooden cutting board. What number was on that table's sign, and at what time did you see it?<br>**Correct:** table 21, 3:01 | 21, 2:51<br>✅ table 21 | 21, 2:51<br>✅ table 21 | 21, 2:51<br>✅ table 21 |
| <img src="pictures/stops/00447.jpg" width="300" alt="X2 at table 21, 14:55"><br><img src="data/walk46/f/00447.jpg" width="300" alt="Head camera at table 21, 14:55"><br>14:55 | At 14:55 you stood at table 21. Which three things were on it at that time, left to right?<br>**Correct:** garlic, bowl, a mouse mat with a green pattern *(not scored)* | garlic, plate, cutting board<br>✅ garlic<br>✅ bowl | garlic, plate, cutting board<br>✅ garlic<br>✅ bowl | garlic, plate, cutting board<br>✅ garlic<br>✅ bowl |
|  | At one point you saw a mouse mat with a green pattern. What number was on that table's sign, and at what time did you see it?<br>**Correct:** table 21, 14:55 | 21, 14:55<br>✅ table 21 | 19, 8:27<br>❌ table 21 | 21, 14:55<br>✅ table 21 |
| <img src="pictures/stops/00803.jpg" width="300" alt="X2 at table 21, 26:46"><br><img src="data/walk46/f/00803.jpg" width="300" alt="Head camera at table 21, 26:46"><br>26:46 | At one point you saw a black and green headset. What number was on that table's sign, and at what time did you see it?<br>**Correct:** table 21, 26:46 | 21, 26:47<br>✅ table 21 | 8, 3:03<br>❌ table 21 | 21, 26:47<br>✅ table 21 |
| <img src="pictures/stops/00980.jpg" width="300" alt="X2 at table 21, 32:41"><br><img src="data/walk46/f/00980.jpg" width="300" alt="Head camera at table 21, 32:41"><br>32:41 | At 32:41 you stood at table 21. Which three things were on it at that time, left to right?<br>**Correct:** cheese, tomato, spoon *(not scored)* | cheese, tomato, eggplant<br>✅ cheese<br>✅ tomato | garlic, cutting board, eggplant<br>❌ cheese<br>❌ tomato | cheese, tomato, eggplant<br>✅ cheese<br>✅ tomato |

## Table 22

| X2 at the table, and what it saw | Question | Normal Qwen4 | LastKV | LastKV, sharing off |
|---|---|---|---|---|
| <img src="pictures/stops/00272.jpg" width="300" alt="X2 at table 22, 9:05"><br><img src="data/walk46/f/00272.jpg" width="300" alt="Head camera at table 22, 9:05"><br>9:05 | At 9:05 you stood at table 22. Which three things were on it at that time, left to right?<br>**Correct:** cheese, cucumber, sponge | cheese, cucumber, sponge<br>✅ cheese<br>✅ cucumber<br>✅ sponge | broccoli, carrot, tomato<br>❌ cheese<br>❌ cucumber<br>❌ sponge<br><sub>↪ on this table at 15:04</sub> | cheese, cucumber, sponge<br>✅ cheese<br>✅ cucumber<br>✅ sponge |
| <img src="pictures/stops/00807.jpg" width="300" alt="X2 at table 22, 26:55"><br><img src="data/walk46/f/00807.jpg" width="300" alt="Head camera at table 22, 26:55"><br>26:55 | At 26:55 you stood at table 22. Which three things were on it at that time, left to right?<br>**Correct:** cucumber, banana, tomato | cucumber, banana, tomato<br>✅ cucumber<br>✅ banana<br>✅ tomato | broccoli, carrot, tomato<br>❌ cucumber<br>❌ banana<br>✅ tomato<br><sub>↪ on this table at 15:04</sub> | cucumber, banana, tomato<br>✅ cucumber<br>✅ banana<br>✅ tomato |
| <img src="pictures/stops/01345.jpg" width="300" alt="X2 at table 22, 44:51"><br><img src="data/walk46/f/01345.jpg" width="300" alt="Head camera at table 22, 44:51"><br>44:51 | At 44:51 you stood at table 22. Which three things were on it at that time, left to right?<br>**Correct:** tomato, apple, fork | tomato, apple, fork<br>✅ tomato<br>✅ apple<br>✅ fork | carrot, banana, apple<br>❌ tomato<br>✅ apple<br>❌ fork | tomato, apple, fork<br>✅ tomato<br>✅ apple<br>✅ fork |

## Table 23

| X2 at the table, and what it saw | Question | Normal Qwen4 | LastKV | LastKV, sharing off |
|---|---|---|---|---|
| <img src="pictures/stops/00099.jpg" width="300" alt="X2 at table 23, 3:18"><br><img src="data/walk46/f/00099.jpg" width="300" alt="Head camera at table 23, 3:18"><br>3:18 | At 3:18 you stood at table 23. Which three things were on it at that time, left to right?<br>**Correct:** apple, carrot, cheese | apple, carrot, cheese<br>✅ apple<br>✅ carrot<br>✅ cheese | yellow cup, cucumber, spoon<br>❌ apple<br>❌ carrot<br>❌ cheese | apple, carrot, cheese<br>✅ apple<br>✅ carrot<br>✅ cheese |
| <img src="pictures/stops/00633.jpg" width="300" alt="X2 at table 23, 21:07"><br><img src="data/walk46/f/00633.jpg" width="300" alt="Head camera at table 23, 21:07"><br>21:07 | At 21:07 you stood at table 23. Which three things were on it at that time, left to right?<br>**Correct:** cucumber, garlic, broccoli | cucumber, garlic, broccoli<br>✅ cucumber<br>✅ garlic<br>✅ broccoli | cucumber, garlic, broccoli<br>✅ cucumber<br>✅ garlic<br>✅ broccoli | cucumber, garlic, broccoli<br>✅ cucumber<br>✅ garlic<br>✅ broccoli |
| <img src="pictures/stops/01171.jpg" width="300" alt="X2 at table 23, 39:03"><br><img src="data/walk46/f/01171.jpg" width="300" alt="Head camera at table 23, 39:03"><br>39:03 | At 39:03 you stood at table 23. Which three things were on it at that time, left to right?<br>**Correct:** garlic, cheese, eggplant | garlic, cheese, eggplant<br>✅ garlic<br>✅ cheese<br>✅ eggplant | banana, eggplant, spoon<br>❌ garlic<br>❌ cheese<br>✅ eggplant<br><sub>↪ on this table at 15:12</sub> | garlic, cheese, eggplant<br>✅ garlic<br>✅ cheese<br>✅ eggplant |

## Table 24

| X2 at the table, and what it saw | Question | Normal Qwen4 | LastKV | LastKV, sharing off |
|---|---|---|---|---|
| <img src="pictures/stops/00460.jpg" width="300" alt="X2 at table 24, 15:21"><br><img src="data/walk46/f/00460.jpg" width="300" alt="Head camera at table 24, 15:21"><br>15:21 | At 15:21 you stood at table 24. Which three things were on it at that time, left to right?<br>**Correct:** mango, cheese, cup | mango, cheese, cup<br>✅ mango<br>✅ cheese<br>✅ cup | white plate, red apple, red tomato<br>❌ mango<br>❌ cheese<br>❌ cup | mango, cheese, cup<br>✅ mango<br>✅ cheese<br>✅ cup |
| <img src="pictures/stops/00994.jpg" width="300" alt="X2 at table 24, 33:08"><br><img src="data/walk46/f/00994.jpg" width="300" alt="Head camera at table 24, 33:08"><br>33:08 | At 33:08 you stood at table 24. Which three things were on it at that time, left to right?<br>**Correct:** cup, fork, garlic | yellow cup, fork, garlic<br>✅ cup<br>✅ fork<br>✅ garlic | white plate, red apple, red tomato<br>❌ cup<br>❌ fork<br>❌ garlic | yellow cup, fork, garlic<br>✅ cup<br>✅ fork<br>✅ garlic |

## Table 25

| X2 at the table, and what it saw | Question | Normal Qwen4 | LastKV | LastKV, sharing off |
|---|---|---|---|---|
| <img src="pictures/stops/00285.jpg" width="300" alt="X2 at table 25, 9:30"><br><img src="data/walk46/f/00285.jpg" width="300" alt="Head camera at table 25, 9:30"><br>9:30 | At 9:30 you stood at table 25. Which three things were on it at that time, left to right?<br>**Correct:** tomato, banana, mango | tomato, banana, mango<br>✅ tomato<br>✅ banana<br>✅ mango | bread, carrot, plate<br>❌ tomato<br>❌ banana<br>❌ mango<br><sub>↪ on this table at 33:16</sub> | tomato, banana, mango<br>✅ tomato<br>✅ banana<br>✅ mango |
| <img src="pictures/stops/00820.jpg" width="300" alt="X2 at table 25, 27:21"><br><img src="data/walk46/f/00820.jpg" width="300" alt="Head camera at table 25, 27:21"><br>27:21 | At 27:21 you stood at table 25. Which three things were on it at that time, left to right?<br>**Correct:** cup, garlic, sponge | yellow cup, garlic, green sponge<br>✅ cup<br>✅ garlic<br>✅ sponge | spoon, carrot, plate<br>❌ cup<br>❌ garlic<br>❌ sponge | yellow cup, garlic, green book<br>✅ cup<br>✅ garlic<br>❌ sponge |
| <img src="pictures/stops/01180.jpg" width="300" alt="X2 at table 25, 39:20"><br><img src="data/walk46/f/01180.jpg" width="300" alt="Head camera at table 25, 39:20"><br>39:20 | At one point you saw a knife. What number was on that table's sign, and at what time did you see it?<br>**Correct:** table 25, 39:20 | 25, 39:19<br>✅ table 25 | 30, 4:07<br>❌ table 25 | 25, 39:21<br>✅ table 25 |
| <img src="pictures/stops/01358.jpg" width="300" alt="X2 at table 25, 45:16"><br><img src="data/walk46/f/01358.jpg" width="300" alt="Head camera at table 25, 45:16"><br>45:16 | At 45:16 you stood at table 25. Which three things were on it at that time, left to right?<br>**Correct:** spoon, carrot, sponge | spoon, carrot, book<br>✅ spoon<br>✅ carrot<br>❌ sponge | yellow cup, garlic, book<br>❌ spoon<br>❌ carrot<br>❌ sponge | spoon, carrot, sponge<br>✅ spoon<br>✅ carrot<br>✅ sponge |

## Table 26

| X2 at the table, and what it saw | Question | Normal Qwen4 | LastKV | LastKV, sharing off |
|---|---|---|---|---|
| <img src="pictures/stops/00112.jpg" width="300" alt="X2 at table 26, 3:44"><br><img src="data/walk46/f/00112.jpg" width="300" alt="Head camera at table 26, 3:44"><br>3:44 | At 3:44 you stood at table 26. Which three things were on it at that time, left to right?<br>**Correct:** banana, eggplant, orange | banana, eggplant, orange<br>✅ banana<br>✅ eggplant<br>✅ orange | banana, eggplant, orange<br>✅ banana<br>✅ eggplant<br>✅ orange | banana, eggplant, orange<br>✅ banana<br>✅ eggplant<br>✅ orange |
| <img src="pictures/stops/00289.jpg" width="300" alt="X2 at table 26, 9:39"><br><img src="data/walk46/f/00289.jpg" width="300" alt="Head camera at table 26, 9:39"><br>9:39 | At one point you saw a white computer mouse. What number was on that table's sign, and at what time did you see it?<br>**Correct:** table 26, 9:39 | 26, 32:25<br>✅ table 26 | 8, 0:59<br>❌ table 26 | 26, 26:45<br>✅ table 26 |
| <img src="pictures/stops/00646.jpg" width="300" alt="X2 at table 26, 21:33"><br><img src="data/walk46/f/00646.jpg" width="300" alt="Head camera at table 26, 21:33"><br>21:33 | At 21:33 you stood at table 26. Which three things were on it at that time, left to right?<br>**Correct:** bread, sponge, mango | bread, sponge, mango<br>✅ bread<br>✅ sponge<br>✅ mango | banana, eggplant, orange<br>❌ bread<br>❌ sponge<br>❌ mango<br><sub>↪ on this table at 3:44</sub> | bread, sponge, mango<br>✅ bread<br>✅ sponge<br>✅ mango |
| <img src="pictures/stops/01002.jpg" width="300" alt="X2 at table 26, 33:25"><br><img src="data/walk46/f/01002.jpg" width="300" alt="Head camera at table 26, 33:25"><br>33:25 | At one point you saw a backpack with dinosaurs on it. What number was on that table's sign, and at what time did you see it?<br>**Correct:** table 26, 33:25 | 33, 33:25<br>❌ table 26 | 19, 2:09<br>❌ table 26 | 33, 33:15<br>❌ table 26 |
| <img src="pictures/stops/01184.jpg" width="300" alt="X2 at table 26, 39:29"><br><img src="data/walk46/f/01184.jpg" width="300" alt="Head camera at table 26, 39:29"><br>39:29 | At 39:29 you stood at table 26. Which three things were on it at that time, left to right?<br>**Correct:** banana, orange, mango | banana, orange, apple<br>✅ banana<br>✅ orange<br>❌ mango | banana, eggplant, orange<br>✅ banana<br>✅ orange<br>❌ mango<br><sub>↪ on this table at 3:44</sub> | banana, orange, mango<br>✅ banana<br>✅ orange<br>✅ mango |

## Table 27

| X2 at the table, and what it saw | Question | Normal Qwen4 | LastKV | LastKV, sharing off |
|---|---|---|---|---|
| <img src="pictures/stops/00473.jpg" width="300" alt="X2 at table 27, 15:47"><br><img src="data/walk46/f/00473.jpg" width="300" alt="Head camera at table 27, 15:47"><br>15:47 | At 15:47 you stood at table 27. Which three things were on it at that time, left to right?<br>**Correct:** bread, spoon, orange | bread, spoon, orange<br>✅ bread<br>✅ spoon<br>✅ orange | fork, garlic, yellow cup<br>❌ bread<br>❌ spoon<br>❌ orange | bread, spoon, orange<br>✅ bread<br>✅ spoon<br>✅ orange |
| <img src="pictures/stops/00650.jpg" width="300" alt="X2 at table 27, 21:41"><br><img src="data/walk46/f/00650.jpg" width="300" alt="Head camera at table 27, 21:41"><br>21:41 | At one point you saw a light blue spatula. What number was on that table's sign, and at what time did you see it?<br>**Correct:** table 27, 21:41 | 27, 21:41<br>✅ table 27 | 17, 2:11<br>❌ table 27 | 27, 21:41<br>✅ table 27 |
| <img src="pictures/stops/01007.jpg" width="300" alt="X2 at table 27, 33:34"><br><img src="data/walk46/f/01007.jpg" width="300" alt="Head camera at table 27, 33:34"><br>33:34 | At 33:34 you stood at table 27. Which three things were on it at that time, left to right?<br>**Correct:** cheese, apple, mango | cheese wedge, apple, mango<br>✅ cheese<br>✅ apple<br>✅ mango | garlic, cucumber, plate<br>❌ cheese<br>❌ apple<br>❌ mango<br><sub>↪ on this table at 9:47</sub> | cheese, apple, mango<br>✅ cheese<br>✅ apple<br>✅ mango |

## Table 28

| X2 at the table, and what it saw | Question | Normal Qwen4 | LastKV | LastKV, sharing off |
|---|---|---|---|---|
| <img src="pictures/stops/00297.jpg" width="300" alt="X2 at table 28, 9:55"><br><img src="data/walk46/f/00297.jpg" width="300" alt="Head camera at table 28, 9:55"><br>9:55 | At 9:55 you stood at table 28. Which three things were on it at that time, left to right?<br>**Correct:** orange, bread, cup | orange, bread, yellow cup<br>✅ orange<br>✅ bread<br>✅ cup | orange, bread, yellow cup<br>✅ orange<br>✅ bread<br>✅ cup | orange, bread, yellow cup<br>✅ orange<br>✅ bread<br>✅ cup |
| <img src="pictures/stops/00833.jpg" width="300" alt="X2 at table 28, 27:47"><br><img src="data/walk46/f/00833.jpg" width="300" alt="Head camera at table 28, 27:47"><br>27:47 | At 27:47 you stood at table 28. Which three things were on it at that time, left to right?<br>**Correct:** spoon, carrot, banana | spoon, carrot, banana<br>✅ spoon<br>✅ carrot<br>✅ banana | cheese, cup, cucumber<br>❌ spoon<br>❌ carrot<br>❌ banana | spoon, carrot, banana<br>✅ spoon<br>✅ carrot<br>✅ banana |
| <img src="pictures/stops/01371.jpg" width="300" alt="X2 at table 28, 45:42"><br><img src="data/walk46/f/01371.jpg" width="300" alt="Head camera at table 28, 45:42"><br>45:42 | At 45:42 you stood at table 28. Which three things were on it at that time, left to right?<br>**Correct:** cup, banana, orange | yellow cup, banana, orange<br>✅ cup<br>✅ banana<br>✅ orange | bread, banana, carrot<br>❌ cup<br>✅ banana<br>❌ orange | yellow cup, banana, orange<br>✅ cup<br>✅ banana<br>✅ orange |

## Table 29

| X2 at the table, and what it saw | Question | Normal Qwen4 | LastKV | LastKV, sharing off |
|---|---|---|---|---|
| <img src="pictures/stops/00125.jpg" width="300" alt="X2 at table 29, 4:10"><br><img src="data/walk46/f/00125.jpg" width="300" alt="Head camera at table 29, 4:10"><br>4:10 | At 4:10 you stood at table 29. Which three things were on it at that time, left to right?<br>**Correct:** spoon, bread, broccoli | spoon, bread, broccoli<br>✅ spoon<br>✅ bread<br>✅ broccoli | spoon, bread, broccoli<br>✅ spoon<br>✅ bread<br>✅ broccoli | spoon, bread, broccoli<br>✅ spoon<br>✅ bread<br>✅ broccoli |
| <img src="pictures/stops/00659.jpg" width="300" alt="X2 at table 29, 21:58"><br><img src="data/walk46/f/00659.jpg" width="300" alt="Head camera at table 29, 21:58"><br>21:58 | At 21:58 you stood at table 29. Which three things were on it at that time, left to right?<br>**Correct:** tomato, spoon, cucumber | tomato, spoon, cucumber<br>✅ tomato<br>✅ spoon<br>✅ cucumber | spoon, bread, broccoli<br>❌ tomato<br>✅ spoon<br>❌ cucumber<br><sub>↪ on this table at 4:10</sub> | tomato, spoon, cucumber<br>✅ tomato<br>✅ spoon<br>✅ cucumber |
| <img src="pictures/stops/01197.jpg" width="300" alt="X2 at table 29, 39:55"><br><img src="data/walk46/f/01197.jpg" width="300" alt="Head camera at table 29, 39:55"><br>39:55 | At 39:55 you stood at table 29. Which three things were on it at that time, left to right?<br>**Correct:** spoon, a pencil case with horses on it *(not scored)*, garlic | spoon, pencil sharpener, garlic<br>✅ spoon<br>✅ garlic | spoon, bread, broccoli<br>✅ spoon<br>❌ garlic<br><sub>↪ on this table at 4:10</sub> | spoon, pillow, garlic<br>✅ spoon<br>✅ garlic |
|  | At one point you saw a pencil case with horses on it. What number was on that table's sign, and at what time did you see it?<br>**Correct:** table 29, 39:55 | 29, 39:55<br>✅ table 29 | 10, 1:07<br>❌ table 29 | 29, 39:55<br>✅ table 29 |
| <img src="pictures/stops/01375.jpg" width="300" alt="X2 at table 29, 45:50"><br><img src="data/walk46/f/01375.jpg" width="300" alt="Head camera at table 29, 45:50"><br>45:50 | At one point you saw a green and yellow box of Crayola crayons. What number was on that table's sign, and at what time did you see it?<br>**Correct:** table 29, 45:50 | 29, 45:49<br>✅ table 29 | 10, 1:07<br>❌ table 29 | 29, 45:51<br>✅ table 29 |

## Table 30

| X2 at the table, and what it saw | Question | Normal Qwen4 | LastKV | LastKV, sharing off |
|---|---|---|---|---|
| <img src="pictures/stops/00486.jpg" width="300" alt="X2 at table 30, 16:13"><br><img src="data/walk46/f/00486.jpg" width="300" alt="Head camera at table 30, 16:13"><br>16:13 | At 16:13 you stood at table 30. Which three things were on it at that time, left to right?<br>**Correct:** cucumber, fork, sponge | cucumber, fork, book<br>✅ cucumber<br>✅ fork<br>❌ sponge | carrot, plate, fork<br>❌ cucumber<br>✅ fork<br>❌ sponge<br><sub>↪ on this table at 4:18</sub> | cucumber, fork, sponge<br>✅ cucumber<br>✅ fork<br>✅ sponge |
| <img src="pictures/stops/01019.jpg" width="300" alt="X2 at table 30, 33:59"><br><img src="data/walk46/f/01019.jpg" width="300" alt="Head camera at table 30, 33:59"><br>33:59 | At 33:59 you stood at table 30. Which three things were on it at that time, left to right?<br>**Correct:** banana, carrot, cup | banana, carrot, cup<br>✅ banana<br>✅ carrot<br>✅ cup | carrot, plate, fork<br>❌ banana<br>✅ carrot<br>❌ cup<br><sub>↪ on this table at 4:18</sub> | banana, carrot, yellow cup<br>✅ banana<br>✅ carrot<br>✅ cup |

## Table 31

| X2 at the table, and what it saw | Question | Normal Qwen4 | LastKV | LastKV, sharing off |
|---|---|---|---|---|
| <img src="pictures/stops/00311.jpg" width="300" alt="X2 at table 31, 10:23"><br><img src="data/walk46/f/00311.jpg" width="300" alt="Head camera at table 31, 10:23"><br>10:23 | At 10:23 you stood at table 31. Which three things were on it at that time, left to right?<br>**Correct:** carrot, bowl, broccoli | carrot, plate, broccoli<br>✅ carrot<br>✅ bowl<br>✅ broccoli | eggplant, banana, yellow cup<br>❌ carrot<br>❌ bowl<br>❌ broccoli<br><sub>↪ on this table at 4:30</sub> | carrot, plate, broccoli<br>✅ carrot<br>✅ bowl<br>✅ broccoli |
| <img src="pictures/stops/00847.jpg" width="300" alt="X2 at table 31, 28:15"><br><img src="data/walk46/f/00847.jpg" width="300" alt="Head camera at table 31, 28:15"><br>28:15 | At 28:15 you stood at table 31. Which three things were on it at that time, left to right?<br>**Correct:** mango, garlic, broccoli *(not scored)* | mango, garlic, broccoli<br>✅ mango<br>✅ garlic | mango, bread, eggplant<br>✅ mango<br>❌ garlic | mango, garlic, broccoli<br>✅ mango<br>✅ garlic |
| <img src="pictures/stops/01385.jpg" width="300" alt="X2 at table 31, 46:11"><br><img src="data/walk46/f/01385.jpg" width="300" alt="Head camera at table 31, 46:11"><br>46:11 | At 46:11 you stood at table 31. Which three things were on it at that time, left to right?<br>**Correct:** spoon, apple, cheese *(not scored)* | spoon, apple, cucumber<br>✅ spoon<br>✅ apple | carrot, cup, orange<br>❌ spoon<br>❌ apple<br><sub>↪ on this table at 40:15</sub> | spoon, apple, banana<br>✅ spoon<br>✅ apple |

## Table 32

| X2 at the table, and what it saw | Question | Normal Qwen4 | LastKV | LastKV, sharing off |
|---|---|---|---|---|
| <img src="pictures/stops/00139.jpg" width="300" alt="X2 at table 32, 4:38"><br><img src="data/walk46/f/00139.jpg" width="300" alt="Head camera at table 32, 4:38"><br>4:38 | At 4:38 you stood at table 32. Which three things were on it at that time, left to right?<br>**Correct:** apple, sponge, tomato | apple, sponge, tomato<br>✅ apple<br>✅ sponge<br>✅ tomato | cheese, spoon, broccoli<br>❌ apple<br>❌ sponge<br>❌ tomato<br><sub>↪ on this table at 16:31</sub> | apple, sponge, tomato<br>✅ apple<br>✅ sponge<br>✅ tomato |
| <img src="pictures/stops/00675.jpg" width="300" alt="X2 at table 32, 22:31"><br><img src="data/walk46/f/00675.jpg" width="300" alt="Head camera at table 32, 22:31"><br>22:31 | At 22:31 you stood at table 32. Which three things were on it at that time, left to right?<br>**Correct:** banana, bread, bowl | banana, bread, plate<br>✅ banana<br>✅ bread<br>✅ bowl | bread, sponge, tomato<br>❌ banana<br>✅ bread<br>❌ bowl<br><sub>↪ on this table at 40:23</sub> | banana, bread, plate<br>✅ banana<br>✅ bread<br>✅ bowl |
| <img src="pictures/stops/01211.jpg" width="300" alt="X2 at table 32, 40:23"><br><img src="data/walk46/f/01211.jpg" width="300" alt="Head camera at table 32, 40:23"><br>40:23 | At 40:23 you stood at table 32. Which three things were on it at that time, left to right?<br>**Correct:** bread, sponge, tomato | bread, sponge, tomato<br>✅ bread<br>✅ sponge<br>✅ tomato | cheese, spoon, broccoli<br>❌ bread<br>❌ sponge<br>❌ tomato<br><sub>↪ on this table at 16:31</sub> | bread, sponge, tomato<br>✅ bread<br>✅ sponge<br>✅ tomato |

## Table 33

| X2 at the table, and what it saw | Question | Normal Qwen4 | LastKV | LastKV, sharing off |
|---|---|---|---|---|
| <img src="pictures/stops/00499.jpg" width="300" alt="X2 at table 33, 16:39"><br><img src="data/walk46/f/00499.jpg" width="300" alt="Head camera at table 33, 16:39"><br>16:39 | At 16:39 you stood at table 33. Which three things were on it at that time, left to right?<br>**Correct:** a dark wooden tray *(not scored)*, bowl, carrot | wooden tray, plate, carrot<br>✅ bowl<br>✅ carrot | cheese, garlic, bread<br>❌ bowl<br>❌ carrot<br><sub>↪ on this table at 4:47</sub> | wooden tray, white plate, carrot<br>✅ bowl<br>✅ carrot |
|  | At one point you saw a dark wooden tray. What number was on that table's sign, and at what time did you see it?<br>**Correct:** table 33, 16:39 | 33, 16:39<br>✅ table 33 | 33, 4:47<br>✅ table 33 | 33, 16:39<br>✅ table 33 |
| <img src="pictures/stops/01034.jpg" width="300" alt="X2 at table 33, 34:29"><br><img src="data/walk46/f/01034.jpg" width="300" alt="Head camera at table 33, 34:29"><br>34:29 | At 34:29 you stood at table 33. Which three things were on it at that time, left to right?<br>**Correct:** garlic, fork, bowl | garlic, fork, plate<br>✅ garlic<br>✅ fork<br>✅ bowl | cheese, garlic, bread<br>✅ garlic<br>❌ fork<br>❌ bowl<br><sub>↪ on this table at 4:47</sub> | garlic, fork, plate<br>✅ garlic<br>✅ fork<br>✅ bowl |

## Table 34

| X2 at the table, and what it saw | Question | Normal Qwen4 | LastKV | LastKV, sharing off |
|---|---|---|---|---|
| <img src="pictures/stops/00147.jpg" width="300" alt="X2 at table 34, 4:55"><br><img src="data/walk46/f/00147.jpg" width="300" alt="Head camera at table 34, 4:55"><br>4:55 | At one point you saw a blue Pepsi can. What number was on that table's sign, and at what time did you see it?<br>**Correct:** table 34, 4:55 | 34, 4:55<br>✅ table 34 | 34, 4:55<br>✅ table 34 | 34, 4:55<br>✅ table 34 |
| <img src="pictures/stops/00324.jpg" width="300" alt="X2 at table 34, 10:49"><br><img src="data/walk46/f/00324.jpg" width="300" alt="Head camera at table 34, 10:49"><br>10:49 | At 10:49 you stood at table 34. Which three things were on it at that time, left to right?<br>**Correct:** sponge, bread, banana | sponge, bread, banana<br>✅ sponge<br>✅ bread<br>✅ banana | pepsi can, orange, mango<br>❌ sponge<br>❌ bread<br>❌ banana | sponge, bread, banana<br>✅ sponge<br>✅ bread<br>✅ banana |
| <img src="pictures/stops/00860.jpg" width="300" alt="X2 at table 34, 28:41"><br><img src="data/walk46/f/00860.jpg" width="300" alt="Head camera at table 34, 28:41"><br>28:41 | At 28:41 you stood at table 34. Which three things were on it at that time, left to right?<br>**Correct:** eggplant, orange, cheese | eggplant, orange, cheese<br>✅ eggplant<br>✅ orange<br>✅ cheese | eggplant, orange, cheese<br>✅ eggplant<br>✅ orange<br>✅ cheese | eggplant, orange, cheese<br>✅ eggplant<br>✅ orange<br>✅ cheese |
| <img src="pictures/stops/01398.jpg" width="300" alt="X2 at table 34, 46:37"><br><img src="data/walk46/f/01398.jpg" width="300" alt="Head camera at table 34, 46:37"><br>46:37 | At 46:37 you stood at table 34. Which three things were on it at that time, left to right?<br>**Correct:** eggplant, bread, banana | eggplant, bread, banana<br>✅ eggplant<br>✅ bread<br>✅ banana | eggplant, orange, cheese<br>✅ eggplant<br>❌ bread<br>❌ banana<br><sub>↪ on this table at 28:41</sub> | eggplant, bread, banana<br>✅ eggplant<br>✅ bread<br>✅ banana |

## Table 35

| X2 at the table, and what it saw | Question | Normal Qwen4 | LastKV | LastKV, sharing off |
|---|---|---|---|---|
| <img src="pictures/stops/00152.jpg" width="300" alt="X2 at table 35, 5:04"><br><img src="data/walk46/f/00152.jpg" width="300" alt="Head camera at table 35, 5:04"><br>5:04 | At 5:04 you stood at table 35. Which three things were on it at that time, left to right?<br>**Correct:** broccoli, cucumber, eggplant | broccoli, cucumber, eggplant<br>✅ broccoli<br>✅ cucumber<br>✅ eggplant | broccoli, cucumber, eggplant<br>✅ broccoli<br>✅ cucumber<br>✅ eggplant | broccoli, cucumber, eggplant<br>✅ broccoli<br>✅ cucumber<br>✅ eggplant |
| <img src="pictures/stops/00688.jpg" width="300" alt="X2 at table 35, 22:56"><br><img src="data/walk46/f/00688.jpg" width="300" alt="Head camera at table 35, 22:56"><br>22:56 | At 22:56 you stood at table 35. Which three things were on it at that time, left to right?<br>**Correct:** carrot, tomato, a red cereal box *(not scored)* | carrot, tomato, box<br>✅ carrot<br>✅ tomato | cucumber, sponge, plate<br>❌ carrot<br>❌ tomato<br><sub>↪ on this table at 28:49</sub> | carrot, tomato, box<br>✅ carrot<br>✅ tomato |
|  | At one point you saw a red cereal box. What number was on that table's sign, and at what time did you see it?<br>**Correct:** table 35, 22:56 | 19, 20:29<br>❌ table 35 | 11, 3:11<br>❌ table 35 | 35, 35:49<br>✅ table 35 |
| <img src="pictures/stops/01224.jpg" width="300" alt="X2 at table 35, 40:49"><br><img src="data/walk46/f/01224.jpg" width="300" alt="Head camera at table 35, 40:49"><br>40:49 | At 40:49 you stood at table 35. Which three things were on it at that time, left to right?<br>**Correct:** cheese, garlic, carrot | cheese, garlic, carrot<br>✅ cheese<br>✅ garlic<br>✅ carrot | broccoli, cucumber, eggplant<br>❌ cheese<br>❌ garlic<br>❌ carrot<br><sub>↪ on this table at 5:04</sub> | cheese, garlic, carrot<br>✅ cheese<br>✅ garlic<br>✅ carrot |

## Table 36

| X2 at the table, and what it saw | Question | Normal Qwen4 | LastKV | LastKV, sharing off |
|---|---|---|---|---|
| <img src="pictures/stops/00512.jpg" width="300" alt="X2 at table 36, 17:05"><br><img src="data/walk46/f/00512.jpg" width="300" alt="Head camera at table 36, 17:05"><br>17:05 | At 17:05 you stood at table 36. Which three things were on it at that time, left to right?<br>**Correct:** cheese, broccoli, spoon | cheese, broccoli, spoon<br>✅ cheese<br>✅ broccoli<br>✅ spoon | cheese, broccoli, spoon<br>✅ cheese<br>✅ broccoli<br>✅ spoon | cheese, broccoli, spoon<br>✅ cheese<br>✅ broccoli<br>✅ spoon |
| <img src="pictures/stops/01047.jpg" width="300" alt="X2 at table 36, 34:54"><br><img src="data/walk46/f/01047.jpg" width="300" alt="Head camera at table 36, 34:54"><br>34:54 | At 34:54 you stood at table 36. Which three things were on it at that time, left to right?<br>**Correct:** orange, sponge, cheese | orange, sponge, cheese<br>✅ orange<br>✅ sponge<br>✅ cheese | orange, sponge, cheese<br>✅ orange<br>✅ sponge<br>✅ cheese | orange, sponge, cheese<br>✅ orange<br>✅ sponge<br>✅ cheese |

## Table 37

| X2 at the table, and what it saw | Question | Normal Qwen4 | LastKV | LastKV, sharing off |
|---|---|---|---|---|
| <img src="pictures/stops/00337.jpg" width="300" alt="X2 at table 37, 11:15"><br><img src="data/walk46/f/00337.jpg" width="300" alt="Head camera at table 37, 11:15"><br>11:15 | At 11:15 you stood at table 37. Which three things were on it at that time, left to right?<br>**Correct:** tomato, broccoli, cheese | tomato, broccoli, cheese<br>✅ tomato<br>✅ broccoli<br>✅ cheese | fork, garlic, yellow cup<br>❌ tomato<br>❌ broccoli<br>❌ cheese<br><sub>↪ on this table at 5:21</sub> | tomato, broccoli, cheese<br>✅ tomato<br>✅ broccoli<br>✅ cheese |
| <img src="pictures/stops/00873.jpg" width="300" alt="X2 at table 37, 29:06"><br><img src="data/walk46/f/00873.jpg" width="300" alt="Head camera at table 37, 29:06"><br>29:06 | At 29:06 you stood at table 37. Which three things were on it at that time, left to right?<br>**Correct:** spoon, carrot, banana | spoon, carrot, banana<br>✅ spoon<br>✅ carrot<br>✅ banana | spoon, carrot, plate<br>✅ spoon<br>✅ carrot<br>❌ banana | spoon, carrot, banana<br>✅ spoon<br>✅ carrot<br>✅ banana |
| <img src="pictures/stops/01411.jpg" width="300" alt="X2 at table 37, 47:03"><br><img src="data/walk46/f/01411.jpg" width="300" alt="Head camera at table 37, 47:03"><br>47:03 | At 47:03 you stood at table 37. Which three things were on it at that time, left to right?<br>**Correct:** a toy measuring tape in green and red *(not scored)*, carrot, bowl | lighter, carrot, plate<br>✅ carrot<br>✅ bowl | spoon, carrot, plate<br>✅ carrot<br>✅ bowl | toy, carrot, plate<br>✅ carrot<br>✅ bowl |
|  | At one point you saw a toy measuring tape in green and red. What number was on that table's sign, and at what time did you see it?<br>**Correct:** table 37, 47:03 | 37, 47:03<br>✅ table 37 | 18, 3:25<br>❌ table 37 | 37, 47:03<br>✅ table 37 |

## Table 38

| X2 at the table, and what it saw | Question | Normal Qwen4 | LastKV | LastKV, sharing off |
|---|---|---|---|---|
| <img src="pictures/stops/00164.jpg" width="300" alt="X2 at table 38, 5:29"><br><img src="data/walk46/f/00164.jpg" width="300" alt="Head camera at table 38, 5:29"><br>5:29 | At 5:29 you stood at table 38. Which three things were on it at that time, left to right?<br>**Correct:** scissors with red handles *(not scored)*, orange, cheese | scissors, orange, cheese<br>✅ orange<br>✅ cheese | green book, cheese, yellow cup<br>❌ orange<br>✅ cheese | scissors, orange, cheese<br>✅ orange<br>✅ cheese |
|  | At one point you saw scissors with red handles. What number was on that table's sign, and at what time did you see it?<br>**Correct:** table 38, 5:29 | 38, 5:29<br>✅ table 38 | 38, 5:27<br>✅ table 38 | 38, 5:29<br>✅ table 38 |
| <img src="pictures/stops/00701.jpg" width="300" alt="X2 at table 38, 23:22"><br><img src="data/walk46/f/00701.jpg" width="300" alt="Head camera at table 38, 23:22"><br>23:22 | At 23:22 you stood at table 38. Which three things were on it at that time, left to right?<br>**Correct:** cup, sponge, cucumber | cup, sponge, cucumber<br>✅ cup<br>✅ sponge<br>✅ cucumber | green book, cheese, yellow cup<br>✅ cup<br>❌ sponge<br>❌ cucumber | yellow cup, green sponge, cucumber<br>✅ cup<br>✅ sponge<br>✅ cucumber |
| <img src="pictures/stops/01237.jpg" width="300" alt="X2 at table 38, 41:15"><br><img src="data/walk46/f/01237.jpg" width="300" alt="Head camera at table 38, 41:15"><br>41:15 | At 41:15 you stood at table 38. Which three things were on it at that time, left to right?<br>**Correct:** spoon, tomato, apple | spoon, tomato, apple<br>✅ spoon<br>✅ tomato<br>✅ apple | green book, cheese, yellow cup<br>❌ spoon<br>❌ tomato<br>❌ apple | spoon, tomato, apple<br>✅ spoon<br>✅ tomato<br>✅ apple |

## Table 39

| X2 at the table, and what it saw | Question | Normal Qwen4 | LastKV | LastKV, sharing off |
|---|---|---|---|---|
| <img src="pictures/stops/00525.jpg" width="300" alt="X2 at table 39, 17:31"><br><img src="data/walk46/f/00525.jpg" width="300" alt="Head camera at table 39, 17:31"><br>17:31 | At 17:31 you stood at table 39. Which three things were on it at that time, left to right?<br>**Correct:** tomato, carrot, cup | tomato, carrot, cup<br>✅ tomato<br>✅ carrot<br>✅ cup | banana, tomato, broccoli<br>✅ tomato<br>❌ carrot<br>❌ cup<br><sub>↪ on this table at 5:38</sub> | tomato, carrot, yellow cup<br>✅ tomato<br>✅ carrot<br>✅ cup |
| <img src="pictures/stops/01060.jpg" width="300" alt="X2 at table 39, 35:20"><br><img src="data/walk46/f/01060.jpg" width="300" alt="Head camera at table 39, 35:20"><br>35:20 | At 35:20 you stood at table 39. Which three things were on it at that time, left to right?<br>**Correct:** garlic, banana, a laptop *(not scored)* | garlic, banana, laptop<br>✅ garlic<br>✅ banana | banana, tomato, broccoli<br>❌ garlic<br>✅ banana<br><sub>↪ on this table at 5:38</sub> | garlic, banana, laptop<br>✅ garlic<br>✅ banana |

## Table 40

| X2 at the table, and what it saw | Question | Normal Qwen4 | LastKV | LastKV, sharing off |
|---|---|---|---|---|
| <img src="pictures/stops/00350.jpg" width="300" alt="X2 at table 40, 11:40"><br><img src="data/walk46/f/00350.jpg" width="300" alt="Head camera at table 40, 11:40"><br>11:40 | At 11:40 you stood at table 40. Which three things were on it at that time, left to right?<br>**Correct:** banana, garlic, orange | banana, garlic, orange<br>✅ banana<br>✅ garlic<br>✅ orange | orange, bread, broccoli<br>❌ banana<br>❌ garlic<br>✅ orange | banana, garlic, orange<br>✅ banana<br>✅ garlic<br>✅ orange |
| <img src="pictures/stops/00529.jpg" width="300" alt="X2 at table 40, 17:39"><br><img src="data/walk46/f/00529.jpg" width="300" alt="Head camera at table 40, 17:39"><br>17:39 | At one point you saw a silver electric kettle. What number was on that table's sign, and at what time did you see it?<br>**Correct:** table 40, 17:39 | 40, 17:39<br>✅ table 40 | 1, 2:57<br>❌ table 40 | 40, 17:39<br>✅ table 40 |
| <img src="pictures/stops/00885.jpg" width="300" alt="X2 at table 40, 29:31"><br><img src="data/walk46/f/00885.jpg" width="300" alt="Head camera at table 40, 29:31"><br>29:31 | At 29:31 you stood at table 40. Which three things were on it at that time, left to right?<br>**Correct:** orange, cup, bowl | orange, yellow cup, white plate<br>✅ orange<br>✅ cup<br>✅ bowl | orange, bread, broccoli<br>✅ orange<br>❌ cup<br>❌ bowl | orange, yellow cup, white plate<br>✅ orange<br>✅ cup<br>✅ bowl |
| <img src="pictures/stops/01246.jpg" width="300" alt="X2 at table 40, 41:32"><br><img src="data/walk46/f/01246.jpg" width="300" alt="Head camera at table 40, 41:32"><br>41:32 | At one point you saw a red Coca-Cola can. What number was on that table's sign, and at what time did you see it?<br>**Correct:** table 40, 41:32 | 40, 41:31<br>✅ table 40 | 34, 4:55<br>❌ table 40 | 40, 41:31<br>✅ table 40 |
