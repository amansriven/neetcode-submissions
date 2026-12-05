# LeetCode Progress

## Current position (2026-12-04)

Mode: targeted review list (normal NeetCode order paused for now).
Gap: no practice from 11/12 to 12/04. Diagnostic on 12/04: algorithms came back on his own; the slow parts were Python syntax recall and not stating an approach before coding.
Next: Merge Intervals (approach first) → Subarray Sum Equals K → Valid Parentheses → Exclusive Time of Functions → Top K.
P0 list: Longest Substring, Merge Intervals, Subarray Sum K, Exclusive Time, Group Anagrams, Top K, Number of Islands, LRU Cache.
P1: Longest Palindromic Substring, Min Swaps to Balance String, Minimize Maximum of Array, Evaluate Division, 3Sum/LL Cycle/Rotated Search recall.
P2: Beautiful Arrangement, Count Ways To Build Good Strings, Course Schedule II, Asteroid Collision.

Habits to drill: send the approach (brute force → better approach) before code; give the time complexity as a total across the whole run; keep time and space complexity separate.

## Python syntax gaps (looked up during practice — drill until automatic)

- `set.remove(x)` (KeyError if missing) vs `set.discard(x)` — 12/04
- `list.sort(key=lambda x: ...)` / `sorted(...)` — 12/04

(Old 11/04 position: Arrays & Hashing → Two Pointers done-ish; Trapping Rain Water and Max Difference fix still pending.)

Note: this file was seeded on 2026-11-04 from coach notes plus a repo scan. Exact dates of earlier attempts are unknown ("pre-11/04"). Levels for pre-seed problems are estimates; independent explanation of correctness/complexity hasn't been verified for most.

## Due for review

- Longest Substring Without Repeating Characters: correct but 30–35 min; redo by 12/07 with a 20-minute target
- Meeting Schedule: explaining why checking adjacent meetings is enough needed the full answer; re-explain before Merge Intervals
- Maximum Difference Between Increasing Elements: return-condition fix never confirmed
- 3Sum: needed multiple rounds of guided debugging
- Container With Most Water: not reviewed this cycle
- Top K Frequent Elements, Product of Array Except Self, Longest Consecutive Sequence: reached optimal with guidance

## Arrays & Hashing

| Problem | Pattern | Last attempt | How solved | Final complexity | Key mistake or missing insight | Level | Next review |
|---|---|---|---|---|---|---|---|
| Contains Duplicate | Hash set | pre-11/04 | independent | O(n) / O(n) | — | L4 | — |
| Valid Anagram | Frequency count | pre-11/04 | independent | O(n) / O(1) | — | L4 | — |
| Two Sum | Hash map complement | pre-11/04 | independent | O(n) / O(n) | — | L4 | — |
| Group Anagrams | Frequency signature as key | pre-11/04 | independent | O(n·k) / O(n·k) | — | L4 | — |
| Top K Frequent Elements | Heap → bucket sort | 2026-11-04 | hint (guided questions) | O(n) / O(n) | Didn't see size-k heap or bucket-by-frequency unaided | L3 | 2026-11-07 |
| Encode and Decode Strings | Length-prefix encoding | pre-11/04 | independent (after debugging) | O(n) / O(1) extra | Needed debugging passes | L4 | — |
| Product of Array Except Self | Prefix/suffix products | pre-11/04 | hint (guided to O(1) space) | O(n) / O(1) extra | Reusing output array for one pass | L3 | 2026-11-05 |
| Valid Sudoku | Hash sets per row/col/box | pre-11/04 | independent (box index fixed after feedback) | O(1) (fixed 9×9) | Box indexing | L3 | 2026-11-07 |
| Longest Consecutive Sequence | Set + sequence starts | pre-11/04 | hint 1 | O(n) / O(n) | Only start counting at sequence starts | L3 | 2026-11-05 |

## Two Pointers

| Problem | Pattern | Last attempt | How solved | Final complexity | Key mistake or missing insight | Level | Next review |
|---|---|---|---|---|---|---|---|
| Valid Palindrome | Converging pointers | pre-11/04 | independent | O(n) / O(1) | — | L4 | — |
| Two Sum II | Converging pointers on sorted | pre-11/04 | independent | O(n) / O(1) | — | L4 | — |
| Container With Most Water | Converging pointers, move shorter side | pre-cycle | unknown (prior exposure) | — | Not reviewed this cycle | L2? | due now |
| 3Sum | Sort + two pointers, skip duplicates | pre-11/04 | multiple rounds of guided debugging | O(n²) / O(1) extra | Duplicate handling / debugging | L2–L3 | due now |

Activity 11/11–11/12 (not coached; method unknown): 3Sum submission-12 (clean, correct), Container With Most Water submissions 6–7 (correct), Best Time to Buy and Sell Stock II (correct, peak-valley).

## Sliding Window

| Problem | Pattern | Last attempt | How solved | Final complexity | Key mistake or missing insight | Level | Next review |
|---|---|---|---|---|---|---|---|
| Longest Substring Without Repeating Characters | Variable window + set | 2026-12-04 | his own solution, no hints; looked up set.remove syntax; 30–35 min | O(n) / O(min(n, k)) | Time: correct idea but stated it per step, not as a total. Space: first gave a time argument; needed correction to min(n, alphabet) | L3 | 2026-12-07 |

## Intervals

| Problem | Pattern | Last attempt | How solved | Final complexity | Key mistake or missing insight | Level | Next review |
|---|---|---|---|---|---|---|---|
| Meeting Schedule (LC 252) | Sort by start, compare adjacent | 2026-12-04 | his own solution, no hints; looked up lambda sort; 10 min | O(n log n) / O(n) sort | Couldn't yet explain why only adjacent meetings need checking (every earlier meeting ends before i-1 starts) | L3 | 2026-12-05 |
| Merge Intervals | — | not started | — | — | — | — | 2026-12-05 |

## Bridge problems

| Problem | Pattern | Last attempt | How solved | Final complexity | Key mistake or missing insight | Level | Next review |
|---|---|---|---|---|---|---|---|
| Maximum Difference Between Increasing Elements | Running information | pre-11/04 | linear approach | O(n) / O(1) | Return-condition bug; fix unconfirmed | L3 | due now |
| Find Pivot Index | Prefix sum | pre-11/04 | independent, optimized to O(1) space | O(n) / O(1) | — | L4 | — |

## Prior exposure (not reviewed this cycle — not mastery)

Repo scan 2026-11-04: 41 problem directories, 165 submission files (145 .py, 20 .cpp).

- Sliding Window: buy-and-sell-crypto, longest-substring-without-duplicates, minimum-window-with-characters
- Stack: validate-parentheses, minimum-stack, evaluate-reverse-polish-notation, daily-temperatures
- Binary Search: binary-search, find-target-in-rotated-sorted-array
- Linked Lists: reverse-a-linked-list, merge-two-sorted-linked-lists, linked-list-cycle-detection, reorder-linked-list, remove-node-from-end-of-linked-list
- Trees: depth-of-binary-tree, same-binary-tree, level-order-traversal-of-binary-tree, valid-binary-search-tree, binary-tree-from-preorder-and-inorder-traversal
- Heaps: kth-largest-integer-in-a-stream
- Graphs: count-number-of-islands, clone-graph, rotting-fruit, course-schedule
- Intervals: insert-new-interval, non-overlapping-intervals
- Other: remove-element
