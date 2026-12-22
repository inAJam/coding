# Coding challenges

A collection of Python solutions and experiments for coding challenges. The scripts are independent; there is no shared package or third-party dependency.

## Running a script

Use Python 3 from the repository root, for example:

```sh
python3 cses/intro/weird_algo.py
```

The CSES scripts read their input from standard input and print their results. You can type the input interactively or redirect a file:

```sh
python3 cses/intro/missing_num.py < input.txt
```

## Contents

### `cses/intro/`

Introductory CSES problem scripts:

| File | Purpose |
| --- | --- |
| `weird_algo.py` | Print the Collatz sequence starting from an integer. |
| `missing_num.py` | Find the missing number from `1` through `n`. |
| `longets_seq.py` | Find the longest run of consecutive identical characters in a string. |
| `increase_arr.py` | Count the increments needed to make an array nondecreasing. |
| `permutations.py` | Print a permutation with no adjacent values differing by one, when possible. |

### `leetcode/`

Challenge solutions and exploratory code:

| File | Purpose |
| --- | --- |
| `combination_lock.py` | Generate a sequence for each input test case, or print `-1` for even sizes. |
| `jam.py` | Read test cases and print twice each input value. |
| `rotate.py` | Experiment with rotating an array in place using hard-coded values. |
| `removeDupli.py` | Experiment with removing extra duplicates from a sorted array. |
| `removeElement.py` | Experiment with removing a value from an array in place. |
| `trying_stuff.py` | Explore a sliding-window-style calculation using a hard-coded binary array. |
| `counter.py` | Experiment with timing and threading a counter. |
| `counter_2.py` | Experiment with timing decorators and per-function call counts. |
| `jobs_multi.py` | Notes on a threaded job scheduler; this is pseudocode, not runnable Python. |

Some experiments are works in progress rather than finished solutions. `removeDupli.py` and `removeElement.py` print debugging output and pause for input; `counter.py` currently raises an error in its worker threads. Scripts with hard-coded examples may need edits to try other inputs.
