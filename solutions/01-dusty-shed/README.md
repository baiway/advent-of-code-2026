# Day 1: Dusty Shed
This page explains my solutions to [Day 1](https://adventofcode.com/2026/day/1). Have a go at the puzzle yourself before reading on!

We're given a long list of ID numbers, and part 1 asks us to multiply together the three IDs that appear most often. The plan is:
1. Read the IDs from a file into a list.
2. Count how many times each ID appears.
3. Sort the IDs by how many times they appear.
4. Multiply together the first three.

[`part1.py`](part1.py) and [`part2.py`](part2.py) are identical apart from one line in step 3, so almost everything below applies to both. The difference is explained [at the end](#part-2).

## Running the solutions
Both programs need to be told which file to read. From inside this folder, run:
```sh
python part1.py example.txt
```

This prints `answer = 186276`, which matches the answer given in the puzzle description. To get the answer for your own puzzle input, save it in this folder (as `puzzle_input.txt`, say) and give that filename instead.

## Getting the filename from the command line
```python
import sys

if len(sys.argv) != 2:
    sys.exit("Usage: python script.py <filename>")
filename = sys.argv[1]
```

We could have written the filename straight into the program, but then we'd have to edit the program every time we wanted to switch between the example and the real puzzle input. Instead, we type the filename after the name of the program when we run it. The extra words you type after `python` are called _command line arguments_.

Python stores the command line arguments in a list of strings called [`sys.argv`](https://docs.python.org/3/library/sys.html#sys.argv). It lives in the `sys` [module](https://docs.python.org/3/tutorial/modules.html#modules), which is why we need `import sys` at the top. The first item in the list is always the name of the program, and the arguments come after it. So when we run `python part1.py example.txt`:
```python
sys.argv == ["part1.py", "example.txt"]
```

This means `sys.argv[1]` is the filename we want. But what if somebody forgets to type the filename? Then `sys.argv` only has one item, and `sys.argv[1]` would crash with an `IndexError`, which isn't a very helpful message. So we check first that the list has exactly two items. If it doesn't, we call [`sys.exit`](https://docs.python.org/3/library/sys.html#sys.exit), which stops the program straight away. If you give `sys.exit` a string, it prints that string as an error message on the way out:
```
$ python part1.py
Usage: python script.py <filename>
```

Writing "Usage: ..." is a convention for showing how a program is meant to be run. The angle brackets mean "put your own value here".

## Reading the IDs
```python
with open(filename, encoding="utf-8") as file:
    ids = [int(value) for value in file.read().split()]
```

There's a lot packed into these two lines, so let's take it one step at a time.

`with open(filename, encoding="utf-8") as file:` [opens the file](https://docs.python.org/3/tutorial/inputoutput.html#reading-and-writing-files) for reading and calls it `file`. Using `with` means Python closes the file for us at the end of the indented block, even if something goes wrong inside it. `encoding="utf-8"` tells Python how the text in the file is stored. It's a good habit to always include it.

`file.read()` gives us the entire contents of the file as one big string. For the example, that string starts `"57\n57\n55\n57\n..."`, where each `\n` is a new line.

[`.split()`](https://docs.python.org/3/library/stdtypes.html#str.split) chops a string into a list of smaller strings, splitting wherever there's whitespace (spaces, tabs or new lines). So now we have `["57", "57", "55", "57", ...]`. A nice bonus of splitting on whitespace is that any blank lines at the end of the file are ignored.

These are still strings, though, and we'll need numbers to multiply together. [`int(value)`](https://docs.python.org/3/library/functions.html#int) converts a string like `"57"` into the integer `57`.

Finally, the square brackets with a `for` inside are a [_list comprehension_](https://docs.python.org/3/tutorial/datastructures.html#list-comprehensions): a short way of building a list. You can read it as "make a list of `int(value)` for each `value` in `file.read().split()`". It does exactly the same thing as this loop:
```python
ids = []
for value in file.read().split():
    ids.append(int(value))
```

## Counting with a dictionary
```python
counts = {}
for id in ids:
    counts[id] = counts.get(id, 0) + 1
```

Next, we need to know how many times each ID appears. Think about how you'd do this by hand: you'd write each ID down the first time you saw it, and keep a tally next to it. A _dictionary_ lets us do just that.

### What's a dictionary?
In a list, each value is stored at a numbered position: its index. A [dictionary](https://docs.python.org/3/tutorial/datastructures.html#dictionaries) (or `dict`) instead stores each value under a _key_, which you choose. We create dictionaries using curly brackets, with a colon between each key and its value:
```python
>>> counts = {57: 2, 55: 1}
>>> counts[57]              # look up the value stored under the key 57
2
>>> counts[55] = 10         # change the value of an existing key
>>> counts[76] = 1          # add a new key
>>> counts
{57: 2, 55: 10, 76: 1}
```

Note that `counts[57]` doesn't mean "the item at position 57", as it would for a list. It means "the value stored under the key `57`". Each key can only appear once, and looking up a key is very fast, no matter how big the dictionary gets.

In our program, the keys are the IDs and the values are the tallies. We start with an empty dictionary, `{}`, and by the end of the loop we have one key for every different ID in the file. For the example, we end up with:
```python
{57: 6, 55: 1, 76: 4, 78: 3, 45: 2, 43: 5}
```

So `57` appeared six times, `55` appeared once, and so on.

### `counts[id]` or `counts.get(id, 0)`?
The obvious way to add one to a tally is this:
```python
counts[id] = counts[id] + 1
```

Unfortunately, this crashes on the very first ID! Python works out the right-hand side first, so it tries to look up `counts[57]`. But the dictionary is still empty, and looking up a key that isn't there with square brackets gives a `KeyError`:
```python
>>> counts = {}
>>> counts[57]
KeyError: 57
```

The [`.get`](https://docs.python.org/3/library/stdtypes.html#dict.get) method is a more forgiving way of looking up a key. You give it the key and a _default value_, and if the key isn't in the dictionary, you get the default value back instead of an error:
```python
>>> counts = {57: 2}
>>> counts.get(57, 0)       # 57 is in the dictionary, so we get its value
2
>>> counts.get(76, 0)       # 76 isn't, so we get the default value
0
```

So `counts.get(id, 0)` means "the tally so far for this ID, or 0 if we haven't seen it before". That's exactly what we want here: we add one to it and store the result. The first time we see `57`, this sets `counts[57]` to `0 + 1`. The second time, it sets it to `1 + 1`, and so on.

Notice that we still use square brackets on the left-hand side. That's fine, because _assigning_ to a key that isn't there doesn't cause an error. It just adds the key.

Without `.get`, we'd have to check whether we'd seen the ID before, like this:
```python
if id in counts:
    counts[id] = counts[id] + 1
else:
    counts[id] = 1
```

This works just as well, and you might find it easier to read at first. Using `.get` just lets us say the same thing in one line.

So which should you use in general? If a missing key means something has gone wrong, use square brackets, because you _want_ the program to stop and tell you. If a missing key is a normal thing to happen and there's a sensible value to use instead (as there is here), use `.get`.

## Sorting by count
```python
def get_count(item):
    """Returns the count from an (ID, count) tuple"""
    return item[1]
```
```python
most_common = sorted(counts.items(), key=get_count, reverse=True)
```

Now we know how many times each ID appears, we want the IDs in order from most to least common.

[`counts.items()`](https://docs.python.org/3/library/stdtypes.html#dict.items) gives us every key in the dictionary paired up with its value. Each pair is a [_tuple_](https://docs.python.org/3/tutorial/datastructures.html#tuples-and-sequences), which is like a list that can't be changed. For the example, the pairs are:
```python
(57, 6), (55, 1), (76, 4), (78, 3), (45, 2), (43, 5)
```

[`sorted`](https://docs.python.org/3/library/functions.html#sorted) takes a collection of things and gives back a new list with them in order. But what does "in order" mean for a pair of numbers? Left to itself, Python would sort the pairs by their first number, which is the ID. We want to sort them by their second number, which is the count.

This is what `key` is for. We give `sorted` a function, and it calls that function on each item to find out what to sort it by. Our [key function](https://docs.python.org/3/howto/sorting.html#key-functions) is `get_count`, which is defined at the top of the program. It takes one of the pairs and returns the item at index 1, which is the count. So `get_count((57, 6))` returns `6`.

Look carefully at how we pass it in: we write `key=get_count`, not `key=get_count()`. With brackets, we'd be calling the function ourselves. Without them, we're handing the function itself over to `sorted`, so that `sorted` can call it whenever it needs to.

`sorted` goes from smallest to largest unless we tell it otherwise, so we add `reverse=True` to put the largest counts first. For the example, `most_common` is:
```python
[(57, 6), (43, 5), (76, 4), (78, 3), (45, 2), (55, 1)]
```

If two IDs have the same count, `sorted` leaves them in the order they started in. This would only affect our answer if there were a tie for third place.

## Multiplying the first three
```python
answer = 1
for id, count in most_common[:3]:
    answer *= id
```

`most_common[:3]` is a [_slice_](https://docs.python.org/3/tutorial/introduction.html#lists). It means "the items from the start of the list up to (but not including) index 3", which is the first three items. For the example, that's `[(57, 6), (43, 5), (76, 4)]`.

Each of those items is a pair, and `for id, count in ...` _unpacks_ each pair into two separate variables as we go round the loop. The first time round, `id` is `57` and `count` is `6`. We don't actually use `count`, but we need to give it a name so that we can get at `id`.

`answer *= id` is short for `answer = answer * id` (see [augmented assignment](https://docs.python.org/3/reference/simple_stmts.html#augmented-assignment-statements)). You may have seen `+=` used the same way to add up a total. When adding, we start the total at 0. When multiplying, we have to start at 1 instead, because multiplying by 1 changes nothing, whereas if we started at 0, the answer would be stuck at 0 forever. So for the example, we work out `1 * 57 * 43 * 76`, which is `186276`.

## Printing the answer
```python
print(f"{answer = }")
```

This is an [f-string](https://docs.python.org/3/tutorial/inputoutput.html#formatted-string-literals) with a handy extra. Putting an `=` after the variable inside the curly brackets prints the name of the variable as well as its value, so we see `answer = 186276` rather than just `186276`. It's a shorter way of writing `print(f"answer = {answer}")`, and it's really useful when you're debugging and want to check what's in several variables at once. You can read more about it [here](https://docs.python.org/3/whatsnew/3.8.html#f-strings-support-for-self-documenting-expressions-and-debugging).

## Part 2
Part 2 asks for the same thing, but for the three IDs that appear _least_ often. Everything up to the sorting stays the same, and then only one line needs to change:
```python
least_common = sorted(counts.items(), key=get_count)
```

We've left out `reverse=True`, so the pairs are now sorted from the smallest count to the largest, and the first three are the three least common. For the example, `least_common` is:
```python
[(55, 1), (45, 2), (78, 3), (76, 4), (43, 5), (57, 6)]
```

So the answer for the example is `55 * 45 * 78`, which is `193050`.

## Going further
Counting things is such a common job that Python has a tool built for it. [`Counter`](https://docs.python.org/3/library/collections.html#collections.Counter), from the `collections` module, is a special kind of dictionary that does the counting for you, and its [`most_common`](https://docs.python.org/3/library/collections.html#collections.Counter.most_common) method does the sorting too:
```python
>>> from collections import Counter
>>> Counter(ids).most_common(3)
[(57, 6), (43, 5), (76, 4)]
```

It's well worth knowing how to do this by hand first, though. Lots of Advent of Code puzzles involve keeping a tally in a dictionary, and they won't all fit `Counter` so neatly.
